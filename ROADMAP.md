# Roadmap to 1.0

*2026-12-29, revised the same night after Casey's correction ([note 035](notes/035-the-engine-is-an-operational-fiction.md)) and after reading the decomposition works ([note 038](notes/038-resolve-low-hand-up-the-rest.md)).*
Each version moves only when something real has used it. The "True in use"
column is the gate; until it is true the version stays where it is, however
much code exists. The state column follows note 007: **drawn** means described
and not yet shown by a run.

## The idea

**The engine is an operational fiction.** Not a physics engine with plugs for
sensors, but a production with laws: a setting, a cast of seats, rooms with
gauges, a cadence that spends time, dice cut from the ledger, a director who
opens and closes scenes, and a tape on which every beat lands as a receipt. The
fiction plays itself; nobody writes the outcome. It is operational because its
moves can run on real mechanisms, as the fleet table's did.

Reality enters by **taking a seat or becoming a room**, never by a rewrite: a
room's data source goes from `Sim` to `Mixed` to `Real` (holodeck-core), a
device announces itself as a room and climbs its turbo-shell (bare-metal-plato),
a scripted seat is handed to a model or a person (erised-sequencer), a proven
strategy is compiled into a script that runs inside its deadband until surprise
wakes the keeper (erised-exocortex). Rewinds keep their scars. The last joint
stays soft: some seat is always a person, on purpose.

The stage is a MUD the engineers build ([note 036](notes/036-the-stage-is-a-mud-the-engineers-build.md)):
rooms are addresses with exits between them; equipment in a room carries its
manual; NPCs stand on an autonomy ladder (fixture, shopkeeper, guard, tutor,
officer), and a tutor walks any greenhorn, agent or person, through the rooms
until they can work alone; a conversation stays in the room where it was asked,
beside the equipment it is about.

Gettysburg is the first skin: every seat scripted or a model, every room `Sim`.
The fleet table is the second, already played: the fleet as a party doing real
work.

The decomposition works run the same road from the other end
([note 038](notes/038-resolve-low-hand-up-the-rest.md)): each layer resolves what
it can, hands the rest up, and records who answered; what a higher layer answers
is what the layer below learns next. On the stage that is the ladder: any NPC may
hand a question up, in its room, to a higher rung or a seat, and what moves down
is a script line, never weights. The Thor's room, and one day a boat, are skins where rooms go `Real`.

## What each harness idea is, in the repos' own terms

| Harness idea | Its form in the repos | Already running in |
|---|---|---|
| Picture | the setting and cast sheets | erised presets; `stage` cast/ |
| Movie | scenes on the tape; stable points you can scrub | `stage` tape and moments; sequencer `stateAt(k)` |
| Bound game | seats and rooms bound to real mechanisms; dice from the ledger; a mechanical referee | erised-fleet-table; sequencer dice `sha256(prev_tip\|seq\|solid\|n)` |
| Edge interface | a room whose data source is `Real`; a device as a room; a compiled script in its deadband | holodeck-core `DataSource`; bare-metal-plato ensign and turbo-shell; erised-exocortex |
| Last mile | the work-product that comes out of the run | fleet table quest log; stage night runs |
| Closed loop | scars that survive rewind; earned moments; nights compiled into scripts | erised, sequencer, stage `EARNED.jsonl` and `SCARS.jsonl`, exocortex |
| The hand on the wheel | the human seat; the scar a breach leaves | sequencer's Stranger beat; exocortex breach receipts |
| Label the picture (007) | provenance on every tape line; each room's data source | stage `fidelity`; holodeck `DataSource` |
| Two verdicts, outside judge (009) | coherent tape against the world at the wire; a referee who did not write the fiction | stage referee report, round 2 |
| Resolve low, hand up the rest (038) | an `escalate` line in the room; candidates for a lower rung's script counted from the tape | signal chain L0 to L4 (`plato-nervous`); `harness/distill.py` |
| "Well enough" (001, 005) | predictions registered before the night, scored after, never including the premise | sequencer and fleet table predictions; stage §8 |

## Gettysburg's modules as parts of the fiction

