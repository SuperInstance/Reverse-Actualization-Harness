"""Gettysburg Scene I.1 (Lee at Cashtown) as a production: rooms, equipment,
NPCs and seats, with the scene's beats on a hash-chained tape.

  python3 scene_i1.py build  <stage5-dir> <out-dir>    write the production
  python3 scene_i1.py verify <stage5-dir> <out-dir>    re-check it, by name

The world underneath is the stage 5 reference world, untouched: the fixed-step
clock, the army clock and the typed script. This file only says where each beat
happens (which room, next to which equipment, seen by whom) and writes it down.
verify checks the chain, rooms and W1 (harness.production), then rebuilds the
production and requires the same bytes, then strips every OUTCOME and requires
the same world at every moment: the fiction plays itself.
"""
import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1]))
from harness.production import Tape, verify, canon, sha, view_fields  # noqa: E402

NAME = "2026-12-29-gettysburg-scene-i1"
HQ, PIKE, RIDGE, DIRECTOR = "cs/hq/cashtown", "cs/road/chambersburg-pike", "cs/ridge/west-of-town", "stage/director"
MAP, TRAY = "cs/lee/map", "cs/lee/tray"   # the same addresses as the web UI's places
PLACE = {"lee_map": MAP, "lee_tray": TRAY}
# Script lines spoken to someone in the room, by line number: the staff officer is
# addressed by Stage 4's line 12 ("Lee to staff ..."). [A]: the addressee is read
# from the line's words; the script format has no "to" field yet.
ADDRESSED = {12: "staff_officer"}
# What each NPC says, deterministic. The staff officer's voice is a fiction device
# generated from Lee's paper (Stage 4's GLOSS 18); these words are placeholders [A]
# that a model may re-voice (fleet quest 240) without changing what is said.
STAFF_ACK = "Understood, sir. Anything addressed to Cashtown goes east along the pike after you; the post holds."
MOMENT_EVERY = 1800  # ticks (seconds of battle time) between moments on the tape [A]

WORLD = {
    "production": NAME,
    "skin": "gettysburg-1863",
    "note": "Every room, piece of equipment and NPC here is Sim. Positions, times and yards marked [A] in the script are placeholders so the reference world can run; none is history.",
    "rooms": {
        HQ: {"name": "Army of Northern Virginia headquarters, Cashtown", "source": "Sim",
             "exits": {"east": PIKE}, "equipment": {}},
        PIKE: {"name": "The Chambersburg Pike, Cashtown to Gettysburg", "source": "Sim",
               "exits": {"west": HQ, "east": RIDGE}, "equipment": {}},
        RIDGE: {"name": "The ridge west of the town", "source": "Sim",
                "exits": {"west": PIKE}, "equipment": {}},
        MAP: {"name": "Lee's paper map", "source": "Sim", "carried_by": "lee", "exits": {}, "equipment": {},
              "manual": "Holds only what was reported to you, each mark with who sent it and when it was observed. It goes where you go, and so does what was said into it."},
        TRAY: {"name": "Lee's tray", "source": "Sim", "carried_by": "lee", "exits": {}, "equipment": {},
               "manual": "Standing orders and the choices waiting on the commander, newest on top. An order with a condition expires when the condition is met."},
        DIRECTOR: {"name": "The director's room: the script, predictions and moments", "source": "Sim",
                   "exits": {},
                   "equipment": {"script": {"name": "the script", "source": "Sim", "manual": "The typed script (item 16): ORDER lines are inputs, OUTCOME lines are predictions the world never reads, GLOSS lines say what is not performed and when it returns."}}},
    },
    "npcs": {
        "staff_officer": {"room": HQ, "rung": "shopkeeper", "role": "Holds the post when Lee rides out. Knows the couriers who come and go; forwards messages east along the pike and never acts (Stage 3 default [A]). A fiction device, no historical person.", "may": ["forward", "answer"], "clients": ["lee", "courier_1", "courier_2"]},
        "courier_1": {"room": HQ, "rung": "fixture", "role": "Carries one message when handed it, along the pike, at the courier system's pace.", "may": ["carry"]},
        "courier_2": {"room": HQ, "rung": "fixture", "role": "Carries one message when handed it.", "may": ["carry"]},
        "narrator": {"room": HQ, "rung": "tutor", "role": "Guides a visitor new to the game through the headquarters: what the map and the tray are for and how to read them. Answers with a source or says unknown (D4).", "may": ["guide", "answer"]},
    },
    "seats": {
        "lee": {"room": HQ, "held_by": "script", "note": "In free play a visitor holds this seat. In this run the historical replay lines hold it."},
    },
}


