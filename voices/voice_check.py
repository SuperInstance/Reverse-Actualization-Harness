"""Check a voice layer against its tape.

  python3 voice_check.py <production-dir> <voices.jsonl>

Exit 0 only if: every NPC line on the tape has exactly one voice; each voice
names the hash of the tape line it re-says, and that line is unchanged; the
voice is not empty, not the same words as the placeholder, and not more than
twice as long plus 60 characters; and it adds no number and no capitalised
name that is not in the source line, the world's names, or a short list of
ordinary words. Whether repeats were identical is reported, not failed.
"""
import json, re, sys
from pathlib import Path

ORDINARY = {"I", "I'll", "I'm", "Sir", "Yes", "Aye", "Very", "Understood", "Right", "General", "The", "This",
            "That", "These", "Here", "Your", "You", "We", "It", "All", "Any", "Anything", "Each", "Every", "Of",
            "Well", "Now", "So", "And", "But", "Messages", "Orders", "Report", "Reports"}


def words(text):
    return set(re.findall(r"\b[A-Z][a-zA-Z']+\b", text))


def nums(text):
    return set(re.findall(r"\d+", text))


def main(prod, voices_path):
    p = Path(prod)
    world = json.loads((p / "world.json").read_text())
    tape = {json.loads(l)["seq"]: json.loads(l) for l in (p / "tape" / "tape.jsonl").read_text().splitlines()}
    npc_lines = {s for s, l in tape.items() if l["kind"] == "npc"}
    names = set()
    for r in world["rooms"].values():
        names |= words(r["name"])
        for e in r.get("equipment", {}).values():
            names |= words(e.get("name", "")) | words(e["manual"])
    for n in world["npcs"].values():
        names |= words(n["role"])
    faults, seen, same = [], set(), 0
    for raw in Path(voices_path).read_text().splitlines():
        v = json.loads(raw)
        s = v["seq"]
        if s in seen:
            faults.append(f"seq {s}: voiced twice")
        seen.add(s)
        src = tape.get(s)
        if not src or src["kind"] != "npc":
            faults.append(f"seq {s}: not an NPC line on the tape"); continue
        if v.get("hash") != src["hash"]:
            faults.append(f"seq {s}: voice names a different tape line")
        voice = (v.get("voice") or "").strip()
        if not voice:
            faults.append(f"seq {s}: empty voice"); continue
        if voice == src["text"]:
            faults.append(f"seq {s}: the voice repeats the placeholder word for word")
        if len(voice) > 2 * len(src["text"]) + 60:
            faults.append(f"seq {s}: the voice is {len(voice)} characters, far longer than the line it re-says")
        extra_n = nums(voice) - nums(src["text"])
        if extra_n:
            faults.append(f"seq {s}: the voice adds numbers {sorted(extra_n)}")
        extra_w = words(voice) - words(src["text"]) - names - ORDINARY
        if extra_w:
            faults.append(f"seq {s}: the voice adds names {sorted(extra_w)}")
        same += bool(v.get("repeats_identical"))
    missing = npc_lines - seen
    if missing:
        faults.append(f"NPC lines with no voice: {sorted(missing)}")
    print(f"{len(seen)} voices for {len(npc_lines)} NPC lines; repeats identical for {same}")
    print("\n".join(faults) or "VOICE CHECK PASS")
    return 1 if faults else 0


if __name__ == "__main__":
    sys.exit(main(*sys.argv[1:3]))
