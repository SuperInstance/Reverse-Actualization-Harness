# 004 What the fleet already has

*24 December 2026. From reading and running the repos, not from their descriptions.*

| Need | Already there | Fits how well |
|---|---|---|
| Cells that don't care whether a value is mock or real | [quilt](https://github.com/SuperInstance/quilt) | the natural seam for "continuous identity" |
| Decide what may act, and keep a record that replays | [jacquard](https://github.com/SuperInstance/jacquard) | close to stage 4's gate: the controller proposes, a small kernel disposes |
| Watch a camera and write only what changed | [telltape](https://github.com/SuperInstance/telltape) | a deck camera's side of the log |
| Logs from machines that were out of touch | [SmartCRDT](https://github.com/SuperInstance/SmartCRDT) | wheelhouse, engine room and shore each keep their own, and merge |
| Say what must always hold, and have contradictions found | [the rule compiler](https://github.com/SuperInstance/superinstance-pchi-plugins/blob/main/docs/rules.md) | the *contract* on a part nobody has chosen yet |
| Agents that propose and never go around a person | [the PCHI plugins](https://github.com/SuperInstance/superinstance-pchi-plugins) | the same shape, on a stage and not a boat |

**What is missing:** a physics model, a recorder with one honest clock, a gate that says "good enough", and anything that emits a wiring diagram.

**A thought on order.** The temptation is to begin at the Picture because the README does. But the closed loop is the new part, and it can start today with a
logger. A season of good logs is worth having even if every other idea here turns out wrong.

*Disagreeing with that:* a logger built without knowing what the game will ask is how you get a season of the wrong logs.