| Gettysburg module | Part of the fiction | Reusable piece |
|---|---|---|
| Fixed-step clock (item 14) | the cadence: beats on the tape, exact rewind | sequencer-style seq and stable points |
| Two army clocks (item 15) | each seat's own sense of time | per-seat clocks |
| Couriers, late and partial reports (Stage 3) | whispers scoped to a seat; what each seat may be shown (stage W1) | scoped comms (holodeck `say`/`tell`), the W1 checker |
| Typed script and strip test (item 16) | the DM's beat script; the fiction plays itself | strip test as the premise ablation for any production |
| Override log | scars | stage `SCARS.jsonl`, exocortex breach receipts |
| Narrator, cold visitors, personas | seats, some of them people | stage cast and seat stability |
| Ground and vantages | rooms with gauges | holodeck rooms; `Real` once surveyed ground stands in |

## Versions

| Version | Earned by this real use | True in use before it moves | State |
|---|---|---|---|
| 0.1 The scene plays itself | Gettysburg Scene I.1 (Lee at Cashtown) run as a production: rooms with addresses, equipment with manuals, NPCs placed on the ladder, scripted beats on a hash-chained tape, played end to end by a person in the web build, with the tutor walking them in | A person plays it through once; every question an NPC could not resolve is handed up in its room, and the tape says who answered; the tape replays byte for byte on the cloud and the Thor; stripping the outcomes changes nothing; every room, piece of equipment, NPC and seat says what feeds it; every view holds only what was said in its room | drawn |
| 0.2 The honest tape | One live production, a Gettysburg session with a model in the Narrator's seat and a game night, captured at a gateway that holds the keys | The gateway diff shows the tape is what crossed the wire; W1 holds on the gateway tape; a branch re-asks the model and is recorded as a new sample, not a replay | drawn |
| 0.3 A room goes real | The Thor's room as a room with gauges whose source is `Real` (its own sensors, then the ESP32-S3 with csi-snap and deadband-link announced as a room), inside a production where seats tend it | No change to the fiction's laws to add the room; when a gauge cannot be read the room says so; the tape and an outside witness agree on what was missed | drawn |
| 0.4 The deadband holds | A strategy proven across nights, and the questions a lower rung handed up and always got the same answer to (`distill.py` candidates), compiled into a script that tends the real room for a week, wired to nothing that moves | The script runs inside its deadband; every breach wakes a keeper, carries its cause and stays as a scar; the deadband was priced from history, not authored; every compiled candidate was judged walk-forward against a tape written at the wire, never against the model that answered | drawn |
| 0.5 The fleet table in service | The cloud and Thor quest loop run as a production: areas as rooms, the runner and checks as equipment with `QUESTS.md` as their manual, Thor agents as NPCs on the ladder, `LESSONS.md` as the tutor, quests as scenes, the cloud judge as referee, results as receipts kept in their area | A month of nights; every accepted result has its evidence on the tape; scars from failed quests are read by the next night; a fresh reader finds nothing accepted that the tape cannot back | drawn |
| 0.6 A prediction earns its keep | One real decision taken because a pre-registered prediction from a night held | Predictions declared before the night with their probabilities, scored against a ledger-only forecaster, and the premise was not the prediction | drawn |
| 0.7 Work-product out | A night whose output is a build page another person uses: Gettysburg assets from sourced records, or the room skin's parts and wiring | Someone who was not at the table builds from the page alone | drawn |
| 0.8 A stranger stages a skin | A newcomer authors a new skin from SCHEMA and the docs alone, without the code | Every guess they had to make is fixed in the docs; the Rust and Python pieces agree on the locked vectors, including the ladder and the escalation rule in `honest-core`'s places stud | drawn |
| 0.9 Scars write the tests | A scar from a real night becomes a pin the next version must pass | The pin came from a recording, not from someone's idea of a hard case | drawn |
| 1.0 | Three skins under one set of laws: Gettysburg, the fleet table, the room | Four weeks with no skin-specific code in the laws; every claim in the README generated from the ledger; 0.1 to 0.9 still pass on a re-run | drawn |

## Out of 1.0

