"""Which escalations a lower rung could take over (note 038).

The signal-chain era's rule: each layer resolves what it can, hands the rest
up, and what the higher layer answers is what the lower layer learns next.
The harness keeps the rule and changes the destination: what moves down is a
script line (0.4), never weights.

This tool only reads a production tape. For every escalation it finds the
question, who handed it up, who answered and how. A question that the same
NPC handed up at least `min_count` times and that got the same answer every
time is a candidate to compile into that NPC's script. It is a candidate, not
a change: nothing is compiled here, and a candidate from a `Sim` room carries
the room's source, so it cannot pass for something learned in a `Real` one.

    python3 -m harness.distill <production dir> [--min 3] [--json]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

PROVENANCE = {"Sim": "SIMULATED", "Mixed": "SHADOWED", "Real": "REAL"}


def _norm(text: str | None) -> str:
    return " ".join((text or "").lower().split())


def escalations(world: dict, lines: list) -> list:
    by_seq = {l["seq"]: l for l in lines}
    answers = {}
    for l in lines:
        if l.get("answers") is not None:
            answers.setdefault(l["answers"], []).append(l)
    out = []
    for e in lines:
        if e.get("kind") != "npc" or e.get("act") != "escalate":
            continue
        q = by_seq.get(e.get("answers"), {})
        got = [a for a in answers.get(e["seq"], []) if a.get("by") == e.get("to")]
        a = got[0] if got else None
        out.append({
            "seq": e["seq"], "room": e["room"], "from": e.get("by"), "to": e.get("to"),
            "question_seq": q.get("seq"), "question": q.get("text"),
            "answer_seq": a and a["seq"], "answer": a and a.get("text"),
            "source": world.get("rooms", {}).get(e["room"], {}).get("source"),
        })
    return out


def candidates(world: dict, lines: list, min_count: int = 3) -> dict:
    groups: dict = {}
    for e in escalations(world, lines):
        key = (e["room"], e["from"], _norm(e["question"]))
        groups.setdefault(key, []).append(e)
    rows = []
    for (room, frm, q), es in sorted(groups.items()):
        answered = [e for e in es if e["answer_seq"] is not None]
        said = {_norm(e["answer"]) for e in answered}
        if len(answered) < len(es):
            verdict, why = "keep", f"{len(es) - len(answered)} of {len(es)} still wait for an answer"
        elif len(said) > 1:
            verdict, why = "keep", f"answered {len(said)} different ways"
        elif len(es) < min_count:
            verdict, why = "keep", f"seen {len(es)} times, fewer than {min_count}"
        else:
            verdict, why = "candidate", f"handed up {len(es)} times, answered the same way each time"
        src = es[0]["source"]
        rows.append({
            "room": room, "from": frm, "to": sorted({e["to"] for e in es}),
            "question": es[0]["question"], "answer": answered[0]["answer"] if answered else None,
            "times": len(es), "lines": [e["seq"] for e in es],
            "verdict": verdict, "why": why,
            "source": src, "provenance": PROVENANCE.get(src, "DRAWN"),
        })
    return {"min_count": min_count, "escalations": sum(r["times"] for r in rows), "rows": rows}


def render(report: dict) -> str:
    if not report["rows"]:
        return "No escalations on this tape: every question was resolved where it was asked."
    out = [f"{report['escalations']} escalations; a candidate needs {report['min_count']} identical answers."]
    for r in report["rows"]:
        out.append(f"- [{r['verdict']}] {r['from']} in {r['room']} ({r['provenance']}): "
                   f"\"{r['question']}\" -> \"{r['answer']}\" ({r['why']}; lines {r['lines']})")
    out.append("Nothing is compiled here. A candidate becomes a script line only in 0.4, "
               "and only from a room whose source matches where the script will run.")
    return "\n".join(out)


def load(prod: Path) -> tuple:
    world = json.loads((prod / "world.json").read_text())
    lines = [json.loads(x) for x in (prod / "tape" / "tape.jsonl").read_text().splitlines() if x.strip()]
    return world, lines


def main(argv: list) -> int:
    if not argv:
        print(__doc__); return 2
    prod = Path(argv[0])
    n = int(argv[argv.index("--min") + 1]) if "--min" in argv else 3
    report = candidates(*load(prod), min_count=n)
    print(json.dumps(report, indent=2) if "--json" in argv else render(report))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
