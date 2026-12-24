# 005 Which game is good enough?

*24 December 2026*

[Note 001](001-first-reading.md) said everything rides on "well enough", and that a game is good enough when it **ranks** designs as the sea does. That can be tried on a
desk. So: a [small experiment](experiments/which_game_is_good_enough.py) in plain Python ([output](experiments/which_game_is_good_enough.txt)).

**The sea here is a program too.** Nothing below is about a real boat. It is about which *kind* of game to build first.

## The setup

One boat is "real": it answers the wheel nonlinearly, 0.6 seconds late, through a hydraulic ram that moves 6 degrees a second, in a seaway. Somebody steers it for ten
minutes and that log is all we get. From the log we build games of growing honesty. Forty autopilots play in each. Do they finish in the same order as at sea? (1 is the same
order, 0 is no relation. Twenty repeats, medians.)

| The game | log from a good helmsman | from a heavy-handed one | from zig-zags |
|---|---:|---:|---:|
| replay: whose rudder is most like the one in the log | 0.61 | 0.84 | 0.87 |
| the fitted boat, flat calm, a perfect ram | 0.59 | −0.15 | −0.11 |
| + the slow ram and the delay | 0.91 | 0.79 | 0.85 |
| + the waves left over in the log | 0.93 | 0.96 | **0.98** |
| waves, but a perfect ram and no delay | 0.32 | 0.35 | 0.28 |
| *another day at sea* | *0.96* | *0.96* | *0.96* |

## What it seems to say

**1. The ram and the delay matter more than the sea.** A pretty seaway on a boat with a perfect ram ranks autopilots hardly better than chance. A flat calm with an honest ram does well. A
perfect ram rewards the pilot that saws at the wheel. *Bind the actuator before the weather.* Nobody would put that in the movie, because it isn't pretty.

**2. A good helmsman is a bad teacher.** He steers so well that the log hardly shows how the boat turns. The boat fitted from his log was nonsense: in some repeats it turned the wrong way. Ten
minutes of zig-zags described her properly every time. So the log of a perfect trip is worth less than it looks, and **somebody has to do something awkward on purpose.**

**3. With all of it in, the game ranked them as well as another day at sea would.** That is a place to stop: past there, more honesty buys nothing for *this* decision.

## What disagrees with my own note 002

Objection 3 said replay cannot judge a new controller. Here replay was not bad at all, and its favourite usually finished in the first three. Perhaps because these forty autopilots are all one
family, and "how much rudder" is most of what separates them. Perhaps the objection is weaker than the papers make it sound, for a thing as simple as holding a course. **Not settled.** Try pilots of
different kinds, and a log from weather the new day doesn't have.

## Why not to believe it yet

- The game and the "sea" are cousins: both are the same kind of equation. A real sea is not.
- One boat, one speed, one cost (off course, plus work for the ram). A different cost could change the order.
- The 0.6 seconds was *given* to the game. Aboard, it has to be measured.

## If it holds up

A gate for stage 3 could read: *"It ranks two settings we have both tried as the water did, and more detail no longer changes the order."* That is lazy detailing with a stop rule: **add the next piece of reality
only while it still changes who wins.**
