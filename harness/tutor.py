"""The tutor's walk: bring a greenhorn, agent or person, through a production's rooms.

  python3 -m harness.tutor <production-dir> [--start ADDRESS] [--seat SEAT] [--json]

Reads world.json and the tape. Starting at a room (the seat's room by default),
it walks the exits breadth first and, in each room, says what the room is, what
feeds it, the equipment there with its manual, the NPCs there with their rung and
what they may do, and the conversation kept in that room, but only what the
seat may see (W1). The walk is plain text, the same every time for the same
production, so an agent can read it as its onboarding and a person can follow it
on screen. --json gives the same walk as data for a UI to embed (stops, each
with its room, exits, equipment, NPCs and talk). The tutor here is a script, which is the rung's floor; a model or a
person in the tutor's seat says the same things in their own words.
"""
import argparse, json, sys
from collections import deque
from pathlib import Path

from .production import AUTONOMY_MEANS, room_log, visible_to

TALK = ("note", "order", "event", "npc", "enter")


def _order(world: dict, start: str, seat: str | None) -> list:
    """The room the walk starts in, the places the seat carries, then every room
    reachable by exits, breadth first."""
    rooms = world["rooms"]
    if start not in rooms:
        raise SystemExit(f"no room {start!r}; rooms: {', '.join(sorted(rooms))}")
    carried = sorted(a for a, r in rooms.items() if seat and r.get("carried_by") == seat and a != start)
    seen, order, q = {start, *carried}, [start] + carried, deque([start])
    while q:
        a = q.popleft()
        for d in sorted(rooms[a].get("exits", {})):
            to = rooms[a]["exits"][d]
            if to not in seen:
                seen.add(to); order.append(to); q.append(to)
    return order


def stops(world: dict, lines: list, start: str, seat: str | None = None) -> dict:
    """The walk as data: one stop per room reachable from start, breadth first."""
    rooms = world["rooms"]
    if start not in rooms:
        raise SystemExit(f"no room {start!r}; rooms: {', '.join(sorted(rooms))}")
    order = _order(world, start, seat)
    out = {"production": world.get("production"), "start": start, "seat": None, "stops": []}
    if seat:
        s = world.get("seats", {}).get(seat, {})
        out["seat"] = {"id": seat, "held_by": s.get("held_by"), "room": s.get("room")}
    for a in order:
        r = rooms[a]
        out["stops"].append({
            "address": a, "name": r["name"], "source": r["source"], "manual": r.get("manual"),
            "carried_by": r.get("carried_by"),
            "exits": [{"direction": d, "to": t} for d, t in sorted(r.get("exits", {}).items())],
            "equipment": [{"id": eq, "name": e.get("name", eq), "source": e["source"], "manual": e["manual"]}
                          for eq, e in sorted(r.get("equipment", {}).items())],
            "npcs": [{"id": n, "rung": x["rung"], "rung_means": AUTONOMY_MEANS[x["rung"]], "role": x["role"],
                      "may": x.get("may", [])}
                     for n, x in sorted(world.get("npcs", {}).items()) if x["room"] == a],
            "talk": [{"seq": l["seq"], "at": l.get("at"), "by": l.get("by", l.get("seat")), "kind": l["kind"],
                      "equipment": l.get("equipment"), "text": l.get("text")}
                     for l in room_log(lines, a) if l["kind"] in TALK and (seat is None or visible_to(l, seat, a))],
        })
    return out


def walk(world: dict, lines: list, start: str, seat: str | None = None) -> str:
    rooms = world["rooms"]
    order = _order(world, start, seat)
    out = [f"# A walk through {world.get('production', 'this production')}", ""]
    if seat:
        s = world.get("seats", {}).get(seat, {})
        out += [f"You are in the seat `{seat}`, held by {s.get('held_by', 'nobody')}. You may see what is said in the room you are in and in the places you carry, openly or to you.", ""]
    for i, a in enumerate(order, 1):
        r = rooms[a]
        exits = ", ".join(f"{d} to `{t}`" for d, t in sorted(r.get("exits", {}).items())) or "none"
        carried = f" You carry it with you." if seat and r.get("carried_by") == seat else ""
        out += [f"## {i}. {r['name']}", "", f"Address `{a}`. Fed by: {r['source']}. Exits: {exits}.{carried}", ""]
        if r.get("manual"):
            out += [r["manual"], ""]
        for eq, e in sorted(r.get("equipment", {}).items()):
            out += [f"- **{eq}** ({e['source']}): {e['manual']}"]
        npcs = [(n, x) for n, x in sorted(world.get("npcs", {}).items()) if x["room"] == a]
        for n, x in npcs:
            out += [f"- **{n}**, a {x['rung']} ({AUTONOMY_MEANS[x['rung']]}): {x['role']}"]
        talk = [l for l in room_log(lines, a) if l["kind"] in TALK
                and (seat is None or visible_to(l, seat, a))]
        if talk:
            if out[-1] != "":
                out += [""]
            out += ["Said in this room:" if not seat else "Said in this room, that you may see:", ""]
            for l in talk:
                where = f" beside {l['equipment']}" if l.get("equipment") else ""
                who = l.get("by") or l.get("seat") or ""
                out += [f"- {l.get('at', '')}{where}, {who}: {l['text']}"]
        out += [""]
    return "\n".join(out)


def main(argv=None):
    ap = argparse.ArgumentParser()
    ap.add_argument("production")
    ap.add_argument("--start")
    ap.add_argument("--seat")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args(argv)
    p = Path(a.production)
    world = json.loads((p / "world.json").read_text())
    lines = [json.loads(l) for l in (p / "tape" / "tape.jsonl").read_text().splitlines()]
    start = a.start or (world.get("seats", {}).get(a.seat, {}).get("room") if a.seat else None) or sorted(world["rooms"])[0]
    if a.json:
        print(json.dumps(stops(world, lines, start, a.seat), indent=1, ensure_ascii=False))
    else:
        print(walk(world, lines, start, a.seat))
    return 0


if __name__ == "__main__":
    sys.exit(main())
