# 001 First reading

*24 December 2026*

## Said back

Start with a picture of the thing working. Make it move. Tie it to real wind and real delay until it stops lying. Then plug in the real rudder and
change nothing else. Only at the end does anybody choose a connector, because only then does it matter which.

And then the turn that makes it more than a workflow: the boat goes out, and **every day at sea becomes a test that the next version has to pass.**

## What is new in it, and what is not

Not new: simulation before hardware, the same code in both (PX4 has done it for years), digital twins, learning from logs.

Less common, and worth protecting:

1. **Detail is pulled, never pushed.** Most projects choose parts first and find out later what the parts were for.
2. **The moment a human takes the wheel is data.** Not a failure to hide in a log: the most valuable line in it.
3. **Idle time on anchor is part of the design.** Boats have it. Cars mostly don't. The machine studies its own bad days while the crew sleeps.
4. **One thing gets sharper; nothing gets thrown away.** The prototype is not thrown over a wall.

## The question it hangs on

The README's first line is *"Simulate the app well enough and you'll stop calling it a simulation."* Everything rides on **well enough**. Well enough for
what, measured how, and who says so?

A possible answer: a simulation is good enough *for one decision* when it would have made the same decision that the water made. Not "looks right". Not
"small average error". If the simulator says controller A beats controller B, does the sea agree?

That can be counted, so each stage could have a gate with a number on it.

## An older cousin

In May 2026 the fleet's docs had a [Reverse-Actualization Truck](https://github.com/SuperInstance/SuperInstance/blob/main/docs/reverse-actualization-truck.md): a system that
worked while Casey was away, and learned his limits from what he overrode. *"After 3+ overrides with same direction → infer constraint."*

Same root, other branch. The truck learned what the *person* wants from overrides. The harness learns what the *sea* does from them. At the wheel those are
hard to tell apart: when a skipper grabs the wheel, was the autopilot wrong about the boat, or wrong about what he wanted? **The log has to
be able to say which.** One button with three reasons might be enough.
