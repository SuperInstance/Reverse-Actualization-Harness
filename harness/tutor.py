"""The tutor's walk: bring a greenhorn, agent or person, through a production's rooms.

  python3 -m harness.tutor <production-dir> [--start ADDRESS] [--seat SEAT]

Reads world.json and the tape. Starting at a room (the seat's room by default),
it walks the exits breadth first and, in each room, says what the room is, what
feeds it, the equipment there with its manual, the NPCs there with their rung and
what they may do, and the conversation kept in that room, but only what the
seat may see (W1). The walk is plain text, the same every time for the same
production, so an agent can read it as its onboarding and a person can follow it
on screen. The tutor here is a script, which is the rung's floor; a model or a
person in the tutor's seat says the same things in their own words.
"""
import argparse, json, sys
from collections import deque
from pathlib import Path

from .production import AUTONOMY_MEANS, room_log, visible_to


def walk(world: dict, lines: list, start: str, seat: str | None = None) -> str:
    rooms = world["rooms"]
    if start not in rooms:
        raise SystemExit(f"no room {start!r}; rooms: {', '.join(sorted(rooms))}")
    seen, order, q = {start}, [], deque([start])
    while q:
        a = q.popleft()
        order.append(a)
        for d in sorted(rooms[a].get("exits", {})):
            to = rooms[a]["exits"][d]
            if to not in seen:
                seen.add(to); q.append(to)
    out = [f"# A walk through {world.get('production', 'this production')}", ""]
    if seat:
        s = world.get("seats", {}).get(seat, {})
        out += [f"You are in the seat `{seat}`, held by {s.get('held_by', 'nobody')}. You may see what is said in the room you are in, openly or to you.", ""]
    for i, a in enumerate(order, 1):
        r = rooms[a]
        exits = ", ".join(f"{d} to `{t}`" for d, t in sorted(r.get("exits", {}).items())) or "none"
        out += [f"## {i}. {r['name']}", "", f"Address `{a}`. Fed by: {r['source']}. Exits: {exits}.", ""]
        for eq, e in sorted(r.get("equipment", {}).items()):
            out += [f"- **{eq}** ({e['source']}): {e['manual']}"]
        npcs = [(n, x) for n, x in sorted(world.get("npcs", {}).items()) if x["room"] == a]
        for n, x in npcs:
            out += [f"- **{n}**, a {x['rung']} ({AUTONOMY_MEANS[x['rung']]}): {x['role']}"]
        talk = [l for l in room_log(lines, a) if l["kind"] in ("note", "order", "event")
                and (seat is None or visible_to(l, seat, a))]
        if talk:
            if out[-1] != "":
                out += [""]
            out += ["Said in this room:" if not seat else "Said in this room, that you may see:", ""]
            for l in talk:
                where = f" beside {l['equipment']}" if l.get("equipment") else ""
                out += [f"- {l.get('at', '')}{where}: {l['text']}"]
        out += [""]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("production")
    ap.add_argument("--start")
    ap.add_argument("--seat")
    a = ap.parse_args(argv)
    p = Path(a.production)
    world = json.loads((p / "world.json").read_text())
    lines = [json.loads(l) for l in (p / "tape" / "tape.jsonl").read_text().splitlines()]
    start = a.start or (world.get("seats", {}).get(a.seat, {}).get("room") if a.seat else None) or sorted(world["rooms"])[0]
    print(walk(world, lines, start, a.seat))
    return 0


if __name__ == "__main__":
    sys.exit(main())
