# 016: Leave it ashore

*2026-12-24. After building an engine out of small parts for [`superinstance`](https://github.com/SuperInstance/plato-portal/pull/5).*

A harness could try to hold every sensor, every simulator and every pilot at once. The other way
is a small engine that holds nothing, and a locker of parts that are loaded only when an
application names them. We built the second to see what it costs.

| | |
|---|---|
| The engine | one file, no dependencies |
| Parts to start with | twelve, each unaware of the others |
| An application | a list of parts and the wires between them, as JSON |
| What goes on the boat | the engine and the parts it names: 44 of 98 kB for one example, 60 for another |
| Growing later | name one more part |

## What it taught

1. **The four sides are enough.** What goes in, what can be set, what it does, what comes out. A
   thermometer, a language model and a person who says yes or no all fit.
2. **A stand-in is a part like any other.** The greenhouse example has a made-up room where the
   sensor and heater will be. Working backwards from a picture is then a series of swaps: start
   with every part made up, and replace one at a time with the real thing. The wires do not change.
3. **Slow parts must not hold up quick ones.** The first draft waited for each part in turn. One
   question to a model would have blinded every sensor for as long as the model thought.
4. **Write down what was left behind.** Packing prints what stayed ashore. A list of what a thing
   does *not* contain is easier to check than a promise that it is small.

## What does not fit, so far

- Sound and pictures. A tick is too coarse for them.
- Orders. A wire holds the latest value: right for a temperature, wrong for an instruction that
  must not be skipped.
- Two machines. A wire that can break needs an answer for what happens then, and there is none yet.
- No real sensor has been on the other end of any of this.

## A thing to try here

Take the autopilot from [003](003-smallest-autopilot.md), and write it as a rig with every part
made up. Then the first recorded day at sea replaces one part, and the harness can say exactly
which of its answers changed.
