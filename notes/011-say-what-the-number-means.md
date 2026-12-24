# 011: Say what the number means

*2026-12-24. After an afternoon spent arguing with a heading number.*

A number is not a number. It is four numbers wearing one coat: **a unit, a frame, a resolution, and a clock.** Bind three of them and the picture looks finished.

The unit and the clock are the two everybody thinks about. The frame is the one nobody writes down, and it is the one that makes a simulation confidently wrong. Two things called `heading` can be 12 degrees apart, both of them correct, and nobody will notice, because the picture shows one column and the difference looks like a fault instead of a fact.

Take the log schema from [003](003-smallest-autopilot.md) - the first artifact this harness would ever produce - and say the four things about every field:

| field | unit | frame / datum | resolution | clock |
|---|---|---|---|---|
| heading | degrees | true, magnetic, or relative to a mark? | ? | ? |
| rate of turn | deg/s | sign: starboard positive? | ? | ? |
| rudder angle | degrees | commanded, or at the stock, or at the blade? | ? | ? |
| speed | knots | through the water, or over the ground? | ? | ? |
| position | degrees | geodetic datum: WGS84, or what? | ? | ? |
| autopilot mode | - | whose names for the modes? | - | ? |
| override reason | - | - | - | ? |
| clock | - | - | - | UTC, GPS week seconds, or a monotonic counter? |

Eight rows and the frame column is a question mark in five of them. That is the whole note: **the first thing this harness should bind is the meaning of its own numbers, and it is the only binding that costs nothing.**

## A frame difference is not a fault

A magnetic compass is not a compass. It is a magnet with a card and some correctors, and the boat's own steel and wiring bend it. The bend is *deviation*, and it is tabulated per compass, per vessel, per heading, on a form somebody signs ([MSF116](https://maritimenz.govt.nz/media/lu4n44tr/compass-declaration-and-table-of-the-deviations-of-the-standard-v12.pdf)). The wire standard agrees: NMEA 0182 cannot carry "heading". It has [HDM](https://gpsd.gitlab.io/gpsd/NMEA.html#_hdm) for magnetic, [HDT](https://gpsd.gitlab.io/gpsd/NMEA.html#_hdt) for true (deprecated in 2008), and [HDG](https://gpsd.gitlab.io/gpsd/NMEA.html#_hdg) for heading *plus* the deviation and variation needed to convert between them. The frame is part of the identity of the sentence, not a decoration on it.

So I built a toy one-dimensional yaw model and mixed the frames on purpose. *Every parameter below was chosen by me, not measured from a boat:* yaw `r' = (0.3*delta - r)/4`, `psi' = r`; the rudder slews at 6 deg/s, the number [005](005-which-game-is-good-enough.md) used; the controller runs every 0.5 s with gain 1.5, a 0.5 deg deadband and a 30 deg limit; 0.05 deg/s of yaw drift from current; and a compass reporting `psi + 12*sin(psi)` - my stand-in for a card - quantized to 1 deg or 0.1 deg.

| what I changed | course error at settle | peak-to-peak heading |
|---|---:|---:|
| clean: no deviation, 0.001 deg compass | 0.94 deg | 0.00 deg |
| deviation, setpoint and feedback both magnetic | 0.78 to 1.07 deg, over seven courses | 0.00 deg |
| deviation, setpoint true, feedback magnetic | up to **12.65 deg** | - |

Course by course, same model, same controller, only the frames changed:

| intended true course | setpoint true, feedback magnetic | setpoint magnetic, feedback magnetic |
|---|---:|---:|
| 000 | 000.8 | 000.8 |
| 030 | 025.7 | 030.8 |
| 060 | 051.6 | 060.9 |
| 090 | 079.2 | 091.0 |
| 120 | 109.7 | 121.1 |
| 270 | 282.7 | 270.9 |

The display reads 030 in both columns. In the left column the boat is on 026 and does not know it, and neither does the log.

## The gate is blind to this

[005](005-which-game-is-good-enough.md) proposes a gate: *it ranks two settings as the water did.* A frame error shifts every autopilot in the family by the same amount, so the ranking is untouched. **A simulation that is 12 degrees wrong passes the gate.**

That is a hole in the stop rule as well - *add the next piece of reality only while it still changes who wins.* Frames do not change who wins and they cost nothing to bind, so the rule says leave them out. Two exceptions are needed: bind what is free, and bind whatever the gate's own metric cannot see.

