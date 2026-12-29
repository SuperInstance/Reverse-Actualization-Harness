"""State ledger: give every claim a state that only a run can raise (harness note 007).

  python3 ledger.py <root> [<root> ...] --out-dir DIR [--run]

Finds every README.md with a "## Claim table" (| Claim | Backed by | Class |)
under each root. For each row it records the claim, what backs it and what the
README says, then (with --run) runs the named test files with pytest on this
machine, after checking ACCEPTANCE.sha256, and sets the state from the run:

  drawn      someone described it; no run on this machine backs it
  simulated  its tests passed here, today, against the reference (stand-ins)
  shadowed   ran beside the real thing and was compared   (no row can reach it yet)
  real       did the work, with the record                (no row can reach it yet)

A README that says "implemented and tested" for a row whose test fails here is
demoted to drawn and listed. Writes ledger.json, LEDGER.md and GAPS.md; the
gap list is derived from the same rows (note 009), never written by hand.
Exit 0 when the ledger was written and no locked suite failed its hash check.
"""
import argparse, hashlib, json, platform, re, subprocess, sys, time
from pathlib import Path

ROW = re.compile(r"^\|(.+)\|(.+)\|(.+)\|\s*$")


def tables(readme: Path):
    rows, inside = [], False
    for line in readme.read_text().splitlines():
        if line.strip().lower().startswith("## claim table"):
            inside = True; continue
        if inside and line.startswith("## "):
            break
        if inside:
            m = ROW.match(line.strip())
            if m:
                c, b, k = (x.strip() for x in m.groups())
                if c.lower() == "claim" or set(c) <= set("-: "):
                    continue
                rows.append({"claim": c, "backed_by": b, "readme_class": k})
    return rows


def sha_check(folder: Path):
    f = folder / "ACCEPTANCE.sha256"
    if not f.exists():
        return None
    bad = []
    for line in f.read_text().splitlines():
        if not line.strip():
            continue
        h, name = line.split(None, 1)
        p = folder / name.strip().lstrip("*")
        if not p.exists() or hashlib.sha256(p.read_bytes()).hexdigest() != h:
            bad.append(name.strip())
    return bad


def run_test(folder: Path, name: str, cache: dict):
    if name in cache:
        return cache[name]
    hits = [p for p in folder.rglob(name) if "__pycache__" not in p.parts]
    if not hits:
        cache[name] = {"test": name, "found": False}
        return cache[name]
    t0 = time.time()
    r = subprocess.run([sys.executable, "-m", "pytest", "-q", "-p", "no:cacheprovider", str(hits[0].relative_to(folder))],
                       cwd=folder, capture_output=True, text=True, timeout=1800)
    tail = (r.stdout + r.stderr).strip().splitlines()[-1:] or [""]
    cache[name] = {"test": str(hits[0].relative_to(folder)), "found": True, "exit": r.returncode,
                   "summary": tail[0][:200], "seconds": round(time.time() - t0, 2)}
    return cache[name]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("roots", nargs="+")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--run", action="store_true")
    a = ap.parse_args()
    machine = {"python": platform.python_version(), "machine": platform.machine(), "node": platform.node()}
    when = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    ledger, locks_bad, gaps = [], {}, []
    for root in a.roots:
        for readme in sorted(Path(root).rglob("README.md")):
            if "node_modules" in readme.parts:
                continue
            rows = tables(readme)
            if not rows:
                continue
            folder = readme.parent
            before = sha_check(folder) if a.run else None
            if before:
                locks_bad[str(folder)] = before
            cache = {}
            for r in rows:
                tests = re.findall(r"`?(test_[A-Za-z0-9_]+\.py)`?", r["backed_by"])
                runs = [run_test(folder, t, cache) for t in tests] if (a.run and not before) else []
                passed = bool(runs) and all(x.get("found") and x.get("exit") == 0 for x in runs)
                cls = r["readme_class"].lower()
                state = "simulated" if passed else "drawn"
                note = ""
                if "implemented and tested" in cls and not passed:
                    note = "README says tested; no passing run here" if a.run else "not run on this machine"
                if "shown on synthetic" in cls and passed:
                    note = "passes on synthetic inputs only"
                ledger.append({"packet": folder.name, "claim": r["claim"], "backed_by": r["backed_by"],
                               "readme_class": r["readme_class"], "state": state, "runs": runs, "note": note,
                               "size": "reference world, stand-in inputs" if passed else None})
            after = sha_check(folder) if a.run else None
            if a.run and after != before:
                locks_bad[str(folder)] = after or ["changed during the run"]
    for row in ledger:
        if row["state"] == "drawn":
            why = row["note"] or row["readme_class"]
            gaps.append(f"{row['packet']}: {row['claim']} ({why})")
        elif row["note"]:
            gaps.append(f"{row['packet']}: {row['claim']} ({row['note']})")
    gaps.append("no row is shadowed or real: nothing here has yet run beside, or as, the real thing")
    out = Path(a.out_dir); out.mkdir(parents=True, exist_ok=True)
    doc = {"generated": when, "machine": machine, "ran_tests": a.run, "rows": ledger,
           "locks_failed": locks_bad, "counts": {s: sum(1 for x in ledger if x["state"] == s)
                                                 for s in ("drawn", "simulated", "shadowed", "real")}}
    (out / "ledger.json").write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    md = [f"# State ledger", "", f"Generated {when} on {machine['machine']} (Python {machine['python']}); "
          f"tests {'run here' if a.run else 'not run'}.", "",
          "| Packet | Claim | State | Backed by this run |", "|---|---|---|---|"]
    for r in ledger:
        ran = "; ".join(f"{x['test']}: {x.get('summary', 'not found')}" for x in r["runs"]) or "none"
        md.append(f"| {r['packet']} | {r['claim'].replace('|', '/')} | {r['state']} | {ran.replace('|', '/')} |")
    md += ["", "Counts: " + ", ".join(f"{k} {v}" for k, v in doc["counts"].items())]
    if locks_bad:
        md += ["", "Locked suites that failed their hash check: " + json.dumps(locks_bad)]
    (out / "LEDGER.md").write_text("\n".join(md) + "\n")
    (out / "GAPS.md").write_text("# Gaps (derived from the ledger)\n\n" + "\n".join(f"- {g}" for g in gaps) + "\n")
    print("\n".join(md[-3:])); print(f"{len(gaps)} gaps")
    return 1 if locks_bad else 0


if __name__ == "__main__":
    sys.exit(main())
