"""Same loop, two machines: run Gettysburg Scene I.1 on the stage 5 reference
world and write its checkpoint hash log, so the cloud's log and the Thor's
can be compared byte for byte.

  python3 same_loop.py run  <stage5-dir> <out.json>
  python3 same_loop.py check <expected.json> <actual.json>

`run` needs only the standard library. The log records the machine it ran on.
`check` exits 0 only if every checkpoint hash is identical and the count of
checkpoints is the same; it prints the first mismatch otherwise.
"""
import json
import platform
import sys
from pathlib import Path


def run(stage5: str, out: str) -> int:
    sys.path.insert(0, str(Path(stage5).resolve()))
    from gettys5 import script as S, armyclock as AC
    from gettys5.strip_test import reference_run, _log
    header, lines = S.load(Path(stage5) / "scripts" / "scene-I1.jsonl")
    start, until = "Jul1 10:00", "Jul1 14:30"
    ticks = AC.parse_time(until) - AC.parse_time(start)
    logs = {}
    for name, ls in (("full", lines), ("stripped", S.strip_outcomes(lines))):
        for fps in (30, 144):
            clk = reference_run(header, ls, until_tick=ticks, fps=fps, start=start)
            logs[f"{name}@{fps}"] = _log(f"{name}@{fps}", clk, ticks)
    doc = {"scene": "I.1", "start": start, "until": until, "until_tick": ticks,
           "machine": {"python": platform.python_version(), "machine": platform.machine(),
                       "system": platform.system()},
           "logs": logs}
    Path(out).write_text(json.dumps(doc, indent=1, sort_keys=True) + "\n")
    n = {k: len(v["hashes"]) for k, v in logs.items()}
    print("wrote", out, "checkpoints", n)
    return 0


def check(expected: str, actual: str) -> int:
    e = json.loads(Path(expected).read_text())
    a = json.loads(Path(actual).read_text())
    ok = True
    print("expected from", e["machine"], "actual from", a["machine"])
    for k, le in e["logs"].items():
        la = a["logs"].get(k)
        if la is None:
            print(f"{k}: MISSING on actual"); ok = False; continue
        he, ha = le["hashes"], la["hashes"]
        if set(he) != set(ha):
            print(f"{k}: checkpoint sets differ ({len(he)} vs {len(ha)})"); ok = False; continue
        bad = [t for t in sorted(he, key=int) if he[t] != ha[t]]
        if bad:
            print(f"{k}: first mismatch at tick {bad[0]}, {len(bad)} of {len(he)} differ"); ok = False
        else:
            print(f"{k}: identical, {len(he)} checkpoints")
    # inside each machine: strip and frame cap must not change the world
    ref = a["logs"]["full@30"]["hashes"]
    for k in ("full@144", "stripped@30", "stripped@144"):
        if a["logs"][k]["hashes"] != ref:
            print(f"actual {k} differs from actual full@30"); ok = False
    print("SAME LOOP", "PASS" if ok else "FAIL")
    return 0 if ok else 1


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else ""
    if cmd == "run" and len(sys.argv) == 4:
        sys.exit(run(sys.argv[2], sys.argv[3]))
    if cmd == "check" and len(sys.argv) == 4:
        sys.exit(check(sys.argv[2], sys.argv[3]))
    print(__doc__); sys.exit(2)
