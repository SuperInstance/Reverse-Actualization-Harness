# 002 Objections

*24 December 2026. The best case against the idea that a day of reading could find. Many of the papers below are preprints. Their numbers were read from
the pages linked.*

## 1. A simulator can be detailed and still rank things wrongly

[Kadian et al.](https://arxiv.org/abs/1912.06321) compared robot navigation in simulation and in the real room. At first, succeeding in one said little about
succeeding in the other: a rank correlation of 0.18. (By another measure, which also counts how short the path was, it was 0.60.) The agents had learned to
slide along walls, which only the simulator allowed. After tuning the simulator, both were above 0.84, though measured on the same runs it was tuned on.

*So:* "real constraints" is not enough. Something will always find the hole. Measure whether the simulator **ranks** designs as the world does.

## 2. "Swapping a mock for a real bus shouldn't require a rewrite" is bought on day one

[Joshi on deterministic simulation testing](https://martinfowler.com/articles/deterministic-simulation-testing.html): a system replays exactly only if clock, network and storage were
put behind seams from the start. It cannot be added later. And a simulator that works in whole messages never sees half a message, which is what a real NMEA line
gives you on a bad day.

*So:* this pulls against "lazy detailing". The way out may be that **the seams come first and the details last**. Clock, inputs and outputs are not details.

## 3. Replaying yesterday cannot judge tomorrow's autopilot

If a new autopilot had steered differently, the boat would have been somewhere else, and the log has nothing to say about there. [Voloshin et
al.](https://arxiv.org/abs/1911.06854) found that estimates from logs get worse over longer times, and much worse the further the new policy is from the old one. [Cao et
al.](https://arxiv.org/abs/2506.04218) found the same shape in driving: scoring against a recording misses how errors build up.

*So:* the README's "Replay & Study" is right for **finding** hard days and for **fitting** the model. It is wrong as a **score**. A new controller needs the
closed loop, and then the sea with a hand near the wheel.

## 4. The last mile does not render itself

[HWE-Bench](https://arxiv.org/abs/2603.18102) asked language models for board-level schematics: the best got 8 in a hundred fully right. [MUSE](https://arxiv.org/abs/2605.28579),
for multi-part CAD assemblies: 58 in a hundred at best. A small set with a limited part library went much better, 18 of 20 at the first try
([pcbGPT](https://arxiv.org/abs/2606.01188)), and its authors still want an expert to look.

*So:* "build artifacts are compiled output" holds when the parts are **modules somebody already built and wetted**. Choose from a shelf; don't invent.

## 5. The sea is the hard part, and little is proven there

[Sim2Sea](https://arxiv.org/abs/2603.04057) took a policy from simulation to a 17-tonne vessel, and reports how that went in words more than in counts. A good
[physics-plus-learned model](https://ir.library.osaka-u.ac.jp/repo/ouka/all/104793/JMarineSciTechnol_2026.pdf) of a ship's turning was tested at 1/108 scale on a calm pond. Video world models
[look right and get the physics wrong](https://arxiv.org/abs/2601.21282). We found no learned course-keeping autopilot with a fair comparison at sea.

*So:* either this is much harder than it looks, or it is an open door for somebody with a boat, a winter, and a habit of writing things down.

## 6. One that needs no paper

A pretty game early on makes people fall in love with it. [Buchenau and Suri](https://dl.acm.org/doi/10.1145/347642.347802) warned about polished prototypes in 2000. The more the
picture feels real, the harder it is to hear the water say no.
