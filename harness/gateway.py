"""The gateway recorder the stage's referee asked for (0.2).

The referee found the stage's tape was testimony: a caller handed the tool a
prompt and a response, and nothing showed that was what crossed the wire, or
that a seat was shown only what it may see (W1). The fix it named: a gateway
that holds the keys, sits between the seats and the providers, assembles each
seat's context itself and writes the tape itself, hash-chained.

So a seat never sends a prompt. It asks the gateway to call its model; the
gateway builds the prompt from the cast sheet and the tape lines the seat may
see (harness.production.sees, so W1 holds by construction), sends those exact
bytes to an OpenAI-compatible endpoint (a hosted provider, or Ollama's /v1 on
the Thor), and writes on the tape the view it used, the request body it sent and
the response body it got, byte for byte, with their sha256. The key is read from
the environment and never written anywhere.

  python3 -m harness.gateway demo   --upstream URL --model M --out DIR [--key-env NAME]
  python3 -m harness.gateway check  DIR
  python3 -m harness.gateway recall DIR --upstream URL [--times 10] [--key-env NAME]

demo plays a small production (two seats, a whisper to one of them each scene)
through the gateway. check verifies the tape (chain, rooms, W1 on every view,
each request built from exactly its view, no out-of-scope whisper text in any
request, each body's hash) and exits 1 on any fault. recall re-sends one
recorded request, byte for byte, N times and counts distinct answers: more than
one means a branch re-asks a model and is a new sample, not a replay.
"""
from __future__ import annotations

import argparse, hashlib, json, os, sys, urllib.request
from pathlib import Path

from .production import Tape, sees, verify, view_fields


def sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def render(world: dict, lines: list, seat: str, shown: list) -> list:
    """The messages a seat is sent: its cast sheet, then the lines it may see."""
    by = {l["seq"]: l for l in lines}
    sheet = world["seats"][seat].get("sheet", f"You are {seat}.")
    convo = "\n".join(f"[{by[s]['room']}] {by[s].get('by', '?')}: {by[s].get('text', '')}" for s in shown
                      if by[s].get("text"))
    return [{"role": "system", "content": sheet},
            {"role": "user", "content": (convo or "(nothing has been said where you are)") +
             "\n\nSay your next line, in character, in one or two sentences."}]


class Gateway:
    def __init__(self, world: dict, name: str, upstream: str | None = None, key: str | None = None,
                 send=None):
        self.world, self.tape = world, Tape(name)
        self.upstream, self._key = upstream, key
        self._send = send or self._http

    def _http(self, body: bytes) -> bytes:
        req = urllib.request.Request(self.upstream.rstrip("/") + "/chat/completions", data=body,
                                     headers={"Content-Type": "application/json",
                                              **({"Authorization": f"Bearer {self._key}"} if self._key else {})})
        with urllib.request.urlopen(req, timeout=600) as r:
            return r.read()

    def say(self, seat: str, text: str, room: str | None = None, **kw):
        room = room or view_fields(self.world, self.tape.lines, seat)["seat_room"]
        return self.tape.say(room, "note", by=seat, text=text, **kw)

    def whisper(self, to: str, text: str, room: str):
        return self.tape.say(room, "note", by="director", visibility=f"seat:{to}", text=text)

    def enter(self, seat: str, room: str, text: str = ""):
        return self.tape.say(room, "enter", seat=seat, text=text or f"{seat} enters")

    def call(self, seat: str, model: str, params: dict | None = None):
        params = dict(params or {})
        vf = view_fields(self.world, self.tape.lines, seat)
        view = self.tape.say(vf["seat_room"], "view", channel="director", by="gateway", **vf)
        messages = render(self.world, self.tape.lines, seat, vf["shown"])
        body = json.dumps({"model": model, "messages": messages, **params}, sort_keys=True,
                          ensure_ascii=False).encode("utf-8")
        raw = self._send(body)
        try:
            text = json.loads(raw)["choices"][0]["message"]["content"].strip()
        except Exception as e:  # noqa: BLE001
            text = None
            err = f"{type(e).__name__}: {e}"[:200]
        line = {"by": seat, "model": model, "params": params, "view": view["seq"],
                "request": body.decode("utf-8"), "request_sha256": sha(body),
                "response": raw.decode("utf-8", "replace"), "response_sha256": sha(raw)}
        if text is None:
            line.update(text=None, status="could_not_read", reason=err)
        else:
            line.update(text=text)
        return self.tape.say(vf["seat_room"], "call", **line)


