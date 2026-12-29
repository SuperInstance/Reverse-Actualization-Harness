"""Tests for the 0.1 tools. Standard library only: python3 -m unittest discover -s tests -v"""
import json, os, subprocess, sys, tempfile, textwrap, unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PY = sys.executable


def run(*args, cwd=None, env=None):
    e = dict(os.environ, PYTHONDONTWRITEBYTECODE="1", **(env or {}))
    return subprocess.run([PY, *map(str, args)], cwd=cwd or ROOT, capture_output=True, text=True, env=e)


def packet(root: Path, name: str, failing: bool):
    p = root / name
    (p / "tests").mkdir(parents=True)
    (p / "README.md").write_text(textwrap.dedent("""\
        # packet

        ## Claim table

        | Claim | Backed by | Class |
        |-------|-----------|-------|
        | Adds two numbers | `test_add.py` | implemented and tested |
        | Divides | `test_div.py` | implemented and tested |
        | Works on the real device | the device | not claimed yet |

        ## Run
        """))
    (p / "tests" / "test_add.py").write_text("def test_add():\n    assert 1 + 1 == 2\n")
    (p / "tests" / "test_div.py").write_text(f"def test_div():\n    assert {'1 / 1 == 2' if failing else '2 / 1 == 2'}\n")
    return p


