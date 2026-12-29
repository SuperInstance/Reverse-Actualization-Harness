"""Record the machine's own temperature sensors to a tape, one line a tick.

  python3 record.py --out tape.jsonl --seconds 720 [--hz 1] [--sysfs /sys/class/thermal]

Each line carries both clocks (monotonic and wall) and every zone. A zone that
cannot be read is written as null with status "could_not_read" and the reason:
"I could not look" is never written as a number (harness notes 028 and 030).
The recorder stops cleanly after --seconds with no close marker, on purpose:
a clean stop is invisible from inside the tape (note 015), and the witness
is what has to find it.
"""
import argparse, json, math, os, time
from pathlib import Path


def zones(root: Path):
    out = []
    for z in sorted(root.glob("thermal_zone*"), key=lambda p: int(p.name[12:] or 0)):
        try:
            name = (z / "type").read_text().strip()
        except OSError:
            name = z.name
        out.append((z.name, name, z / "temp"))
    return out


def read(path: Path):
    try:
        raw = path.read_text().strip()
        v = float(raw)
    except (OSError, ValueError) as e:
        return None, f"{type(e).__name__}: {e}"[:120]
    if not math.isfinite(v):
        return None, f"non-finite reading {raw!r}"
    return v / 1000.0, None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--seconds", type=float, required=True)
    ap.add_argument("--hz", type=float, default=1.0)
    ap.add_argument("--sysfs", default="/sys/class/thermal")
    a = ap.parse_args()
    zs = zones(Path(a.sysfs))
    period = 1.0 / a.hz
    t0 = time.monotonic()
    seq = 0
    with open(a.out, "w", buffering=1) as f:
        f.write(json.dumps({"header": 1, "kind": "thermal", "unit": "degC", "frame": "sensor die",
                            "resolution": "as reported by sysfs (millidegrees)", "clock": "CLOCK_MONOTONIC and CLOCK_REALTIME, ns",
                            "zones": [{"id": i, "name": n} for i, n, _ in zs], "pid": os.getpid()}) + "\n")
        while True:
            now = time.monotonic()
            if now - t0 >= a.seconds:
                break
            seq += 1
            line = {"seq": seq, "mono_ns": time.monotonic_ns(), "real_ns": time.time_ns(), "zones": {}}
            for zid, name, p in zs:
                v, why = read(p)
                line["zones"][zid] = {"degC": v, "status": "ok"} if why is None else \
                    {"degC": None, "status": "could_not_read", "reason": why}
            f.write(json.dumps(line, sort_keys=True) + "\n")
            nxt = t0 + seq * period
            time.sleep(max(0.0, nxt - time.monotonic()))


if __name__ == "__main__":
    main()
