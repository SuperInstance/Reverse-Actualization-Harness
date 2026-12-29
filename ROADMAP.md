# Roadmap to 1.0

*2026-12-29.* Each version moves only when something real has used it. The
"True in use" column is the gate; until it is true, the version stays where it
is, however much code exists. The state column follows note 007: **drawn**
means described and not yet shown by a run.

The idea in one line: **one engine whose inputs can be anything from a drawing
to a live wire, and whose every claim says how real it is.** Gettysburg is the
first skin, with every input simulated. Other skins (the Thor's room, the
stage's agent productions, one day a boat) swap the inputs, never the engine.

| Version | Earned by this real use | True in use before it moves | State |
|---|---|---|---|
| 0.1 Same loop, labelled | Gettysburg Scene I.1 (Lee at Cashtown) playable end to end in the web build, on the reference clock and script | A person plays it through once; the Thor runs the same loop hash for hash as the cloud; the claim ledger comes from runs on the Thor, not typed | drawn |
| 0.2 The honest tape | A played Gettysburg session recorded at the engine's seam, and one stage production captured at a gateway that holds the keys | Replay of a real session lands on identical checkpoints; the gateway diff shows the tape is what crossed the wire; a witness finds a planted clean stop | drawn |
| 0.3 A second skin, recorded | The Thor's room (an ESP32-S3 with csi-snap and deadband-link) replayed through the same engine from a recorded day | No engine file changes to add the skin; swapping one stand-in for a recording lists exactly which answers changed; two independent clocks joined with offset and drift stated | drawn |
| 0.4 Shadow | The room skin live on the Thor for a week, saying what it would do, wired to nothing | No missed deadlines; every disagreement with what a person did is explained or listed; every clean stop caught by the witness; "could not look" where a sensor failed, never a zero | drawn |
| 0.5 An agent in service | A fleet agent using it daily: judging Thor quest results with two verdicts and the gap list, and an agent player driving Gettysburg through the same command API a person uses | A month of judgements, and a fresh-eyes audit of a random sample finds no accepted result the record can't back | drawn |
| 0.6 The game earns a decision | One real setting chosen in simulation because the sim ranked the candidates the way reality later did | The ranking held on days the sim never saw; the winner's cost checked beside its place (010); a person named the objective (012); the sim was not told the answer | drawn |
| 0.7 Last mile, compiled | A build page emitted from validated state: assets from sourced records with receipts, and a skin's parts, wiring and firmware settings | Someone who wasn't involved rebuilds the room skin from the page alone | drawn |
| 0.8 Second implementation | The Rust crates and Python packages agree on locked vectors, and a newcomer builds a skin from the docs without the code (023) | Cross-language vectors identical; the newcomer's list of guesses is empty or fixed | drawn |
| 0.9 Field data writes the tests | One hard real day becomes a regression the next version must pass | The test came from a recording, not from someone's idea of a hard case, and the fix passes it on the Thor | drawn |
| 1.0 | Three skins (Gettysburg, the stage's productions, the room) on one engine version | No skin-specific code in the engine for four weeks; every claim in the README generated from the ledger; 0.1 to 0.9 still pass on a re-run | drawn |

## Out of 1.0

- **Moving anything physical.** Shadow only. A supervised trial with a hand on the disconnect comes after 1.0.
- **The marine autopilot itself.** It needs the boat. It is the first skin after 1.0, and note 003's plan stands for it.
- **Training policies on the edge during downtime.**
- **Free-form generated schematics and parts lists** (note 002's objection 4). The last mile uses a fixed part library and templates.
- **Forecast claims from game-night rehearsal, and credit or loan economics** for agents.
- **Sound, video and orders on a wire, and merges across many machines** beyond what deadband-sync already does (note 016's open gaps).

## The building blocks

The harness takes its record, clock, verdict and error types from the shared
core the Rust crates and Python packages are being built on, and adds two
things: the state of a claim, and the gap. Existing blocks it leans on:
`adoption-gate` and `decision-battery` (gates and judges), `constraint-governor`
(spend and refusal accounting), `deadband-sync` (a wire between two machines),
`e-process` and `seqe-guard` (did a change really help), `determinism-cert` (the
same bits on two machines), `device-fit-cert` (real at a size), `staleness-cone`
(a derived answer goes stale when its inputs change).

## 0.1 in progress

| Piece | Where | State |
|---|---|---|
| Claim ledger with derived gap list | `harness/ledger.py` | runs; first ledger in `ledger/2026-12-29-cloud/` |
| README status written from ledgers | `harness/status.py` | runs; held by a test |
| Same loop, cloud against the Thor | `skins/gettysburg/same_loop.py`; fleet quest 200 | cloud side done; Thor side queued |
| Ledger from runs on the Thor | fleet quest 210 | queued |
| Tape, witness and join on the Thor's own sensors | `harness/record.py`, `witness.py`, `join.py`; fleet quest 220 | tested on stand-in files; Thor run queued |
| Scene I.1 playable end to end in the web build | the Gettysburg UI work | being built |
