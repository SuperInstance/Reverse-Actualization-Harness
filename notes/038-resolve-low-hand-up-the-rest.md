# 038: Resolve low, hand up the rest, write down who answered

*2026-12-29. Casey asked for the decomposition process, read from signal-chain and the repos of its era, and related to the stage and to the crate family.*

## The story to remember

Reverse actualization (this repo, and section 7 of FORGE-FLUX-ECOSYSTEM) starts from what the person in the room should experience and works back to the kernel. The decomposition works run the other way: they start from a whole that already works (a model, a media file, a sensor stream, a story world) and break it down until each piece runs somewhere cheap. The two meet at the room. A room is where the captain looks, and a room is where a tile lands and a cell lives.

Read across the era's repos, Casey's decomposition process has six moves. Each was a repo before it was a rule.

1. **Name the stages a signal passes through.** `signal-chain` (created 2026-05-17): oscillator into gain into filter into delay into clipper, one sample at a time. Understanding a signal means naming its stages.
2. **In every room, keep what happened apart from what was filled in, and put a dial on how far filling may go.** `signal-chain-core`, by its four skins of 2026-05-20: `tile-chain`, `bathydata-map`, `game-chain`, `universe-chain`. Each room holds snaps (hard facts with confidence) and inferences; a dial runs from locked to wildcard; an inference can be promoted to canon. `game-chain` is procedural game memory: a seed and the runs already played constrain what is generated next. One core, four skins, seven months before this repo's 1.0 asked for three skins under one law.
3. **Cut any input into the smallest unit that carries meaning, and make the cut reversible.** ForgeFlux (2026-05-29: `forge-flux`, `forge-detect`, `forge-transform`, `forge-pipeline`, `forge-conservation`, `forge-tick`, the handlers): detect, tile, transform, route, process, assemble. Every decomposer has an assembler; SubForge's subtitle pipeline, generalized. `plato-forge-bridge` makes one tile one tick: the unit of decomposition is the unit of conversation, and it is routed into a room by its domain.
4. **Each layer resolves what it can and hands the rest up; every resolution records who resolved it.** `plato-signal-chain` and `plato-nervous` (2026-05-29/30): sensor, deadband, nano model, room LoRA, fleet coordinator, cloud. The measured run: 76% stopped at the deadband, 14% at the nano model, 10% went to the cloud.
5. **What a higher layer answers is what the layer below learns next.** `SIGNAL-CHAIN-DISTILLATION.md`: "the signal chain IS the distillation pipeline". `LLM-AS-DISTILLER.md`, from Casey's own words on 2026-05-29: the large model is the thing distilled, the distiller, the builder of each cell's algorithm and the backtester; cells have fixed roles (classifier, predictor, encoder, comparator, gate, aggregator, router, GC, distiller, validator), and a cell that misses its backtest is split again. `plato-backtest` adds walk-forward validation: each prediction uses only the past.
6. **Stop where the remainder cannot be ruled, and keep it.** The "irreducible core" in the same document: the room's own self-model that no threshold captures. "The gap is the body."

The line continued after the era: `elephant` (August) read a room as a field, not a stream, and signal-chain's model-versus-code dial became one of its dials; the Quilt repos (`cot-quilt`, `quilt-neudecide`, September and October) decompose a model's reasoning, or a tiny model, into reactive cells with a ledger.

## What the harness takes, in its own terms

**A tile is a tape line.** One tile, one tick, one line in one room. The production tape already is a ForgeFlux stream with the assembler written down: every line has a room, a kind, a payload, a sequence and a hash, and the views rebuild what each seat may see.

**The autonomy ladder is the signal chain read as cast.** A layer says what a model may resolve; a rung says what an NPC may start. Both follow the same rule, and the stage now enforces it. Any NPC may answer a question it cannot resolve with an `escalate` line: in the same room, naming the line it could not resolve, addressed to a higher rung or to a seat. A hand-up sideways or down, or one with no question, is a `RUNG` fault. Who resolved each question is always on the tape. A seat is the top of the ladder, the soft last joint: a person, or a model at the gateway.

