"""A second recorder with its own file and its own beat (harness notes 015, 020, 033).

  python3 witness.py --out witness.jsonl --seconds 900 [--every 10]

It knows nothing about the tape. It writes a beat every --every seconds with
both clocks, so a reader can tell where the tape stopped while the witness
kept going.
"""
import argparse, json, os, time


def main():

    ap = argparse.ArgumentParser()
    ap.add_argument("--out", required=True)
    ap.add_argument("--seconds", type=float, required=True)
    ap.add_argument("--every", type=float, default=10.0)
    a = ap.parse_args()
    t0 = time.monotonic()
    n = 0
    with open(a.out, "w", buffering=1) as f:
        f.write(json.dumps({"header": 1, "kind": "witness", "every_s": a.every, "pid": os.getpid()}) + "\n")
        while time.monotonic() - t0 < a.seconds + 1e-9:
            n += 1
            f.write(json.dumps({"beat": n, "mono_ns": time.monotonic_ns(), "real_ns": time.time_ns()}) + "\n")
            time.sleep(max(0.0, t0 + n * a.every - time.monotonic()))


if __name__ == "__main__":
    main()