class Ledger(unittest.TestCase):
    def test_states_come_from_runs(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            packet(d / "src", "pkt", failing=True)
            r = run("-m", "harness.ledger", d / "src", "--out-dir", d / "out", "--run")
            self.assertEqual(r.returncode, 0, r.stdout + r.stderr)
            led = json.loads((d / "out" / "ledger.json").read_text())
            states = {row["claim"]: row["state"] for row in led["rows"]}
            self.assertEqual(states["Adds two numbers"], "simulated")
            self.assertEqual(states["Divides"], "drawn")  # README says tested; the run says no
            self.assertEqual(states["Works on the real device"], "drawn")
            gaps = (d / "out" / "GAPS.md").read_text()
            self.assertIn("Divides (README says tested; no passing run here)", gaps)
            self.assertIn("Works on the real device", gaps)

    def test_without_run_nothing_is_raised(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            packet(d / "src", "pkt", failing=False)
            run("-m", "harness.ledger", d / "src", "--out-dir", d / "out")
            led = json.loads((d / "out" / "ledger.json").read_text())
            self.assertEqual(led["counts"]["simulated"], 0)
            r = run("-m", "harness.check_ledger", d / "out" / "ledger.json", cwd=d / "out",
                    env={"PYTHONPATH": str(ROOT)})
            self.assertNotEqual(r.returncode, 0)

    def test_a_broken_lock_runs_nothing(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            p = packet(d / "src", "pkt", failing=False)
            (p / "ACCEPTANCE.sha256").write_text("0" * 64 + "  tests/test_add.py\n")
            r = run("-m", "harness.ledger", d / "src", "--out-dir", d / "out", "--run")
            self.assertEqual(r.returncode, 1)
            led = json.loads((d / "out" / "ledger.json").read_text())
            self.assertEqual(led["counts"]["simulated"], 0)
            self.assertTrue(led["locks_failed"])


def tape(path: Path, n: int, step_ns=1_000_000_000, start=10**12, zone=lambda i: {"degC": 40.0, "status": "ok"}):
    rows = [{"header": 1, "kind": "thermal", "zones": [{"id": "z0", "name": "cpu"}]}]
    for i in range(1, n + 1):
        m = start + (i - 1) * step_ns
        rows.append({"seq": i, "mono_ns": m, "real_ns": m + 5, "zones": {"z0": zone(i)}})
    path.write_text("\n".join(json.dumps(r) for r in rows) + "\n")


def witness(path: Path, n: int, every_s=2, start=10**12):
    rows = [{"header": 1, "kind": "witness", "every_s": every_s}]
    for i in range(1, n + 1):
        m = start + (i - 1) * every_s * 1_000_000_000
        rows.append({"beat": i, "mono_ns": m, "real_ns": m + 5})
    path.write_text("\n".join(json.dumps(r) for r in rows) + "\n")


class Join(unittest.TestCase):
    def join(self, d, *extra):
        return run("-m", "harness.join", d / "t.jsonl", d / "w.jsonl", "--out-dir", d, "--same-host", *extra)

    def test_finds_the_planted_tail(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d); tape(d / "t.jsonl", 60); witness(d / "w.jsonl", 46)  # tape 59 s, witness 90 s
            r = self.join(d, "--planted-tail", "31")
            self.assertEqual(r.returncode, 0, r.stdout)
            res = json.loads((d / "join.json").read_text())
            self.assertAlmostEqual(res["tail_missing_s"], 31.0, delta=0.01)
            self.assertTrue(any(g.startswith("tail:") for g in res["gaps"]))

    def test_misses_a_wrong_tail(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d); tape(d / "t.jsonl", 60); witness(d / "w.jsonl", 46)
            self.assertEqual(self.join(d, "--planted-tail", "5").returncode, 1)

    def test_nan_written_as_a_reading_fails(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            tape(d / "t.jsonl", 10, zone=lambda i: {"degC": float("nan"), "status": "ok"} if i == 4 else {"degC": 40.0, "status": "ok"})
            witness(d / "w.jsonl", 5)
            self.assertEqual(self.join(d).returncode, 1)

    def test_could_not_read_needs_null_and_a_reason(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            tape(d / "t.jsonl", 10, zone=lambda i: {"degC": None, "status": "could_not_read", "reason": "EIO"})
            witness(d / "w.jsonl", 5)
            self.assertEqual(self.join(d).returncode, 0)
            tape(d / "t.jsonl", 10, zone=lambda i: {"degC": 0, "status": "could_not_read"})
            self.assertEqual(self.join(d).returncode, 1)

    def test_a_hole_in_seq_fails(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d); tape(d / "t.jsonl", 10); witness(d / "w.jsonl", 5)
            lines = (d / "t.jsonl").read_text().splitlines()
            (d / "t.jsonl").write_text("\n".join(lines[:4] + lines[5:]) + "\n")
            self.assertEqual(self.join(d).returncode, 1)


class RecorderOnRealFiles(unittest.TestCase):
    def test_unreadable_and_nan_zones_are_marked_not_zeroed(self):
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            for i, (name, temp) in enumerate([("cpu", "45500"), ("gpu", "nan"), ("soc", None)]):
                z = d / "fs" / f"thermal_zone{i}"; z.mkdir(parents=True)
                (z / "type").write_text(name + "\n")
                if temp is not None:
                    (z / "temp").write_text(temp + "\n")
            r = run("-m", "harness.record", "--out", d / "t.jsonl", "--seconds", "2.5", "--hz", "2", "--sysfs", d / "fs")
            self.assertEqual(r.returncode, 0, r.stderr)
            rows = [json.loads(l) for l in (d / "t.jsonl").read_text().splitlines()[1:]]
            self.assertGreaterEqual(len(rows), 4)
            z = rows[0]["zones"]
            self.assertEqual(z["thermal_zone0"], {"degC": 45.5, "status": "ok"})
            for k in ("thermal_zone1", "thermal_zone2"):
                self.assertIsNone(z[k]["degC"]); self.assertEqual(z[k]["status"], "could_not_read")


class Status(unittest.TestCase):
    def test_readme_matches_its_ledgers(self):
        ledgers = sorted(str(p.relative_to(ROOT)) for p in (ROOT / "ledger").glob("*/ledger.json"))
        r = run("-m", "harness.status", "README.md", *ledgers, "--check")
        self.assertEqual(r.returncode, 0, r.stdout)


class SameLoop(unittest.TestCase):
    def test_check_refuses_a_changed_hash(self):
        exp = ROOT / "skins" / "gettysburg" / "expected-cloud-2026-12-29.json"
        with tempfile.TemporaryDirectory() as d:
            d = Path(d)
            r = run(ROOT / "skins/gettysburg/same_loop.py", "check", exp, exp)
            self.assertEqual(r.returncode, 0, r.stdout)
            doc = json.loads(exp.read_text())
            k = sorted(doc["logs"]["full@144"]["hashes"], key=int)[100]
            doc["logs"]["full@144"]["hashes"][k] = "0" * 64
            (d / "bad.json").write_text(json.dumps(doc))
            self.assertEqual(run(ROOT / "skins/gettysburg/same_loop.py", "check", exp, d / "bad.json").returncode, 1)


if __name__ == "__main__":
    unittest.main()


class ProductionBase(unittest.TestCase):
    def setUp(self):
        sys.path.insert(0, str(ROOT))
        from harness import production as P
        self.P = P
        self.world = {
            "rooms": {"a/hall": {"name": "Hall", "source": "Sim", "exits": {"east": "a/shop"},
                                 "equipment": {"board": {"source": "Sim", "manual": "Read it."}}},
                      "a/shop": {"name": "Shop", "source": "Real", "exits": {"west": "a/hall"}, "equipment": {}},
                      "dir": {"name": "Director", "source": "Sim", "exits": {}, "equipment": {}}},
            "npcs": {"keeper": {"room": "a/shop", "rung": "shopkeeper", "role": "sells", "may": ["answer"], "clients": ["ann"]},
                     "bell": {"room": "a/hall", "rung": "fixture", "role": "rings", "may": ["ring"]},
                     "watch": {"room": "a/hall", "rung": "guard", "role": "keeps the hall", "may": ["chat"]},
                     "boss": {"room": "a/hall", "rung": "officer", "role": "decides", "may": ["order"]},
                     "tutor": {"room": "a/hall", "rung": "tutor", "role": "guides", "may": ["guide"]}},
            "seats": {"ann": {"room": "a/hall", "held_by": "person"}},
        }

    def tape(self):
        t = self.P.Tape("t")
        t.say("dir", "open", channel="director", text="go")
        t.say("a/hall", "note", equipment="board", text="the board says hello")
        t.say("a/hall", "note", visibility="seat:bob", text="a whisper for bob")
        t.say("a/shop", "note", text="said in the shop")
        t.say("a/hall", "note", visibility="seat:ann", text="a whisper for ann")
        t.say("a/hall", "view", channel="director", **self.P.view_fields(self.world, t.lines, "ann"))
        return t



class Production(ProductionBase):
    def test_a_good_tape_passes_and_views_hold_only_what_the_seat_may_see(self):
        t = self.tape()
        self.assertEqual(self.P.verify(self.world, t.lines, "t"), [])
        self.assertEqual(t.lines[-1]["shown"], [2, 5])

    def test_tampering_is_refused_by_name(self):
        t = self.tape()
        t.lines[1]["text"] = "the board says goodbye"
        self.assertTrue(any("RECEIPT_HASH_MISMATCH" in f for f in self.P.verify(self.world, t.lines, "t")))

    def test_a_view_that_leaks_a_whisper_breaks_w1(self):
        t = self.P.Tape("t")
        t.say("a/hall", "note", visibility="seat:bob", text="for bob")
        t.say("a/hall", "view", channel="director", seat="ann", seat_room="a/hall", shown=[1])
        self.assertTrue(any(f.startswith("W1") for f in self.P.verify(self.world, t.lines, "t")))

    def test_a_view_that_hides_what_the_seat_may_see_breaks_w1(self):
        t = self.P.Tape("t")
        t.say("a/hall", "note", text="public")
        t.say("a/hall", "view", channel="director", seat="ann", seat_room="a/hall", shown=[])
        self.assertTrue(any("leaves out" in f for f in self.P.verify(self.world, t.lines, "t")))

    def test_talk_stays_in_its_room_and_beside_its_equipment(self):
        t = self.tape()
        self.assertEqual([l["seq"] for l in self.P.room_log(t.lines, "a/shop")], [4])
        self.assertEqual([l["seq"] for l in self.P.room_log(t.lines, "a/hall", "board")], [2])
        t2 = self.P.Tape("t")
        t2.say("a/shop", "note", equipment="board", text="the board is not in the shop")
        self.assertTrue(any(f.startswith("ROOM") for f in self.P.verify(self.world, t2.lines, "t")))

    def test_unlabelled_parts_are_refused(self):
        w = json.loads(json.dumps(self.world))
        del w["rooms"]["a/shop"]["source"]
        w["npcs"]["keeper"]["rung"] = "wizard"
        w["rooms"]["a/hall"]["equipment"]["board"]["manual"] = ""
        faults = self.P.check_world(w)
        self.assertEqual(len([f for f in faults if f.startswith("LABEL")]), 3)


class Memory(ProductionBase):
    def test_a_seat_carries_what_it_saw_into_the_next_room(self):
        P, t = self.P, self.P.Tape("t")
        t.say("a/hall", "note", text="heard in the hall")
        t.say("a/hall", "view", channel="director", **P.view_fields(self.world, t.lines, "ann"))
        t.say("a/shop", "enter", seat="ann", text="ann walks into the shop")
        t.say("a/hall", "note", text="said in the hall after she left")
        t.say("a/shop", "view", channel="director", **P.view_fields(self.world, t.lines, "ann"))
        self.assertEqual(P.verify(self.world, t.lines, "t"), [])
        self.assertEqual(t.lines[-1]["shown"], [3])
        self.assertEqual(t.lines[-1]["carried"], [1])  # not line 4: she had left

    def test_carrying_what_it_never_saw_is_refused(self):
        P, t = self.P, self.P.Tape("t")
        t.say("a/shop", "note", text="said in the shop")
        t.say("a/hall", "view", channel="director", seat="ann", seat_room="a/hall", shown=[], carried=[1])
        self.assertTrue(any(f.startswith("MEMORY") or f.startswith("W1") for f in P.verify(self.world, t.lines, "t")))

    def test_a_view_in_the_wrong_room_is_refused(self):
        P, t = self.P, self.P.Tape("t")
        t.say("a/shop", "view", channel="director", seat="ann", seat_room="a/shop", shown=[], carried=[])
        self.assertTrue(any("tape has it in a/hall" in f for f in P.verify(self.world, t.lines, "t")))


class Carried(ProductionBase):
    def test_a_carried_place_goes_with_the_seat(self):
        P = self.P
        w = json.loads(json.dumps(self.world))
        w["rooms"]["ann/notebook"] = {"name": "Ann's notebook", "source": "Sim", "carried_by": "ann", "exits": {},
                                      "equipment": {}, "manual": "What Ann writes down."}
        t = P.Tape("t")
        t.say("ann/notebook", "note", visibility="seat:ann", text="bread is dear")
        t.say("a/shop", "enter", seat="ann", text="ann walks into the shop")
        t.say("a/shop", "view", channel="director", **P.view_fields(w, t.lines, "ann"))
        self.assertEqual(P.verify(w, t.lines, "t"), [])
        self.assertEqual(t.lines[-1]["shown"], [1, 2])
        from harness.tutor import stops
        self.assertEqual([x["address"] for x in stops(w, t.lines, "a/shop", "ann")["stops"]][:2], ["a/shop", "ann/notebook"])

    def test_a_place_carried_by_nobody_is_refused(self):
        w = json.loads(json.dumps(self.world))
        w["rooms"]["x/bag"] = {"name": "A bag", "source": "Sim", "carried_by": "ghost", "exits": {}, "equipment": {}}
        self.assertTrue(any("not a seat" in f for f in self.P.check_world(w)))


class Rungs(ProductionBase):
    def faults(self, *says):
        t = self.P.Tape("t")
        for room, kind, kw in says:
            t.say(room, kind, **kw)
        return self.P.verify(self.world, t.lines, "t")

    def test_a_shopkeeper_answers_its_clients_in_its_room(self):
        self.assertEqual(self.faults(("a/shop", "note", {"by": "ann", "text": "one loaf"}),
                                     ("a/shop", "npc", {"by": "keeper", "act": "answer", "answers": 1, "text": "here"})), [])

    def test_a_shopkeeper_may_not_start(self):
        f = self.faults(("a/shop", "npc", {"by": "keeper", "act": "answer", "text": "buy bread"}))
        self.assertTrue(any("may not start" in x for x in f))

    def test_a_shopkeeper_ignores_strangers(self):
        f = self.faults(("a/shop", "note", {"by": "bob", "text": "hey"}),
                        ("a/shop", "npc", {"by": "keeper", "act": "answer", "answers": 1, "text": "yes?"}))
        self.assertTrue(any("not addressed" in x for x in f))

    def test_a_fixture_speaks_only_when_used(self):
        ok = self.faults(("a/hall", "note", {"by": "ann", "to": "bell", "text": "ring it"}),
                         ("a/hall", "npc", {"by": "bell", "act": "ring", "answers": 1, "text": "ding"}))
        self.assertEqual(ok, [])
        f = self.faults(("a/hall", "note", {"by": "ann", "text": "nice bell"}),
                        ("a/hall", "npc", {"by": "bell", "act": "ring", "answers": 1, "text": "ding"}))
        self.assertTrue(any("not addressed" in x for x in f))

    def test_a_guard_may_start_but_only_in_its_room(self):
        self.assertEqual(self.faults(("a/hall", "npc", {"by": "watch", "act": "chat", "text": "quiet night"})), [])
        f = self.faults(("a/shop", "npc", {"by": "watch", "act": "chat", "text": "quiet night"}))
        self.assertTrue(any("outside its room" in x for x in f))

    def test_a_tutor_walks_anywhere(self):
        self.assertEqual(self.faults(("a/shop", "npc", {"by": "tutor", "act": "guide", "text": "this is the shop"})), [])

    def test_no_npc_is_an_officer_yet_and_acts_must_be_listed(self):
        f = self.faults(("a/hall", "npc", {"by": "boss", "act": "order", "text": "march"}),
                        ("a/hall", "npc", {"by": "watch", "act": "arrest", "text": "halt"}))
        self.assertTrue(any("officer rung" in x for x in f))
        self.assertTrue(any("may not 'arrest'" in x for x in f))


@unittest.skipUnless(os.environ.get("GETTYSBURG_STAGE5"), "set GETTYSBURG_STAGE5 to the stage 5 packet to run")
class SceneI1(unittest.TestCase):
    def test_the_committed_production_verifies(self):
        r = run(ROOT / "skins/gettysburg/scene_i1.py", "verify", os.environ["GETTYSBURG_STAGE5"],
                ROOT / "skins/gettysburg/productions/2026-12-29-scene-i1")
        self.assertEqual(r.returncode, 0, r.stdout + r.stderr)


class Escalation(ProductionBase):
    """Note 038: any NPC may hand a question up the ladder, in its room, to a higher rung or a seat."""

    faults = Rungs.faults

    def ask(self, up="watch", q_to="bell"):
        return [("a/hall", "note", {"by": "ann", "to": q_to, "text": "is the door locked?"}),
                ("a/hall", "npc", {"by": "bell", "act": "escalate", "answers": 1, "to": up, "text": "not mine to say"})]

    def test_a_fixture_hands_up_to_a_higher_rung_or_a_seat(self):
        self.assertEqual(self.faults(*self.ask("watch")), [])
        self.assertEqual(self.faults(*self.ask("ann")), [])

    def test_escalating_sideways_or_down_is_refused(self):
        self.world["npcs"]["bell2"] = {"room": "a/hall", "rung": "fixture", "role": "rings", "may": ["ring"]}
        f = self.faults(*self.ask("bell2"))
        self.assertTrue(any("not higher" in x for x in f))

    def test_an_escalation_names_the_question_in_its_room(self):
        f = self.faults(("a/hall", "npc", {"by": "watch", "act": "escalate", "to": "ann", "text": "help"}))
        self.assertTrue(any("without naming" in x for x in f))
        f = self.faults(("a/shop", "note", {"by": "ann", "text": "price?"}),
                        ("a/hall", "npc", {"by": "watch", "act": "escalate", "answers": 1, "to": "ann", "text": "?"}))
        self.assertTrue(any("another room" in x for x in f))

    def distill(self, answers):
        from harness import distill
        t = self.P.Tape("t")
        for a in answers:
            q = t.say("a/hall", "note", by="ann", to="bell", text="Is the door locked?")
            e = t.say("a/hall", "npc", by="bell", act="escalate", answers=q["seq"], to="watch", text="not mine")
            if a is not None:
                t.say("a/hall", "npc", by="watch", act="chat", answers=e["seq"], text=a)
        self.assertEqual(self.P.verify(self.world, t.lines, "t"), [])
        return distill.candidates(self.world, t.lines, min_count=3)["rows"]

    def test_the_same_answer_three_times_is_a_candidate_labelled_by_its_room(self):
        rows = self.distill(["yes, since dusk"] * 3)
        self.assertEqual([(r["verdict"], r["times"], r["provenance"]) for r in rows], [("candidate", 3, "SIMULATED")])

    def test_different_answers_or_an_open_one_keep_it_escalating(self):
        self.assertEqual(self.distill(["yes", "no", "yes"])[0]["verdict"], "keep")
        self.assertEqual(self.distill(["yes", "yes", None])[0]["verdict"], "keep")
        self.assertEqual(self.distill(["yes", "yes"])[0]["verdict"], "keep")


class Tutor(ProductionBase):
    def test_the_walk_covers_every_reachable_room_and_keeps_whispers_to_their_seat(self):
        from harness.tutor import walk
        t = self.tape()
        text = walk(self.world, t.lines, "a/hall", "ann")
        self.assertIn("Address `a/hall`", text)
        self.assertIn("Address `a/shop`", text)
        self.assertNotIn("Address `dir`", text)  # not reachable by an exit
        self.assertIn("beside board", text)
        self.assertIn("the board says hello", text)
        self.assertIn("a whisper for ann", text)
        self.assertNotIn("a whisper for bob", text)
        self.assertIn("keeper**, a shopkeeper", text)
        self.assertEqual(text, walk(self.world, t.lines, "a/hall", "ann"))
        from harness.tutor import stops
        data = stops(self.world, t.lines, "a/hall", "ann")
        self.assertEqual([s["address"] for s in data["stops"]], ["a/hall", "a/shop"])
        talk = [x["text"] for s in data["stops"] for x in s["talk"]]
        self.assertIn("a whisper for ann", talk)
        self.assertNotIn("a whisper for bob", talk)


class Gateway(unittest.TestCase):
    def setUp(self):
        sys.path.insert(0, str(ROOT))
        from harness import gateway as G
        self.G = G
        self.n = 0

        def stub(body: bytes) -> bytes:  # a provider that answers by number, and repeats nothing it was not shown
            self.n += 1
            return json.dumps({"choices": [{"message": {"content": f"Reply {self.n}, sir."}}]}).encode()
        self.stub = stub

    def test_a_demo_through_the_gateway_checks_clean(self):
        with tempfile.TemporaryDirectory() as d:
            g = self.G.demo(Path(d), None, "stub-model", None, send=self.stub)
            world, name, lines = self.G.load(Path(d))
            self.assertEqual(self.G.check(world, lines, name), [])
            calls = [l for l in lines if l["kind"] == "call"]
            self.assertEqual(len(calls), 4)
            b_requests = [l["request"] for l in calls if l["by"] == "B"]
            self.assertTrue(all("The ford at the mill" not in r for r in b_requests))
            a_requests = [l["request"] for l in calls if l["by"] == "A"]
            self.assertIn("The ford at the mill is unguarded.", a_requests[0])
            self.assertNotIn("Authorization", (Path(d) / "tape" / "tape.jsonl").read_text())

    def test_a_request_not_built_from_its_view_is_refused_and_a_leaked_whisper_is_named(self):
        with tempfile.TemporaryDirectory() as d:
            self.G.demo(Path(d), None, "stub-model", None, send=self.stub)
            world, name, lines = self.G.load(Path(d))
            c = next(l for l in lines if l["kind"] == "call" and l["by"] == "B")
            body = json.loads(c["request"])
            body["messages"][1]["content"] = "The ford at the mill is unguarded.\n" + body["messages"][1]["content"]
            c["request"] = json.dumps(body, sort_keys=True, ensure_ascii=False)
            faults = self.G.check(world, lines, name)
            self.assertTrue(any("RECEIPT_HASH_MISMATCH" in f for f in faults))
            self.assertTrue(any(f.startswith("WIRE") and "not built from exactly" in f for f in faults))
            self.assertTrue(any(f.startswith("W1") and "went over the wire to B" in f for f in faults))

    def test_a_whisper_said_aloud_is_not_a_leak(self):
        def loud(body: bytes) -> bytes:
            return json.dumps({"choices": [{"message": {"content": "The ford at the mill is unguarded."}}]}).encode()
        with tempfile.TemporaryDirectory() as d:
            self.G.demo(Path(d), None, "stub-model", None, send=loud, scenes=1)
            world, name, lines = self.G.load(Path(d))
            self.assertEqual(self.G.check(world, lines, name), [])

    def test_an_unreadable_answer_is_marked_not_guessed(self):
        with tempfile.TemporaryDirectory() as d:
            self.G.demo(Path(d), None, "stub-model", None, send=lambda b: b"<html>502</html>", scenes=1)
            world, name, lines = self.G.load(Path(d))
            calls = [l for l in lines if l["kind"] == "call"]
            self.assertTrue(all(l["text"] is None and l["status"] == "could_not_read" for l in calls))
            self.assertEqual(self.G.check(world, lines, name), [])