**Distil into scripts, not weights.** The era sent the higher layer's answers down as LoRA training data. The roadmap keeps training on the tape out of 1.0, but the rule for what moves down stays. `harness/distill.py` reads a tape and lists each question an NPC handed up, how often, and how it was answered. A question handed up at least three times and answered the same way each time is a candidate to compile into that NPC's script at 0.4. Nothing is compiled by the tool; a candidate carries its room's source, so one learned in a `Sim` room cannot pass for one learned in a `Real` room.

**The backtest needs a judge outside the writer.** The distiller loop compares each cell with the model's own outputs. That is the testimony the stage's referee found in round 2: a record checked against itself. The harness keeps the backtest and moves the judge: a candidate is scored walk-forward against a tape written at the wire (note 037), and the strip test removes the outcomes before anything is credited.

**The dial routes attention, not execution.** signal-chain's last note (2026-11-02) says the model-versus-code dial sends verification toward code and interpretation toward prose. The tape already splits the same way: a deterministic line carries a state hash and is replayed; a model line carries its request and response bytes and is re-asked, and a re-ask is a new sample, never a replay.

**The dial became the label, and promotion needs a receipt.** `signal-chain-core`'s dial (locked, stable, soft, wildcard) is note 007's label (drawn, simulated, shadowed, real) seen from the other side. `promote_to_canon` was a method call. Here an inference becomes canon only when a `Real` room or an outside witness backs it, and the promotion is a line on the tape.

## What the crate family takes

The ForgeFlux crates meshed on a shared data type, the `Tile`, and a shared number, the conservation ratio. December's repairs show what that cost. `forge-flux` 0.2.0: "Ratios with nothing to measure are NaN, not 1.0", "`TranslateTransform` returns an error; it used to mark unchanged text as translated", "`ForgePipeline::conservation_ratio` (always 1.0) is removed". `forge-subtitle` 0.2.0: a bad timestamp "rejects the cue instead of reading as 0". `plato-nervous` 0.2.0: a NaN reading "is never called normal", and "this crate cannot notice a sensor that stops sending". Each repair is note 028 ("could not look" is not zero) applied after the fact.

`honest-core` meshes the blocks on shared rules instead: typed certificates with no `+`, four verdicts never merged (accept, refuse, inconclusive, could not look), provenance that takes the least real, one anchored chain. Its places stud (`Address`, `Visibility`, `Autonomy`, `HeldBy`) is this stage's law. So the decomposition rule for crates is the stage's rule: cut along a law that every piece keeps, not along a struct that every piece passes on. The escalation rule belongs in that stud next to the ladder, with this repo's tests as its vectors.

## What changes in the roadmap

- 0.1 gains the hand-up: every escalation is a line in its room, and the tape says who resolved each question.
- 0.4 compiles a script from `distill.py` candidates, judged walk-forward against the gateway tape, never against the model that answered.
- 0.8's agreement between the Rust and Python pieces includes the ladder and the escalation rule in `honest-core`'s places stud.

## Rocks

- **`signal-chain-core` is not public.** Four repos import `signal_chain` and link `../signal-chain-core`; this note reads its shape (snaps, inferences, dial, promotion) from those four skins, not from its code.
- **signal-chain's own history starts on 2026-06-11**, though GitHub dates the repo 2026-05-17; the early commits were rewritten. The era here is May 17 to June 14, found by name and description search, so a sibling named differently may have been missed.
- **The ladder and the layers are a correspondence, not a measurement.** The 76/14/10 split is from the nervous system's sensor run; no production here has escalated a question yet. Scene I.1 has no escalation, so its tape and tip are unchanged.
- **Candidates are counted, not trusted.** Three identical answers from a scripted NPC prove nothing about a real room; that is why the source travels with the candidate and 0.4 asks for a shadow week first.
