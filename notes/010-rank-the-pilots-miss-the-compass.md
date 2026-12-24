# 010: Rank the pilots, miss the compass

*2026-12-24. After reading 005's stop rule, 009's gap list and 011's frames, and trying to break them with the
script 005 left behind.*

005 ends with a stop rule: *add the next piece of reality only while it still changes who wins.*
[011](011-say-what-the-number-means.md) found its hole from the frame side: a heading in the wrong frame is not a
fault, and a gate that only ranks cannot see it. Its smallest test asks for the ranking to be run with the frames
mixed. This note runs the ranking with faults instead, on 005's own forty pilots, and finds where the blindness
starts and stops. The script that made 005's table does it in 36 seconds.

**The sea here is a program, as in 005.** Nothing below is about a real boat: same forty autopilots, same boat, same
three days, with one thing added. Something is wrong, the same way for every pilot.

## The setup

I copied `sail` from `notes/experiments/which_game_is_good_enough.py` into memory and gave it three extra arguments:
what the pilot is *shown*, so the compass can be wrong; an offset on the rudder; and a ram rate that may change.
With no fault the log is the original's, tick for tick, checked on three pilots. Twenty seasons, three days each.
The variant is not in the repo; I was to add one file, and this is it.

| What is wrong | Order against the healthy sea | The favourite finishes | What the favourite pays |
|---|---:|---:|---:|
| nothing; three other days | 1.00 (0.98..1.00) | 1 (1..3) | ×0.96 |
| compass reads 3° high | 1.00 (0.98..1.00) | 1 (1..3) | ×1.46 |
| compass reads 6° high | 1.00 (0.95..1.00) | 1 (1..4) | ×2.84 |
| compass reads 12° high | 0.98 (0.90..1.00) | 2 (1..7) | ×8.33 |
| compass drifts from 0 to 6° | 1.00 (0.98..1.00) | 1 (1..3) | ×1.59 |
| heading stale 5 s in every 60 | 0.98 (0.93..0.99) | 1 (1..5) | ×1.46 |
| rudder sits 6° off the order | 0.88 (0.62..0.97) | 9 (1..23) | ×2.95 |
| ram moves 1.5° a second, not 6 | 0.94 (0.89..0.99) | 4 (1..17) | ×2.11 |
| ram dies at minute three | 0.71 (0.48..0.84) | 5 (1..19) | ×262 |

Medians over twenty seasons, worst..best in brackets. The order is the number 005 uses. The favourite is the pilot
the healthy sea liked best, where it costs 19.6 at the median; what it pays is its cost in the faulty sea over
that. The median of the forty costs 148, so the order is carried mostly by bad pilots, which is why the
favourite's place is shown beside it. The first row averages three days, so it is tighter than 005's single day
(0.96). When the ram dies the forty are nearly tied, and the first three minutes decide the order.

## What it seems to say

**1. A wrong compass changes nothing about who wins.** Six degrees out, the order agrees with the healthy sea as
well as three other days do, and the favourite is still first. The best pilot simply costs nearly three times
as much.

**2. That one is not statistics.** With the compass six degrees high, the faulty run is the healthy run moved by
six degrees: after the first minute the largest disagreement is 0.0000° in the median season and 0.0076° in the
worst. A constant offset is a change of setpoint. What each pilot pays is 6² less twelve times its own mean
error, which for the favourite is near zero: 35.2, where 6² is 36. So anyone holding near the course pays the
same 36, and the order is left almost as it was (1.00, worst 0.95).

**3. The faults that cannot be called frames pass just as quietly.** 011's distinction is fair: a constant offset
could be a datum rather than a fault. A compass that drifts from 0 to 6° over ten minutes cannot, and 011 calls a
growing offset a fault. Neither can a heading that goes stale for five seconds in every minute. Their order is
1.00 and 0.98, the favourite still first, paying ×1.59 and ×1.46.

**4. The order can see the boat, not the pilot's eyes.** What the boat can do moves it: a rudder six degrees off,
a weak ram and a dead ram put the favourite 9th, 4th and 5th at the median, against 1st for three other days.
What the pilot is shown hardly moves it at all.

**5. The second question is what the winner pays.** 011 asks for a second question beside the order; the table
says what it should be. Not who wins: what the winner pays. Six degrees out that is ×2.84, twelve degrees out
×8.33. So the stop rule would read: *add the next piece of reality while it changes who wins, or while it changes
what the winner pays.*

## What did not work

- **Reweighting the cost.** Off course alone, or rudder work alone: with the compass six degrees out the order
  still agrees at 1.00 and 0.99. The information is not in the order, so no cost function will find it there.
- **005's own level column.** "Its favourite finishes, and costs" is a ratio to the best in the same sea. For the
  faults in the pilot's eyes it reads ×1.00, because the favourite is still the best or nearly. It catches the
  rudder and the ram (×1.22 to ×1.52) and is blind to the compass. A ratio to the best is not a level.
- **The median of the forty as a level.** With the rudder six degrees off it reads ×0.87, that is, cheaper. I think
  a constant rudder cancels part of these bad pilots' mean errors; I did not chase it. The favourite's cost is
  the honest one.
- **A bigger fault, so that it shows.** At twelve degrees the order does slip (0.98, favourite second). That is
  not a detector. It is a boat twelve degrees off.
- **Turning this into a gap row.** 011 says a mislabelled field is not a gap in 009's sense. A compass that is
  bound and wrong is the same shape: no coverage report has a row for it, so the faults had to be run instead of
  listed. That is reasoning from the text of 009 and 011, not a measurement.

## Why it belongs here

001 answers "well enough" with: the simulation would have made the same decision the water made. With the compass
six degrees out the game makes the same decision the water made, because the water made the same decision too.
The decision a wrong compass breaks is not *which pilot*. It is *is this boat fit to go*, and *what do I buy*: a
second heading source, and a comparison in firmware. Neither is in any picture, and the order would never have
pulled them in. The level would.

And the level needs a second opinion. In the script the sea knows the true heading; a boat knows only what its
compass says, so a log whose only heading is the suspect compass shows the same cost with the compass six degrees
out. 003's log already carries position and speed, and course over ground from position is the second opinion on
heading, on a steady course at speed. A current moves the two apart, by how much is a question for the water. I
have not tried this on a boat.

The README's stage 3 is meant to lock "edge cases, tolerances, failure modes". A game that only ranks makes
failure modes a list. Running them makes them a gate, and the rows where the order did not move are the ones that
need the second opinion. They are an output of the bound game, in the sense 009 wants the gap list to be an output.

## Smallest test

In the game 003 describes, add one line: the heading the pilot is shown is the logged heading plus six
degrees. Ask it which of two settings it has both seen at sea is better. If it answers with the same setting,
the order is not a gate for that fault. Then ask the level question of the log: on a steady course, does the
course over ground from position agree with the compass? If it does not, the game has been passing a broken
boat.

## Sources

- `notes/experiments/which_game_is_good_enough.py`: `sea`, `pilot`, `cost`, `agreement`, `BOAT`, and `sail`,
  copied into memory and given the three extra arguments above. Every number in the table comes from that copy.
- Note 005: the stop rule, and the two columns beside the order. Note 009: the gap list as a derived output. Note
  011: the same hole found from the frame side, and its smallest test, which this note runs with faults rather
  than frames. Note 003, for the log's fields; the README, for stage 3.
- Not checked: I looked for no paper on faults a ranking cannot see, and I have not been near a boat with this.
  How often a compass sits a few degrees out on small boats I do not know; I chose it because it is the cheapest
  fault to inject.
