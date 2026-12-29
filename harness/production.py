"""A production: a MUD the engineers build room by room, played on a hash-chained tape.

The engine is an operational fiction (note 035). Its laws, as Casey put the stage:
a team of engineers with a blank-slate MUD builds it out room by room, with
addresses connecting the rooms, equipment in the rooms with manuals on how to use
it, and NPCs of varying autonomy, from a shopkeeper who knows his clients to a
guard who gets a little bored and chats, to a tutor who guides a greenhorn agent
or person through the system. Conversations stay in the room where they were
asked, next to the equipment they are about.

So a production has:
  rooms      address -> {name, exits {direction: address}, source Sim|Mixed|Real,
             equipment {id: {manual, source}}, manual?, carried_by?}
             A room with carried_by is a place a seat carries with it (Lee's
             map, his tray): what is said there goes wherever the seat goes.
  npcs       id -> {room, rung (AUTONOMY), role, may [verbs]}
  seats      id -> {room, held_by person|model|script|empty}
and a tape where every line is said in a room (and, when it is about a piece of
equipment, next to it), chained to the line before by sha256.

Rules checked by verify():
  CHAIN       seq runs 1..N; each line's prev is the hash of the line before
              (the first's is the genesis hash); each hash is right
  ROOM        every line names a room the production has; every equipment it
              names is in that room
  W1          a seat's view holds only lines it may see: lines in the room it is
              in at that moment, public or whispered to it; never director lines,
              never another seat's whispers (the stage's exclusion invariant)
  LABEL       every room, piece of equipment and seat says what it is fed by
  MEMORY      a seat remembers what was said in a room while it was there, and
              what it read there; a view lists the room's talk it may see
              (shown) and everything else it remembers (carried), exactly
  RUNG        an NPC speaks only as its rung allows: a fixture or shopkeeper
              only in answer to someone in its own room (a shopkeeper also to
              its known clients), a guard may start talk but only in its room,
              a tutor may start talk anywhere it walks, and no NPC holds the
              officer rung in 0.1; every act is one the NPC's `may` lists

A seat changes room with a line of kind "enter" (seat, in the room it enters).
An NPC speaks with a line of kind "npc" (by, act, and answers=seq when it
answers someone).
"""
from __future__ import annotations

import hashlib
import json

AUTONOMY = ["fixture", "shopkeeper", "guard", "tutor", "officer"]
AUTONOMY_MEANS = {
    "fixture": "speaks only when someone uses it or speaks to it; no memory",
    "shopkeeper": "answers in its room and knows its regular clients; never leaves, never starts",
    "guard": "keeps its room, notices who passes, and may start small talk; acts only inside its room",
    "tutor": "walks a greenhorn, agent or person, through the rooms and their manuals until they can work alone",
    "officer": "acts in the fiction on its own judgement, across rooms; the rung no NPC holds in 0.1",
}
SOURCES = ("Sim", "Mixed", "Real")
HELD_BY = ("person", "model", "script", "empty")


