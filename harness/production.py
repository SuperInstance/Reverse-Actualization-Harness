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
             equipment {id: {manual, source}}}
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
"""
from __future__ import annotations

import hashlib
import json

AUTONOMY = ["fixture", "shopkeeper", "guard", "tutor", "officer"]
AUTONOMY_MEANS = {
    "fixture": "speaks only when its equipment is used; no memory",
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


def check_world(world: dict) -> list:
    faults = []
    rooms = world.get("rooms", {})
    for addr, r in rooms.items():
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


def verify(world: dict, lines: list, name: str) -> list:
    """Every fault found, by name. An empty list is a pass."""
    faults = check_world(world)
    rooms = world.get("rooms", {})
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
        elif l.get("equipment") and l["equipment"] not in rooms[l["room"]].get("equipment", {}):
            faults.append(f"ROOM line {i} names equipment {l['equipment']} that is not in {l['room']}")
        if l.get("kind") == "view":
            seat, room = l["seat"], l["seat_room"]
            for s in l.get("shown", []):
                if s >= i or s not in by_seq:
                    faults.append(f"W1 line {i}: view of {seat} shows a line from its future ({s})")
                elif not visible_to(by_seq[s], seat, room):
                    faults.append(f"W1 line {i}: view of {seat} in {room} shows line {s}, which it may not see")
            expect = [s for s, x in by_seq.items() if s < i and x.get("kind") != "view" and visible_to(x, seat, room)]
            if sorted(l.get("shown", [])) != expect:
                faults.append(f"W1 line {i}: view of {seat} leaves out lines it may see")
    return faults


def room_log(lines: list, room: str, equipment: str | None = None) -> list:
    """The conversation kept in a room, or next to one piece of equipment."""
    return [l for l in lines if l["room"] == room and (equipment is None or l.get("equipment") == equipment)]
