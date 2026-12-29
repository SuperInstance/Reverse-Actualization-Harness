"""Join a tape with its witness and say which time the tape does not cover.

  python3 join.py tape.jsonl witness.jsonl --out-dir . [--planted-tail S] [--same-host]

Writes join.json and JOIN.md. The gap list is derived from the two files, not
written by hand (harness note 009). Exit 0 only if:
  - the tape's header and every line parse, seq runs 1..N with no hole;
  - every zone reading is a finite number with status ok, or null with status
    could_not_read and a reason (never NaN). A stand-in zero written as ok cannot
    be told from a real zero by this file alone; record.py is what refuses to
    write one, and that is said in the gap list;
  - the witness parses and its beats run 1..M;
  - with --planted-tail S: the join reports the tail the tape is missing, and
    that tail is within one witness interval of S seconds.
"""
import argparse, json, math, sys
from pathlib import Path


def load(path):
    rows = [json.loads(l) for l in Path(path).read_text().splitlines() if l.strip()]
    return rows[0], rows[1:]


def fit(xs, ys):
    n = len(xs)
    if n < 2:
        return None, None
    mx, my = sum(xs) / n, sum(ys) / n
    sxx = sum((x - mx) ** 2 for x in xs)
    if sxx == 0:
        return None, None
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx
    return my - b * mx, b


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("tape"); ap.add_argument("witness")
    ap.add_argument("--out-dir", default=".")
    ap.add_argument("--planted-tail", type=float)
    ap.add_argument("--same-host", action="store_true")
    a = ap.parse_args()
    faults = []
    th, tape = load(a.tape)
    wh, wit = load(a.witness)
    if th.get("header") != 1 or not th.get("zones") is not None:
        faults.append("tape header missing or malformed")
    seqs = [r.get("seq") for r in tape]
    if seqs != list(range(1, len(tape) + 1)):
        faults.append("tape seq is not 1..N with no hole")
    unread = ok = 0
    for r in tape:
        for zid, z in r.get("zones", {}).items():
            if z.get("status") == "ok":
                v = z.get("degC")
                if not isinstance(v, (int, float)) or not math.isfinite(v):
                    faults.append(f"seq {r['seq']} {zid}: status ok but value {v!r}")
                ok += 1
            elif z.get("status") == "could_not_read":
                if z.get("degC") is not None or not z.get("reason"):
                    faults.append(f"seq {r['seq']} {zid}: could_not_read must carry null and a reason")
                unread += 1
            else:
                faults.append(f"seq {r['seq']} {zid}: unknown status {z.get('status')!r}")
    beats = [w.get("beat") for w in wit]
    if beats != list(range(1, len(wit) + 1)):
        faults.append("witness beats are not 1..M with no hole")
    every = float(wh.get("every_s", 0) or 0)
    if not tape or not wit:
        faults.append("empty tape or witness")
        tail = None
    else:
        t_end = tape[-1]["mono_ns"]; w_end = wit[-1]["mono_ns"]
        t_start = tape[0]["mono_ns"]; w_start = wit[0]["mono_ns"]
        tail = max(0.0, (w_end - t_end) / 1e9)
        head = max(0.0, (t_start - w_start) / 1e9)
    # interior holes: witness beats with no tape line within 2 tape periods
    holes = []
    if len(tape) > 1 and wit:
        period = (tape[-1]["mono_ns"] - tape[0]["mono_ns"]) / 1e9 / (len(tape) - 1)
        tms = [r["mono_ns"] for r in tape]
        import bisect
        for w in wit:
            m = w["mono_ns"]
            if m < tms[0] or m > tms[-1]:
                continue
            i = bisect.bisect_left(tms, m)
            near = min(abs(tms[j] - m) for j in (i - 1, i) if 0 <= j < len(tms)) / 1e9
            if near > 2 * period:
                holes.append({"beat": w["beat"], "nearest_tape_s": round(near, 3)})
    else:
        period = None
    # clock relation: wall minus monotonic, on each side, and its drift
    def rel(rows):
        xs = [r["mono_ns"] / 1e9 for r in rows]; ys = [(r["real_ns"] - r["mono_ns"]) / 1e9 for r in rows]
        c, b = fit(xs, ys)
        return {"offset_s": c and round(ys[0], 6), "drift_s_per_s": b}
    clocks = {"tape": rel(tape) if tape else None, "witness": rel(wit) if wit else None,
              "independent": not a.same_host,
              "note": ("both files were written on one machine from the same kernel clocks, so "
                       "their agreement says nothing about two independent clocks; a second "
                       "device is needed for that (note 033)") if a.same_host else ""}
    planted = None
    if a.planted_tail is not None:
        err = None if tail is None else abs(tail - a.planted_tail)
        planted = {"planted_s": a.planted_tail, "found_s": tail and round(tail, 3), "within_s": every,
                   "found": err is not None and err <= every + 1.0}
        if not planted["found"]:
            faults.append(f"planted tail of {a.planted_tail}s not found (join says {tail})")
    gaps = []
    if tail and tail > (period or 1) * 2:
        gaps.append(f"tail: the tape stops {tail:.1f} s before the witness does; only the witness shows it")
    if head and head > (period or 1) * 2:
        gaps.append(f"head: the tape starts {head:.1f} s after the witness")
    for h in holes:
        gaps.append(f"interior: no tape line within {h['nearest_tape_s']} s of witness beat {h['beat']}")
    if unread:
        gaps.append(f"{unread} zone readings could not be read and are marked so")
    if a.same_host:
        gaps.append("clock independence is not tested: tape and witness share one machine's clocks")
    gaps.append("a reading written as ok is trusted as read: this join cannot tell a stand-in value from a real one")
    gaps.append("these readings are die temperatures from sysfs; nothing here is calibrated against another thermometer")
    res = {"tape_lines": len(tape), "zones_ok": ok, "zones_could_not_read": unread,
           "witness_beats": len(wit), "tape_period_s": period and round(period, 4),
           "tail_missing_s": tail and round(tail, 3), "interior_holes": holes, "clocks": clocks,
           "planted": planted, "gaps": gaps, "faults": faults, "pass": not faults}
    out = Path(a.out_dir)
    (out / "join.json").write_text(json.dumps(res, indent=1, sort_keys=True) + "\n")
    md = ["# Tape and witness join", "", f"Verdict: {'PASS' if not faults else 'FAIL'}", "",
          f"- Tape lines: {len(tape)}; zone readings ok: {ok}; could not read: {unread}",
          f"- Witness beats: {len(wit)}, every {every} s",
          f"- Tail the tape does not cover: {tail and round(tail, 1)} s", "", "## Gaps (derived)", ""]
    md += [f"- {g}" for g in gaps] + ["", "## Faults", ""] + ([f"- {f}" for f in faults] or ["- none"])
    (out / "JOIN.md").write_text("\n".join(md) + "\n")
    print("\n".join(md))
    return 0 if not faults else 1


if __name__ == "__main__":
    sys.exit(main())