def canon(obj) -> bytes:
    return json.dumps(obj, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def genesis(name: str) -> str:
    return sha(b"production-genesis:" + name.encode("utf-8"))


class Tape:
    def __init__(self, name: str):
        self.name = name
        self.lines: list = []

    def say(self, room: str, kind: str, **fields) -> dict:
        prev = self.lines[-1]["hash"] if self.lines else genesis(self.name)
        line = {"seq": len(self.lines) + 1, "room": room, "kind": kind, "prev": prev, **fields}
        line["hash"] = sha(canon({k: v for k, v in line.items() if k != "hash"}))
        self.lines.append(line)
        return line

    def dumps(self) -> str:
        return "".join(json.dumps(l, sort_keys=True, ensure_ascii=False) + "\n" for l in self.lines)


def visible_to(line: dict, seat: str, room: str) -> bool:
    if line.get("channel") == "director":
        return False
    if line["room"] != room:
        return False
    vis = line.get("visibility", "all")
    return vis == "all" or vis == f"seat:{seat}"


def present(world: dict, seat: str, room: str) -> list:
    """The rooms a seat is in: the one it stands in, and the places it carries."""
    return [room] + sorted(a for a, r in world.get("rooms", {}).items() if r.get("carried_by") == seat and a != room)


def sees(world: dict, line: dict, seat: str, room: str) -> bool:
    return any(visible_to(line, seat, r) for r in present(world, seat, room))


def check_world(world: dict) -> list:
    faults = []
    rooms = world.get("rooms", {})
    for addr, r in rooms.items():
        if r.get("carried_by") and r["carried_by"] not in world.get("seats", {}):
            faults.append(f"ROOM {addr} is carried by {r['carried_by']}, who is not a seat")
        if r.get("source") not in SOURCES:
            faults.append(f"LABEL room {addr} has no source")
        for d, to in r.get("exits", {}).items():
            if to not in rooms:
                faults.append(f"ROOM exit {d} from {addr} leads to unknown {to}")
        for eq, e in r.get("equipment", {}).items():
            if not e.get("manual"):
                faults.append(f"LABEL equipment {eq} in {addr} has no manual")
            if e.get("source") not in SOURCES:
                faults.append(f"LABEL equipment {eq} in {addr} has no source")
    for n, npc in world.get("npcs", {}).items():
        if npc.get("rung") not in AUTONOMY:
            faults.append(f"LABEL npc {n} has no rung on the autonomy ladder")
        if npc.get("room") not in rooms:
            faults.append(f"ROOM npc {n} is in unknown room {npc.get('room')}")
    for s, seat in world.get("seats", {}).items():
        if seat.get("held_by") not in HELD_BY:
            faults.append(f"LABEL seat {s} does not say who holds it")
    return faults


def check_npc_line(world: dict, l: dict, by_seq: dict) -> list:
    i, n = l["seq"], l.get("by")
    npc = world.get("npcs", {}).get(n)
    if npc is None:
        return [f"RUNG line {i}: npc line by {n!r}, who is not an NPC here"]
    rung, faults = npc.get("rung"), []
    if l.get("act") == "escalate":
        faults += check_escalation(world, l, by_seq, npc)
    elif l.get("act") not in npc.get("may", []):
        faults.append(f"RUNG line {i}: {n} may not {l.get('act')!r}")
    if rung == "officer":
        faults.append(f"RUNG line {i}: {n} holds the officer rung, which no NPC may hold in 0.1")
    if rung != "tutor" and l["room"] != npc.get("room"):
        faults.append(f"RUNG line {i}: {n} is a {rung} and spoke outside its room")
    if rung in ("fixture", "shopkeeper"):
        a = by_seq.get(l.get("answers"))
        if a is None or l.get("answers", i) >= i:
            faults.append(f"RUNG line {i}: {n} is a {rung} and may not start talk")
        elif a["room"] != npc.get("room"):
            faults.append(f"RUNG line {i}: {n} answers a line said outside its room")
        elif not (a.get("to") == n or (rung == "shopkeeper" and a.get("by") in npc.get("clients", []))):
            faults.append(f"RUNG line {i}: {n} answers a line not addressed to it" +
                          ("" if rung == "fixture" else " nor said by a known client"))
    return faults


def check_escalation(world: dict, l: dict, by_seq: dict, npc: dict) -> list:
    """Any NPC may hand a question it cannot resolve up the ladder (note 038).

    The hand-up is a line in the same room: it answers the question it could not
    resolve and is addressed to a higher rung, or to a seat (a person or a model,
    above every NPC). Who resolved a question is then always on the tape."""
    i, n, faults = l["seq"], l.get("by"), []
    q = by_seq.get(l.get("answers"))
    if q is None or l.get("answers", i) >= i:
        faults.append(f"RUNG line {i}: {n} escalates without naming the earlier line it could not resolve")
    elif q["room"] != l["room"]:
        faults.append(f"RUNG line {i}: {n} escalates a line said in another room")
    up = l.get("to")
    if up in world.get("seats", {}):
        return faults
    other = world.get("npcs", {}).get(up)
    if other is None:
        faults.append(f"RUNG line {i}: {n} escalates to {up!r}, who is neither a seat nor an NPC here")
    elif AUTONOMY.index(other.get("rung")) <= AUTONOMY.index(npc.get("rung")):
        faults.append(f"RUNG line {i}: {n} ({npc.get('rung')}) escalates to {up} ({other.get('rung')}), which is not higher")
    return faults


def verify(world: dict, lines: list, name: str) -> list:
    """Every fault found, by name. An empty list is a pass."""
    faults = check_world(world)
    rooms = world.get("rooms", {})
    seats = world.get("seats", {})
    where = {s: v.get("room") for s, v in seats.items()}
    memory = {s: set() for s in seats}
    prev = genesis(name)
    by_seq = {}
    for i, l in enumerate(lines, 1):
        if l.get("seq") != i:
            faults.append(f"CHAIN seq {l.get('seq')} where {i} was due"); break
        if l.get("prev") != prev:
            faults.append(f"CHAIN line {i}: prev does not match the line before")
        h = sha(canon({k: v for k, v in l.items() if k != "hash"}))
        if l.get("hash") != h:
            faults.append(f"CHAIN line {i}: RECEIPT_HASH_MISMATCH")
        prev = l.get("hash")
        by_seq[i] = l
        if l.get("room") not in rooms:
            faults.append(f"ROOM line {i} is in unknown room {l.get('room')}")
            continue
        if l.get("equipment") and l["equipment"] not in rooms[l["room"]].get("equipment", {}):
            faults.append(f"ROOM line {i} names equipment {l['equipment']} that is not in {l['room']}")
        kind = l.get("kind")
        if kind == "enter":
            if l.get("seat") not in seats:
                faults.append(f"MEMORY line {i}: unknown seat {l.get('seat')!r} enters {l['room']}")
            else:
                where[l["seat"]] = l["room"]
        if kind == "npc":
            faults += check_npc_line(world, l, by_seq)
        if kind == "view":
            seat, room = l.get("seat"), l.get("seat_room")
            if seat in where and room != where[seat]:
                faults.append(f"MEMORY line {i}: view puts {seat} in {room}, but the tape has it in {where[seat]}")
            for s in l.get("shown", []) + l.get("carried", []):
                if s >= i or s not in by_seq:
                    faults.append(f"W1 line {i}: view of {seat} names a line from its future ({s})")
            for s in l.get("shown", []):
                if s in by_seq and not sees(world, by_seq[s], seat, room):
                    faults.append(f"W1 line {i}: view of {seat} in {room} shows line {s}, which it may not see")
            expect = [s for s, x in by_seq.items() if s < i and x.get("kind") != "view" and sees(world, x, seat, room)]
            if sorted(l.get("shown", [])) != expect:
                faults.append(f"W1 line {i}: view of {seat} leaves out lines it may see")
            if seat in memory:
                carried = sorted(memory[seat] - set(expect))
                if sorted(l.get("carried", [])) != carried:
                    faults.append(f"MEMORY line {i}: {seat} carries {sorted(l.get('carried', []))}, "
                                  f"but remembers {carried}")
                for s in l.get("carried", []):
                    if s not in memory[seat]:
                        faults.append(f"W1 line {i}: {seat} carries line {s}, which it never saw")
                memory[seat] |= set(expect)
        elif kind not in ("enter",):
            for s, r in where.items():
                if sees(world, l, s, r):
                    memory[s].add(i)
    return faults


def remembered(world: dict, lines: list, seat: str) -> list:
    """What a seat remembers at the end of the tape: what it saw said, and what it read."""
    where = world["seats"][seat]["room"]
    mem = set()
    for l in lines:
        if l.get("kind") == "enter" and l.get("seat") == seat:
            where = l["room"]
        elif l.get("kind") == "view" and l.get("seat") == seat:
            mem |= set(l.get("shown", []))
        elif l.get("kind") != "view" and sees(world, l, seat, where):
            mem.add(l["seq"])
    return sorted(mem)


def room_log(lines: list, room: str, equipment: str | None = None) -> list:
    """The conversation kept in a room, or next to one piece of equipment."""
    return [l for l in lines if l["room"] == room and (equipment is None or l.get("equipment") == equipment)]


def seat_room(world: dict, lines: list, seat: str) -> str:
    where = world["seats"][seat]["room"]
    for l in lines:
        if l.get("kind") == "enter" and l.get("seat") == seat:
            where = l["room"]
    return where


def view_fields(world: dict, lines: list, seat: str) -> dict:
    """The fields of a view line for a seat now: its room, the room's talk it may
    see (shown) and what else it remembers (carried)."""
    room = seat_room(world, lines, seat)
    shown = [l["seq"] for l in lines if l.get("kind") != "view" and sees(world, l, seat, room)]
    carried = sorted(set(remembered(world, lines, seat)) - set(shown))
    return {"seat": seat, "seat_room": room, "shown": shown, "carried": carried}
