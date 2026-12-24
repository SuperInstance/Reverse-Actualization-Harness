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
| --- | --- | --- |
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

## Current Status

This repository is in **Stage 0 (Foundation)**. The philosophy and pipeline boundaries are being formalized before locking in implementation primitives.

---

## License

MIT — Built by [SuperInstance](https://github.com/SuperInstance).