def _load(stage5: Path):
    sys.path.insert(0, str(stage5.resolve()))
    from gettys5 import script as S, armyclock as AC  # noqa: E402
    from gettys5.clock import Clock  # noqa: E402
    from gettys5.world import World  # noqa: E402
    return S, AC, Clock, World


def build(stage5: Path, *, strip: bool = False):
    S, AC, Clock, World = _load(stage5)
    header, lines = S.load(stage5 / "scripts" / "scene-I1.jsonl")
    if strip:
        lines = S.strip_outcomes(lines)
    start = header["starts"]
    t0 = AC.parse_time(start)
    until = AC.parse_time(header["ends"]) - t0
    fic = lambda tick: AC.fmt_time(t0 + tick)  # noqa: E731
    tape = Tape(NAME)
    script_hash = sha((stage5 / "scripts" / "scene-I1.jsonl").read_bytes())
    tape.say(DIRECTOR, "open", channel="director", by="director", at=fic(0), tick=0,
             text=f"Scene I.1, {header['title']}, opens at {start}", script_sha256=script_hash, stripped=strip)
    for ln in lines:
        if ln["type"] == "OUTCOME":
            tape.say(DIRECTOR, "prediction", channel="director", by="director", n=ln["n"], window=ln.get("window"),
                     check=ln.get("check"), text=ln["line"], registered="before the run")
        elif ln["type"] == "GLOSS":
            tape.say(DIRECTOR, "gloss", channel="director", by=ln["owner"], n=ln["n"], returns=ln["returns"], text=ln["line"])
    ins = S.inputs(header, lines, start=start)
    by_tick = {}
    for t, inp in ins:
        by_tick.setdefault(t, []).append(inp)
    numbered = {i: ln for i, ln in enumerate(lines)}
    # the tutor walks the newcomer in the seat through the headquarters, before the first beat
    for place in (MAP, TRAY):
        tape.say(place, "npc", by="narrator", act="guide", to="lee", at=fic(0), tick=0,
                 text=f"This is {WORLD['rooms'][place]['name']}. " + WORLD["rooms"][place]["manual"])
    clk = Clock(World(), checkpoint_every=60)
    for t, inp in ins:
        clk.schedule(t, inp)
    seat_room = HQ
    seen_events = 0
    for tick in range(0, until + 1):
        clk.run_to(tick)
        st = clk.world.state()
        for ev in st["events"][seen_events:]:
            if ev["event"] == "arrived":
                seat_room = RIDGE
                tape.say(RIDGE, "enter", seat="lee", at=fic(ev["tick"]), tick=ev["tick"],
                         text=f"{ev['unit']} arrives at {ev['pos_mm'] // 1000} yd")
            else:
                tape.say(seat_room, "event", by="world", at=fic(ev["tick"]), tick=ev["tick"],
                         text=f"{ev['unit']} {ev['event']} at {ev['pos_mm'] // 1000} yd")
        seen_events = len(st["events"])
        leaving = False
        for inp in by_tick.get(tick, []):
            ln = numbered[inp["seq"]]
            if inp["verb"] == "say" and ln["n"] in ADDRESSED:
                said = tape.say(HQ, "note", by="lee", to=ADDRESSED[ln["n"]],
                                n=ln["n"], at=fic(tick), tick=tick, text=ln["line"], source=ln.get("source"))
                tape.say(HQ, "npc", by=ADDRESSED[ln["n"]], act="answer", answers=said["seq"], to="lee",
                         at=fic(tick), tick=tick, text=STAFF_ACK)
            elif inp["verb"] == "say":
                tape.say(PLACE[inp["seat"]], "note", visibility="seat:lee", by="lee" if inp["seat"] == "lee_tray" else "report",
                         n=ln["n"], at=fic(tick), tick=tick, text=ln["line"], source=ln.get("source"))
            elif inp["verb"] == "enter":
                tape.say(HQ, "order", by="lee", n=ln["n"], at=fic(tick), tick=tick, text=ln["line"], source=ln.get("source"))
            elif inp["verb"] in ("move", "depart"):
                tape.say(HQ, "order", by="lee", n=ln["n"], at=fic(tick), tick=tick, text=ln["line"], source=ln.get("source"))
                leaving = True
            elif inp["verb"] in ("halt", "hold"):
                tape.say(seat_room, "order", by="lee", n=ln["n"], at=fic(tick), tick=tick, text=ln["line"], source=ln.get("source"))
        if leaving:
            seat_room = PIKE
            tape.say(PIKE, "enter", seat="lee", at=fic(tick), tick=tick, text="Lee and two aides ride out onto the pike")
        if tick % MOMENT_EVERY == 0 or tick == until:
            tape.say(DIRECTOR, "moment", channel="director", by="clock", at=fic(tick), tick=tick,
                     world_sha256=clk.state_hash())
            vf = view_fields(WORLD, tape.lines, "lee")
            assert vf["seat_room"] == seat_room
            tape.say(seat_room, "view", channel="director", by="stage", at=fic(tick), tick=tick, **vf)
    if not strip:
        ev = S.evaluate(header, lines, clk.world.state(), start=start)
        for e in ev:
            score = {"hit": 1, "failed": -1, "manual": 0}[e["status"]]
            tape.say(DIRECTOR, "score", channel="director", by="referee", n=e["n"], status=e["status"], ternary=score,
                     text={"hit": "the world did it inside the window", "failed": "the world did not",
                           "manual": "no machine check: a person must look"}[e["status"]])
    tape.say(DIRECTOR, "close", channel="director", by="director", at=fic(until), tick=until, text="Scene I.1 closes")
    return WORLD, tape


