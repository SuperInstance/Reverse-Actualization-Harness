# 035: The engine is an operational fiction

*2026-12-29. Casey's correction to [034](034-the-first-skin-is-a-battlefield.md), and what reading `stage`, `erised`, `erised-sequencer`, `erised-fleet-table`, `erised-exocortex`, `holodeck-core`, `bare-metal-plato`, `plato-ship-demo` and `git-native-mud` closely says it means.*

## The story to remember

034 called the backend "one engine whose inputs can be swapped": a clock, a world, and a plug where a sensor goes. Casey: *sort of, but the engine is an operational fiction.*

The repos had already said it, each in its own words:

- **erised:** *authors the conditions; the fiction plays itself.* A cast, a setting, a cadence, a tick economy, a DM who opens and closes the scene. Nobody writes the outcome.
- **erised-sequencer:** *the engine doesn't care who narrates; it only cares that everything lands as receipts.* The deterministic engine *is* the simulated backend. To go live, fill a seat with a real model and keep the ledger exactly as it is.
- **erised-fleet-table:** *the play moves on real fleet mechanisms, not metaphor.* The cleric's commune re-derives a real receipt chain; the ranger's scout is eleven real API probes. Gamified is not fake, and real work-product comes out the other side.
- **stage:** a production is a repo. Cast, scenes, tape, moments, a director, earned moments and scars. *If it is not in the repo, it did not happen.*
- **holodeck-core:** every room carries a `DataSource`: `Real`, `Sim` or `Mixed`.
- **bare-metal-plato:** a device *is* a room. It announces itself with an ensign tile, publishes its tools, and climbs turbo-shell levels from raw to ensign.
- **erised-exocortex:** a strategy proven across nights is compiled into a script that runs at zero thought inside a deadband. A breach wakes the keeper and leaves a scar.

**So:** there is no physics engine waiting for its inputs. There is a fiction with laws: who sits at the table, what each seat may see, how time is spent, how dice are cut, what a rewind keeps. It is *operational* because every beat lands as a receipt and the moves can run on real mechanisms. Reality does not arrive through a plug in the engine. It arrives by **taking a seat or becoming a room**: a sensor's room flips from `Sim` to `Real`, a scripted seat is handed to a model or a person, a dice roll is cut from the ledger. The fiction does not change. Who plays it does.

## What this changes in the gradient

| README stage | In the repos' own terms |
|---|---|
| Picture | the setting and the cast sheets (erised presets, `stage/productions/*/cast/`) |
| Movie | scenes on the tape, stable points to scrub (sequencer `stateAt(k)`) |
| Bound game | seats and rooms bound to real mechanisms (fleet table); dice from the ledger; a mechanical referee |
| Edge interface | a room whose data source is `Real`; a device that has donned its shell; a compiled script running inside its deadband |
| Last mile | the work-product that comes out of the run (the fleet table's quest log; the stage's night that "spits out what is going to happen when the repo gets built for real") |
| The closed loop | scars that survive rewind, earned moments, nights compiled into scripts |

## Gettysburg, read again

The battle was never a physics simulation. It is a production. Lee, Longstreet and the couriers are seats; the Narrator and the cold visitors are seats; the clocks are the cadence; a courier's late, partial report is a whisper scoped to one seat (the stage's W1: a seat is shown only public lines and its own whispers). The typed script is the DM's beat script, and the strip test proves the fiction plays itself: take every OUTCOME out and the world still runs, bit for bit. The override log is a scar. The ground and the vantages are rooms with gauges. Another skin keeps all of that and changes who sits in the seats and what feeds the rooms.

## Rocks

- **The fiction grades itself unless something outside it writes.** The stage's referee found that one hand held every pen. Seats, scores and the director's reflection must not all come from one session, and the tape must be captured at the wire.
- **A branch is a new sample.** The sequencer's past replays byte for byte because its dice come from the ledger. A model in a seat does not; branching it re-asks a model that is not the one on the tape.
- **Pre-registered predictions are only honest if the premise is not the prediction.** Game night's board #2 forecast was in its own prompt.