- **Anything that moves in the world.** Real rooms are read, and scripts tend them, but no seat drives an actuator. A hand on the disconnect comes after 1.0.
- **The boat.** It is the first skin after 1.0; plato-ship's rooms (dock, ship, hold, bridge) are where it would start.
- **Forecasting claims from a night's branch tree, and season-loan economics.** The stage's referee found both dead as claimed.
- **Training models on the tape.** Nights are compiled into scripts, not weights. The signal chain's rule for what moves down a layer is kept; its destination (a LoRA) is not.
- **Free-form generated schematics.** The last mile uses a fixed part library.

## The building blocks

The laws take their record, clock, verdict and error types from the shared core
the Rust crates and Python packages are being built on, and add the seat, the
room's data source, the scar and the gap. Existing pieces: `stage` (tape and
moments), erised-sequencer (ledger dice, stable points), holodeck-core (rooms,
gauges, scoped comms), bare-metal-plato (a device as a room), erised-exocortex
(compiled scripts and deadbands), `deadband-sync` (a wire between machines),
`constraint-governor` (spend and refusals), `adoption-gate` and
`decision-battery` (judges), `e-process` and `seqe-guard` (did a change help),
`determinism-cert` (the same bytes on two machines), `staleness-cone` (what a
change makes stale).

The family meshes on shared rules, not on a shared data type. The ForgeFlux
crates shared a `Tile` and a ratio, and December's repairs (a ratio of 1.0 with
nothing measured, a translation that marked unchanged text as translated, a bad
timestamp read as 0) were each note 028 applied after the fact. `honest-core`'s
studs carry the rule instead: verdicts that keep "could not look" apart,
provenance that takes the least real, and places (`Address`, `Visibility`,
`Autonomy`, `HeldBy`) that are this stage's law.

## 0.1 in progress

| Piece | Where | State |
|---|---|---|
| Claim ledger with derived gap list | `harness/ledger.py` | runs; first ledger in `ledger/2026-12-29-cloud/` |
| README status written from ledgers | `harness/status.py` | runs; held by a test |
| Same beats, cloud against the Thor | `skins/gettysburg/same_loop.py`; fleet quest 200 | cloud side done; Thor side queued |
| Ledger from runs on the Thor | fleet quest 210 | queued |
| A room that can say it could not look, with an outside witness | `harness/record.py`, `witness.py`, `join.py`; fleet quest 220 | tested on stand-in files; Thor run queued |
| Scene I.1 as a production: four rooms, two pieces of equipment, four NPCs, 52 chained lines | `skins/gettysburg/scene_i1.py`, `harness/production.py`; fleet quest 230 | runs and verifies in the cloud (chain, rooms, W1, byte replay, strip); Thor run queued |
| The tutor's walk, for any greenhorn agent or person, as text and as data a UI embeds | `harness/tutor.py`; `TUTOR-WALK.md` and `TUTOR-WALK.json` | runs; scripted tutor, the rung's floor |
| A seat's memory of the rooms it leaves | `harness/production.py` (MEMORY) | runs; Lee carries the headquarters' talk to the ridge |
| NPCs that speak within their rung | `harness/production.py` (RUNG); the Narrator guides, the staff officer answers | runs; deterministic words on the tape |
| A local model's voice for the NPC lines, as a layer beside the tape | `voices/voice.py`, `voices/voice_check.py`; fleet quest 240 | check runs; Thor run queued |
| Questions handed up the ladder, in the room, to a higher rung or a seat | `harness/production.py` (escalate) | runs; refused sideways, down, or without its question |
| Candidates for a lower rung's script, counted from a tape | `harness/distill.py` | runs; counts only, compiles nothing; Scene I.1 has no escalation yet |
| Scene I.1 playable in the web build | the Gettysburg UI work | being built |

## 0.2 prepared

| Piece | Where | State |
|---|---|---|
| A played web session written onto a production tape, replayed state for state | `skins/gettysburg/session/` (`replay.mjs`, `session.py`) | runs in the cloud; an agent's 16-command session replays exactly |
| The gateway recorder: holds the key, builds each prompt from the seat's view, writes request and response bytes with their hashes | `harness/gateway.py` | runs against a stub provider; W1 and request-from-view checks refuse tampering |
| The gateway against a real model, and the referee's re-ask test | fleet quest 250 | queued |
| A played session by a person | the Gettysburg web build | drawn |