def write(out: Path, world, tape):
    (out / "tape").mkdir(parents=True, exist_ok=True)
    (out / "world.json").write_text(json.dumps(world, indent=1, sort_keys=True, ensure_ascii=False) + "\n")
    (out / "tape" / "tape.jsonl").write_text(tape.dumps())
    kinds = {}
    for l in tape.lines:
        kinds[l["kind"]] = kinds.get(l["kind"], 0) + 1
    rooms = {}
    for l in tape.lines:
        rooms[l["room"]] = rooms.get(l["room"], 0) + 1
    md = [f"# {NAME}", "", "Gettysburg Scene I.1, Lee at Cashtown, July 1 10:00 to 14:30, as a production.",
          "Built by `skins/gettysburg/scene_i1.py` from the stage 5 reference world. Every room, piece of equipment",
          "and NPC is Sim; Lee's seat is held by the historical replay lines.", "",
          f"Tape: {len(tape.lines)} lines, tip `{tape.lines[-1]['hash'][:16]}`.", "",
          "| Line kind | Count |", "|---|---:|"] + [f"| {k} | {v} |" for k, v in sorted(kinds.items())] + \
         ["", "| Room | Lines kept there |", "|---|---:|"] + [f"| `{k}` | {v} |" for k, v in sorted(rooms.items())] + \
         ["", "Lee's map and tray are places he carries (cs/lee/map, cs/lee/tray, the web UI's addresses): what is said",
          "into them goes with him. He also remembers what he saw in a room after he leaves it; each view lists the",
          "talk of the rooms he is in (shown) and the rest he remembers (carried). The Narrator (tutor) walks the seat through the map and tray at the",
          "start; the staff officer (shopkeeper) answers Lee's order to the staff, and only that. The couriers",
          "(fixtures) are not handed a message in this scene, so they stay silent.", "",
          "Not modelled yet: the courier system, the sound log, dice, and any NPC voice beyond the placeholder words."]
    (out / "PRODUCTION.md").write_text("\n".join(md) + "\n")


def main(argv):
    if len(argv) != 3 or argv[0] not in ("build", "verify"):
        print(__doc__); return 2
    stage5, out = Path(argv[1]), Path(argv[2])
    if argv[0] == "build":
        world, tape = build(stage5)
        write(out, world, tape)
        print(f"wrote {out}: {len(tape.lines)} lines, tip {tape.lines[-1]['hash'][:16]}")
        return 0
    world = json.loads((out / "world.json").read_text())
    lines = [json.loads(l) for l in (out / "tape" / "tape.jsonl").read_text().splitlines()]
    faults = verify(world, lines, NAME)
    w2, t2 = build(stage5)
    if t2.dumps() != (out / "tape" / "tape.jsonl").read_text():
        faults.append("REPLAY a rebuild from the script does not give the same tape bytes")
    if canon(w2) != canon(world):
        faults.append("REPLAY the world spec on disk is not the one the builder writes")
    _, ts = build(stage5, strip=True)
    full_m = [(l["tick"], l["world_sha256"]) for l in lines if l["kind"] == "moment"]
    strip_m = [(l["tick"], l["world_sha256"]) for l in ts.lines if l["kind"] == "moment"]
    if full_m != strip_m:
        faults.append("STRIP the world differs at a moment once the OUTCOMEs are taken out")
    print(f"{len(lines)} lines, {len(full_m)} moments, tip {lines[-1]['hash'][:16]}")
    print("\n".join(faults) or "PRODUCTION VERIFY PASS")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
