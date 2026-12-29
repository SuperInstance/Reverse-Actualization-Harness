
# Reverse Actualization Harness

> **Simulate the app well enough and you'll stop calling it a simulation.**

Most engineering fails at the seams because we build **bottom-up**: we spec tolerances before we feel the affordance, pick chips before we know the loop, and write firmware before the system proves it deserves to exist.

The **Reverse Actualization Harness** flips the direction of causality. You start at the highest level of abstraction—the **experience, the intent, the picture**—and progressively bind it to physical reality. Detail is never added speculatively; it is pulled into existence **only when a boundary demands it**.

Real specs, part numbers, wiring diagrams, firmware code, and assembly steps are not the starting point. They are **rendered artifacts of the last mile**.

---

## Who This Is For

This is not a boilerplate framework for people who enjoy configuring build pipelines. It is a harness for **systems thinkers, shipwrights, edge builders, and spatial engineers**—people who recognize that software, mechanics, and human intuition are the same problem viewed at different resolutions.

If you believe that:
* **Code is cheap; physical commitment is expensive.**
* **A simulation with real constraints *is* the product**, just waiting for its physical I/O to be plugged in.
* **The best interface is discovered by living in it**, not by reading a requirements doc.

...you are in the right place.

---

## The Actualization Gradient

Traditional stacks throw away the prototype when it's time to build the "real thing." This harness treats every stage as a **progressive concretization** of the same underlying topology. Nothing is discarded; ambiguity is simply replaced by constraint.


```

[ 1. Picture ]  →  [ 2. Movie ]  →  [ 3. Bound Game ]  →  [ 4. Edge Interface ]  →  [ 5. Last Mile ]
Static intent      Temporal flow    Real-world data       Hardware I/O loop       Rendered reality

```

| Stage | What It Is | What Gets Locked In |
| :--- | :--- | :--- |
| **1. Picture** | A visual concept, sketch, or spatial layout. | Form, proportion, mental model. |
| **2. Movie** | Motion, state transitions, and timing. | Feel, sequence, interaction rhythm. |
| **3. Bound Game** | An interactive loop snapped to real sensor feeds, physics, and latency. | Edge cases, tolerances, failure modes. |
| **4. Edge Interface** | The exact same control surface driving live actuators and reading physical buses. | Real-time constraints, deterministic fallbacks. |
| **5. Last Mile** | The harness emits what is physically required to reproduce it. | Part #s, BOM, wiring diagrams, firmware, assembly steps. |

---

## Core Axioms

1. **Imagine-First, Lazy Detailing**  
   Do not resolve a sub-millimeter tolerance or pick a voltage regulator until the simulation hits a boundary where that detail actually changes the outcome.
2. **Continuous Identity**  
   The control loop you test in the game should be the exact same control loop that runs on the edge. When the simulation is faithful enough, swapping a mock sensor for a real bus shouldn't require a rewrite.
3. **Physics as the Ultimate Linter**  
   Software lets you pretend latency, noise, and mechanical backlash don't exist. Binding the simulation to real-world data early lets reality reject bad designs before you cut metal or order boards.
4. **Build Artifacts Are Compiled Output**  
   Wiring harnesses, firmware flashes, bill of materials, and step-by-step assembly guides shouldn't drift out of sync with the system—they are rendered at the end from the validated state.

---

## The Closed Loop: Field Data → Next-Gen Simulation

The Actualization Gradient doesn't stop once hardware hits the real world. Because the edge system and the simulator share the same continuous identity, **deployment becomes data collection for the next version of the simulator.**

Every sensor reading, camera frame, actuator command, and human override is recorded **time-synced** to the exact same schema the simulator uses. When a system runs in the field—whether it's a vessel, a robot, or an industrial controller—reality starts writing the test suite for Version 2:

1. **Replay & Study:** Pull real-world edge events straight back into the simulator. Compare what the model *intended* to do against what the physics actually allowed—and specifically study the moments where a human had to intervene.
2. **Sharpen the Physics Engine:** Use the gap between simulated predictions and recorded reality to tighten the simulator itself. Over time, your synthetic environment stops being an approximation and starts behaving like your actual hardware in actual conditions.
3. **Train & Evolve in Downtime:** When the hardware is idle (on anchor, parked in a bay, off-shift) with power and connectivity, the onboard compute can run the upgraded simulator—replaying tough conditions, synthesizing edge cases, and training better ML policies directly on the edge hardware that will run them.
4. **Design V2 Without Starting Over:** Because the field data lives inside the same simulation, you can swap mechanical tolerances, sensor placements, or actuator specs *in the harness* and replay the hardest real-world days against the new design before cutting metal.

