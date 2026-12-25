# 018: Time is the steady thrust

*2026-12-24. The idea is Casey's; the tests are in [plato-papers](https://github.com/SuperInstance/plato-papers/pull/2), "Relationships First".*

> To a pilot the view in front is two-dimensional, with thrust adding a direction, like time in the song that is the flight. But time is a steady thrust that everything else is calibrated to, where the engine's thrust changes the pressures and pulls of the physical parts.

This is exact, and it splits what a harness can learn into two kinds.

| | From looking, with a clock | Only from a push |
|---|---|---|
| Time until contact | yes | |
| How near it passes, in widths of the other boat | yes | |
| Which way it is going, compared with us | yes | |
| How far, how large, how fast | **no, however long you look** | yes |

On a steady course a camera finds three of the four things it would like to know about another boat, and never the fourth. One turn, or a change of thrust, brings it in.

## What follows for the harness

- **Record the clock first.** It is the one measure the boat, the sensors and the simulator share. A log with a bad clock is a song without a tempo, and nothing can be compared.
- **Store relationships, add the scale later.** Two recordings of the same event at different distances are one recording. A replay can be stretched.
- **A quiet day teaches ratios, and a manoeuvre teaches physics.** If the harness wants to learn masses, forces and distances, a steady course will not do, whatever its length. It should *ask* for a turn, or go through the log for the moments when someone made one. That is one more reason why the times a person takes the wheel are worth so much.
- **In simulation, check both apart.** A simulator can have all its ratios right and its scale wrong, and look perfect on a steady course.

This gives [003](003-smallest-autopilot.md) a cheap first test that never touches the rudder: time to contact from a camera and a clock, compared with what the radar says. As a comparison, not as a lookout.
