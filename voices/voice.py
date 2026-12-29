"""Give the production's NPC lines a local model's voice, as a layer beside the tape.

  python3 voice.py <production-dir> <out voices.jsonl> [--model NAME] [--runs 2]

The tape is never changed: the words on it are the deterministic placeholders,
and what the NPC may say is fixed by its rung. A voice only re-says a line in
character. Each voice is written with the hash of the tape line it re-says, so
a reader can always find the original. Uses the local Ollama API at
127.0.0.1:11434, temperature 0 and a fixed seed; --runs repeats every call so
the check can report whether the voice is the same each time.
"""
import argparse, json, re, sys, urllib.request
from pathlib import Path

PREFER = ["qwen3.5:9b", "qwen3-coder:latest", "llama3.2:3b"]


def installed():
    with urllib.request.urlopen("http://127.0.0.1:11434/api/tags", timeout=10) as r:
        return [m["name"] for m in json.load(r)["models"]]


def ask(model, prompt):
    body = json.dumps({"model": model, "prompt": prompt, "stream": False, "think": False,
                       "options": {"temperature": 0, "seed": 1863, "num_predict": 120}}).encode()
    req = urllib.request.Request("http://127.0.0.1:11434/api/generate", data=body,
                                 headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=300) as r:
        out = json.load(r)["response"]
    out = re.sub(r"<think>.*?</think>", "", out, flags=re.S).strip().strip('"').strip()
    return out.splitlines()[0].strip() if out else ""


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("production"); ap.add_argument("out")
    ap.add_argument("--model"); ap.add_argument("--runs", type=int, default=2)
    a = ap.parse_args()
    p = Path(a.production)
    world = json.loads((p / "world.json").read_text())
    lines = [json.loads(l) for l in (p / "tape" / "tape.jsonl").read_text().splitlines()]
    have = installed()
    model = a.model or next((m for m in PREFER if m in have), None)
    if not model:
        print("no preferred model installed; have:", have); return 2
    print("model:", model)
    with open(a.out, "w") as f:
        for l in lines:
            if l["kind"] != "npc":
                continue
            npc = world["npcs"][l["by"]]
            prompt = (f"You are {l['by'].replace('_', ' ')}, a character in a historical game. Your role: {npc['role']}\n"
                      f"You are a {npc['rung']}: you only answer, you never start anything new, and you never add facts.\n"
                      if npc["rung"] in ("fixture", "shopkeeper") else
                      f"You are {l['by']}, a character in a historical game. Your role: {npc['role']}\n"
                      f"You are a {npc['rung']}: you guide, and you never add facts.\n")
            prompt += ("Say the following line again in your own voice, in one or two short sentences. "
                       "Keep every fact in it. Add no names, numbers, places or times that it does not contain. "
                       "Reply with the line only.\n\nLine: " + l["text"])
            voices = [ask(model, prompt) for _ in range(max(1, a.runs))]
            rec = {"seq": l["seq"], "hash": l["hash"], "by": l["by"], "rung": npc["rung"], "model": model,
                   "source": l["text"], "voice": voices[0], "repeats_identical": len(set(voices)) == 1}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
            print(json.dumps(rec, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