### Example: Marine Autopilot in the Real World
Consider an autopilot built to hold a straighter course with less effort across wider variations of seas and wind:
* **At sea:** Compasses, tilt detectors, cameras, GPS, rudder commands, and *every moment a human takes the wheel* are logged time-synced.
* **On anchor:** With shore power or generator and Starlink available, the boat's own edge hardware replays those rough-weather crossings, updates the vessel physics model, and trains the autopilot policy against synthesized variations of the exact seas it actually struggled in.
* **Next trip out:** The autopilot drives better with fewer corrections, less hydraulic wear, and a wider operating envelope—and if a hardware sensor or linkage proves weak in the logs, V2 of the hardware is designed and validated against those exact recorded conditions first.

This same flywheel applies to any industrial system where downtime, power, and real-world physics meet.

---

## Current Status

The backend is an operational fiction, not an engine with plugs ([note 035](notes/035-the-engine-is-an-operational-fiction.md)). Release 0.1 is being earned: see [ROADMAP.md](ROADMAP.md) for what each version must show in real use before it moves. The table below is written from the ledgers, not by hand.

<!-- status:begin -->

*Generated by `python3 -m harness.status` from the ledgers listed below. Do not edit by hand.*

| Ledger | Machine | Claims | Drawn | Simulated | Shadowed | Real |
|---|---|---:|---:|---:|---:|---:|
| `ledger/2026-12-29-cloud/ledger.json` | x86_64 Python 3.13.18, 2026-12-29 | 32 | 6 | 26 | 0 | 0 |

A claim is **simulated** only if its named tests passed in a run on that machine; **drawn** means described with no passing run behind it.
Nothing here is **shadowed** or **real** yet: no part has run beside, or as, the real thing.

Still drawn:

- delta-1-6: The GDScript port matches
- delta-1-6: Anything about the real ground, the real vantages, the renderer or the frame rate
- delta-7-10: The tightened prompt, the acknowledgement, hidden presets, the card in the visit
- delta-7-10: Any D5 or D4 verdict
- stage5-14-16: The same on the Godot build
- stage5-14-16: Any real anchor or ordering

<!-- status:end -->

## Tools (0.1)

Standard library Python. `python3 -m unittest discover -s tests -v` runs their tests (the ledger's `--run` also needs pytest).

| Tool | What it does |
|---|---|
| `python3 -m harness.ledger <root> --out-dir DIR --run` | Gives every claim in a packet's claim table a state that only a run can raise, and derives the gap list from the same rows |
| `python3 -m harness.status README.md ledger/*/ledger.json` | Writes the status block above from the ledgers |
| `python3 -m harness.record`, `harness.witness`, `harness.join` | A sensor tape with both clocks and "could not read" in place of numbers, a separate witness, and a join that finds what the tape missed |
| `skins/gettysburg/same_loop.py` | The same loop on two machines, checkpoint for checkpoint |
| `voices/voice.py`, `voices/voice_check.py` | A local model's voice for NPC lines, kept beside the tape with each line's hash, and a check that it adds no names or numbers |
| `python3 -m harness.gateway demo\|check\|recall` | The gateway recorder: holds the key, builds each seat's prompt from its view, writes the bytes that crossed the wire, and checks W1 on them |
| `skins/gettysburg/session/session.py tape\|verify` | A played web session on a production tape, replayed state for state |
| `skins/gettysburg/scene_i1.py build\|verify` | Scene I.1 as a production: rooms, equipment with manuals, NPCs on the ladder, and a hash-chained tape whose views keep talk in its room |
| `python3 -m harness.tutor <production> --seat S [--json]` | The tutor's walk, as text or as data for a UI: every room a seat can reach, its equipment and manuals, its NPCs and their rung, and the talk kept there that the seat may see |
| `python3 -m harness.distill <production> [--min N] [--json]` | Every question an NPC handed up the ladder, who answered and how; the ones answered the same way every time are candidates for the lower rung's script, labelled by their room's source (note 038) |

---

## License

[MIT](LICENSE) — Built by [SuperInstance](https://github.com/SuperInstance).

```
