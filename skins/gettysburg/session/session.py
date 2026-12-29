"""A played Gettysburg session on a production tape, and its exact replay (0.2).

  python3 session.py tape   <web-ui-dir> <played.json> <out-dir> [--held-by person|model|script]
  python3 session.py verify <web-ui-dir> <out-dir>

`played.json` is what `replay.mjs play` writes, or a visit record from the web
build wrapped as {"record": ...}. `tape` re-runs the record's commands with
`replay.mjs`, and writes every command onto a hash-chained tape in the place it
was made (the seat's room, or the place it asked about), with the world's state
hash after it. `verify` checks the tape (harness.production.verify), replays
the record again and requires every state hash, and the final one, to match.
"""
import argparse, copy, json, subprocess, sys, tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[2]))
sys.path.insert(0, str(HERE.parent))
from harness.production import Tape, verify  # noqa: E402
import scene_i1  # noqa: E402

UI_PLACES = {  # the web build's places beyond the map and tray, all carried by Lee's seat
    "cs/lee": "General Lee's seat", "cs/lee/eye": "Your eye", "cs/lee/orders": "The order book",
    "cs/lee/ribbon": "The time ribbon", "cs/lee/ledger": "The staff ledger",
}


def session_world(held_by: str) -> dict:
    w = copy.deepcopy(scene_i1.WORLD)
    w["production"] = "gettysburg-scene-i1-session"
    for a, name in UI_PLACES.items():
        w["rooms"][a] = {"name": name, "source": "Sim", "carried_by": "lee", "exits": {}, "equipment": {}}
    w["rooms"]["stage/referee"] = {"name": "The referee view", "source": "Sim", "exits": {}, "equipment": {},
                                   "manual": "Outside the battle. Opens only on a paused clock and gives no orders."}
    w["seats"]["lee"]["held_by"] = held_by
    return w


def replay(ui: Path, played: Path) -> dict:
    with tempfile.TemporaryDirectory() as d:
        out = Path(d) / "replayed.json"
        r = subprocess.run(["node", str(HERE / "replay.mjs"), "replay", str(ui), str(played), str(out)],
                           capture_output=True, text=True)
        if not out.exists():
            raise SystemExit(f"replay failed: {r.stdout}{r.stderr}")
        return {"exit": r.returncode, "said": r.stdout.strip(), **json.loads(out.read_text())}


def build(ui: Path, played: Path, held_by: str):
    world = session_world(held_by)
    rec = json.loads(played.read_text())
    record = rec.get("record", rec)
    rp = replay(ui, played)
    name = f"gettysburg-scene-i1-session-{record['state_hash'][:12]}"
    t = Tape(name)
    t.say("stage/director", "open", channel="director", by="director", text="A played session of Scene I.1",
          mode=record["mode"], feed=record["feed"], api=record["api"], held_by=held_by)
    for c, s in zip(record["commands"], rp["steps"]):
        room = s["args"].get("at") if s["cmd"] == "ask" else s["room"]
        if s["cmd"] in ("referee", "scrub"):
            room = "stage/referee"
        same = s["tick"] == c["tick"]
        extra = {"state_sha256": s["state_sha256"]} if same else {
            "state_sha256": None,
            "could_not_replay": f"the record does not say when this {c['cmd']} began; the replay ended it at {s['at']}"}
        t.say(room, "command", by="lee", cmd=c["cmd"], args=c.get("args", {}), ok=s["ok"], at=c["at"],
              tick=c["tick"], **extra)
    t.say("stage/director", "close", channel="director", by="director", text="The session's record ends",
          final_sha256=rp["final_sha256"], recorded_sha256=record["state_hash"], ended=record.get("ended"))
    return world, t, name, record


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["tape", "verify"]); ap.add_argument("ui")
    ap.add_argument("a"); ap.add_argument("b", nargs="?")
    ap.add_argument("--held-by", default="script")
    a = ap.parse_args(argv)
    ui = Path(a.ui)
    if a.cmd == "tape":
        out = Path(a.b)
        world, t, name, record = build(ui, Path(a.a), a.held_by)
        (out / "tape").mkdir(parents=True, exist_ok=True)
        (out / "world.json").write_text(json.dumps(world, indent=1, sort_keys=True, ensure_ascii=False) + "\n")
        (out / "tape" / "tape.jsonl").write_text(t.dumps())
        (out / "record.json").write_text(json.dumps({"record": record}, indent=1, ensure_ascii=False) + "\n")
        (out / "NAME").write_text(name + "\n")
        print(f"wrote {out}: {len(t.lines)} lines, tip {t.lines[-1]['hash'][:16]}")
        return 0
    out = Path(a.a)
    world = json.loads((out / "world.json").read_text())
    name = (out / "NAME").read_text().strip()
    lines = [json.loads(l) for l in (out / "tape" / "tape.jsonl").read_text().splitlines()]
    faults = verify(world, lines, name)
    rp = replay(ui, out / "record.json")
    cmds = [l for l in lines if l["kind"] == "command"]
    if len(cmds) != len(rp["steps"]):
        faults.append(f"REPLAY {len(cmds)} commands on the tape, {len(rp['steps'])} in the replay")
    unreplayed = 0
    for c, s in zip(cmds, rp["steps"]):
        if c["cmd"] != s["cmd"]:
            faults.append(f"REPLAY line {c['seq']}: the tape says {c['cmd']}, the replay {s['cmd']}"); break
        if c.get("state_sha256") is None:
            unreplayed += 1
            if not c.get("could_not_replay"):
                faults.append(f"REPLAY line {c['seq']}: no state hash and no reason"); break
            continue
        if (c["tick"], c["state_sha256"]) != (s["tick"], s["state_sha256"]):
            faults.append(f"REPLAY line {c['seq']} ({c['cmd']} at {c['at']}): the replay differs"); break
    close = lines[-1]
    if rp["final_sha256"] != close.get("recorded_sha256"):
        faults.append("REPLAY the final state differs from the one the session recorded")
    print(f"{len(lines)} lines, {len(cmds)} commands, {len(cmds) - unreplayed} replayed state for state, "
          f"{unreplayed} the record cannot place; final {rp['final_sha256'][:16]}")
    print("\n".join(faults) or "SESSION REPLAY PASS")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main())