def check(world: dict, lines: list, name: str) -> list:
    faults = verify(world, lines, name)
    by = {l["seq"]: l for l in lines}
    for l in lines:
        if l.get("kind") != "call":
            continue
        i, seat = l["seq"], l["by"]
        body = l.get("request", "").encode("utf-8")
        if sha(body) != l.get("request_sha256"):
            faults.append(f"WIRE line {i}: the request on the tape is not the one hashed")
        if sha(l.get("response", "").encode("utf-8")) != l.get("response_sha256"):
            faults.append(f"WIRE line {i}: the response on the tape is not the one hashed")
        v = by.get(l.get("view"))
        if not v or v.get("kind") != "view" or v.get("seat") != seat:
            faults.append(f"WIRE line {i}: the call names no view of {seat}"); continue
        want = render(world, [x for x in lines if x["seq"] < v["seq"]], seat, v["shown"])
        try:
            sent = json.loads(body)["messages"]
        except Exception:  # noqa: BLE001
            sent = None
        if sent != want:
            faults.append(f"WIRE line {i}: the request was not built from exactly the view it names")
        said_to_it = " ".join(by[s].get("text") or "" for s in v.get("shown", []) if s in by)
        for x in lines:
            if x["seq"] >= i or x.get("kind") == "view":
                continue
            vis = x.get("visibility", "all")
            t = x.get("text")
            if vis.startswith("seat:") and vis != f"seat:{seat}" and t and t in l.get("request", "") \
                    and t not in said_to_it:
                # a whisper's words may reach a seat only if someone said them where it could hear
                faults.append(f"W1 line {i}: whisper line {x['seq']} for {vis[5:]} went over the wire to {seat}")
    return faults


DEMO_WORLD = {
    "production": "gateway-demo",
    "rooms": {"camp/tent": {"name": "A command tent", "source": "Sim", "exits": {}, "equipment": {}},
              "stage/director": {"name": "The director's room", "source": "Sim", "exits": {}, "equipment": {}}},
    "npcs": {},
    "seats": {"A": {"room": "camp/tent", "held_by": "model",
                    "sheet": "You are Colonel Ash, a cautious staff officer in 1863. Speak plainly."},
              "B": {"room": "camp/tent", "held_by": "model",
                    "sheet": "You are Major Birch, an impatient cavalry officer in 1863. Speak plainly."}},
}


def demo(out: Path, upstream: str, model: str, key: str | None, send=None, scenes: int = 2):
    g = Gateway(DEMO_WORLD, "gateway-demo", upstream, key, send=send)
    g.tape.say("stage/director", "open", channel="director", by="director", text="Two officers wait for news")
    secrets = ["The ford at the mill is unguarded.", "A courier saw dust on the Hanover road."]
    for k in range(scenes):
        g.whisper("A", secrets[k % len(secrets)], "camp/tent")
        g.say("B", "Any word from the pickets?", "camp/tent")
        g.call("A", model, {"temperature": 0, "seed": 1863, "max_tokens": 80})
        g.call("B", model, {"temperature": 0, "seed": 1863, "max_tokens": 80})
    write(out, g)
    return g


def write(out: Path, g: Gateway):
    (out / "tape").mkdir(parents=True, exist_ok=True)
    (out / "world.json").write_text(json.dumps(g.world, indent=1, sort_keys=True, ensure_ascii=False) + "\n")
    (out / "tape" / "tape.jsonl").write_text(g.tape.dumps())
    (out / "NAME").write_text(g.tape.name + "\n")


def load(out: Path):
    return (json.loads((out / "world.json").read_text()), (out / "NAME").read_text().strip(),
            [json.loads(l) for l in (out / "tape" / "tape.jsonl").read_text().splitlines()])


def main(argv=None):
    ap = argparse.ArgumentParser(prog="python3 -m harness.gateway")
    ap.add_argument("cmd", choices=["demo", "check", "recall"])
    ap.add_argument("out", nargs="?")
    ap.add_argument("--out", dest="out2")
    ap.add_argument("--upstream"); ap.add_argument("--model"); ap.add_argument("--key-env")
    ap.add_argument("--times", type=int, default=10)
    a = ap.parse_args(argv)
    out = Path(a.out or a.out2)
    key = os.environ.get(a.key_env) if a.key_env else None
    if a.cmd == "demo":
        g = demo(out, a.upstream, a.model, key)
        print(f"wrote {out}: {len(g.tape.lines)} lines, tip {g.tape.lines[-1]['hash'][:16]}")
        return 0
    world, name, lines = load(out)
    if a.cmd == "check":
        faults = check(world, lines, name)
        calls = [l for l in lines if l["kind"] == "call"]
        print(f"{len(lines)} lines, {len(calls)} calls through the gateway")
        print("\n".join(faults) or "GATEWAY CHECK PASS")
        return 1 if faults else 0
    calls = [l for l in lines if l["kind"] == "call"]
    if not calls:
        print("no call on the tape"); return 2
    c = calls[0]
    g = Gateway(world, name, a.upstream, key)
    answers = []
    for _ in range(a.times):
        raw = g._send(c["request"].encode("utf-8"))
        try:
            answers.append(json.loads(raw)["choices"][0]["message"]["content"].strip())
        except Exception:  # noqa: BLE001
            answers.append(None)
    distinct = len(set(answers))
    rec = {"line": c["seq"], "seat": c["by"], "times": a.times, "distinct": distinct,
           "same_as_tape": sum(1 for x in answers if x == c.get("text")), "answers": answers}
    (out / "recall.json").write_text(json.dumps(rec, indent=1, ensure_ascii=False) + "\n")
    print(f"re-sent line {c['seq']}'s request {a.times} times: {distinct} distinct answers, "
          f"{rec['same_as_tape']} the same as the tape")
    return 0


if __name__ == "__main__":
    sys.exit(main())