This is not a gap, which is what [009](009-say-what-you-did-not-bind.md) is about. A gap is a thing that is missing. A field with the wrong frame is a gap wearing a number, and it is worse, because it looks complete.

The other fault is older and duller. Angles wrap: 359.9 degrees and 0.1 degrees are 0.2 degrees apart. Compute the error without wrapping it and the boat gets 359.7 degrees of error where it should have 0.1. I ran the crossing both ways:

| | wrong-direction rudder commands | course excursion |
|---|---:|---:|
| error term wrapped | 0 | 0.02 deg |
| error term not wrapped | 6321 | **282 deg** |

## What did not work

- **A units library on the schema.** It addresses the wrong axis. The failure was never knots against metres per second; it was the frame, and a unit library cannot carry a frame because a frame is a property of a *device*, not of a dimension.
- **Deriving the frame from the data.** It cannot be done, and the reason is worth keeping: a magnetic heading and a true heading differ by a smooth function of heading, so no fit over a log can say which column is which. What *can* be derived is the correction curve - the card. The label has to be declared; the card can be fitted.
- **Putting the frame in the field name** (`heading_deg_mag`). With eight fields the names get long, and worse, they pin the frame to the producer. A compass swapped at sea changes the name and every consumer breaks, instead of being caught by a header that says *these columns changed*.
- **Converting at the boundary** (SI and radians everywhere inside). I did this, and the wrap fault landed exactly on the conversion. The boundary is where the meaning is decided, so the boundary is where it has to be right.
- **A separate document for the frames.** It goes stale, which is what happened to the receipt chains in [009](009-say-what-you-did-not-bind.md). The frames belong in the schema's own header, where a producer cannot forget them.

## Why it belongs here

Reverse actualization says bind a detail when a boundary demands it. The meaning of a number is the cheapest detail in the whole harness: no part numbers, no wiring, no firmware, no hours on a boat. It can be bound at stage 1, in the picture, where the README says everything begins. It is the picture's own coordinate system, and a picture without one is a picture of nothing in particular.

Axiom 2 says swapping a mock sensor for a real bus should not need a rewrite. A mock GPS and a real NMEA bus differ in frame at least as much as in transport. If the seam carries the frame, the swap is free; if it does not, the rewrite arrives later, and it arrives as a bug rather than as work.

[006](006-from-mending-the-fleet.md) found that the seam was there and a clock went round it. This is the same failure one axis over: everything that touches a number comes in through the front door - the unit, the frame, the resolution, the clock - or the same loop in the game and aboard is a wish.

## Smallest test

1. Take the eight fields above. For each, write one line: unit, frame, resolution, clock. Count the lines you cannot fill in without asking a person. I filled in one row and gave up on `heading`, which has four plausible answers. That count is the number of undeclared bindings, and fixing them is free.
2. Take any log with two producers of the same name and difference the columns against heading. A smooth curve is a frame difference - that curve is the card. A growing offset is a fault. One line of code separates them.
3. Break the good-enough gate on purpose: mix the frames in the game and run the ranking from [005](005-which-game-is-good-enough.md). If the order does not change, the gate cannot see this class of error, and the gate needs a second question next to it.

## Sources

- The log schema this note argues with: [003](003-smallest-autopilot.md). The ram speed, the good-enough gate and the stop rule: [005](005-which-game-is-good-enough.md). The seam and the clock: [006](006-from-mending-the-fleet.md). The gap list, and why a gap list cannot cover a mislabelled field: [009](009-say-what-you-did-not-bind.md).
- NMEA 0182 sentences HDM, HDT and HDG, as documented in the gpsd reference: <https://gpsd.gitlab.io/gpsd/NMEA.html>.
- The compass deviation card and declaration form (MSF116, New Zealand Maritime Transport): <https://maritimenz.govt.nz/media/lu4n44tr/compass-declaration-and-table-of-the-deviations-of-the-standard-v12.pdf>.
- What I could not check: I have no vessel and no compass, so every number in the tables above is one I chose. The 12 deg sine is a stand-in for a real card, the 1 deg resolution is an assumption, and the yaw model is the simplest thing that shows the effect. The model ran as a throwaway script and was not saved, so these figures are not reproducible from the repo - the standard [005](005-which-game-is-good-enough.md) met and I did not.
