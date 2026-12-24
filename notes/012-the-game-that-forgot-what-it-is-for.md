# 012: The game that forgot what it is for passes the gate

*2026-12-24. From reading 005's script for where the sea's order comes from, then changing one thing in it.*

## The sea's order is a formula

In `notes/experiments/which_game_is_good_enough.py` the sea's verdict is line 98:
`truth = [st.fmean(cost(sail(p, day, **BOAT)) for day in days) for p in pilots]`. Every game in the
table is `cost(sail(...))` on a different boat. One function, `cost` (line 46): mean squared
off-course, plus 1.0 times the mean rudder movement per second.

That is the right design for the question 005 asked - which kind of game to build first - because it
holds the objective still and varies the plant. But the gate 005 ends with, *it ranks two settings we
have both tried as the water did*, needs the water's order, and on a boat the only order anybody has
is one they computed. Computed with the same formula, the gate grades the plant and cannot grade the
formula.

## What happens when the game wants something else

Same forty pilots, same boat, same three days, the best game from 005 (fitted boat, slow ram, 0.6 s
delay, waves left over in the log). The sea's cost is left exactly as the script has it. Only the
game's cost changes.

| the game's cost | good helmsman | heavy-handed | zig-zags |
|---|---:|---:|---:|
| the sea's own: off + 1.0 work | 0.94 | 0.96 | 0.98 |
| off course only | 0.94 | 0.96 | 0.98 |
| off + 8.0 work | 0.94 | 0.97 | 0.98 |
| + 4.0 x turning, a term the sea has not | 0.80 | 0.97 | 0.98 |
| ram work only | -0.75 | -0.30 | -0.49 |

Agreement with the sea's order, medians over 8 seasons per log (005 used 20; I had a clock). The
control row lands on 005's own medians, 0.93 / 0.96 / 0.98, to within 0.01.

**A game that charges nothing for ram work is indistinguishable from the honest one.** Same agreement
to two decimals in all three logs. Its favourite finishes in the same place at the median in the
good-helmsman log, and one place lower in the other two, paying x1.05 where the honest game pays
x1.00. Charging eight times too much for it moves agreement by 0.01 at most, and the favourite one
place in two of the three logs.

**A game that wants the wrong thing outright is loud.** Ram work only inverts the order, and its
favourite finishes 33rd of 40 in the good-helmsman log, paying x33. So the gate is not blind to the
objective. It is blind to how the objective is *weighted*, which is the part a real skipper's wishes
would differ in.

**A wrong extra term may or may not show.** Turning, which the sea does not charge for, cost 0.14 of
agreement in the good-helmsman log and nothing in the other two. I do not know why; the log that
shows it is the one 005 already called a bad teacher.

## The stop rule will never pull the objective in

005: *add the next piece of reality only while it still changes who wins.* 011 found frames do not
change who wins. 010 found faults in the pilot's eyes do not. Here the weights of the objective do
not either. So the rule leaves the objective out, and the objective is the one thing in the game that
came from the picture.

003's Picture gate is *the skipper says "that"*. The bound game's gate is a formula. No note checks
that the formula is what he meant, and 001 already put the only verdict the harness does not compute
into the log: the tap, and why. Of 001's three reasons, only *it wasn't holding* is a verdict on the
holding. That is the check on the cost, and it is not one of 003's five steps.

Two things stand against it, and neither is answered here. The hand is **censored**: he takes the
wheel before the error grows, so the cost on an overridden minute is cut short, and only the minute
*before* the tap can be compared with minutes that ended in no tap. And the label only exists while
the pilot is failing: a pilot nobody touches yields no labels at all, so the hand can falsify a bad
objective at the coarse end and cannot rank two good settings. Where it matters most, the objective is
unfalsifiable by the hand.

## What did not work

- **My first sentence was "the gate cannot see a wrong cost."** Too strong, and the last row of the
  table killed it. What survives is narrower: it cannot see what the game charges for anything these
  forty pilots do not mostly differ on, and these forty mostly differ on how much rudder they use.
- **Reweighting inside the sea.** 010 reweighted the cost and the order did not move. This run is a
  different experiment: the sea's side is held fixed, so the two sides can disagree.
- **Twenty seasons.** I ran eight, for the clock. The brackets would widen; the control row says the
  copy is faithful.
- **Saving the variant.** It ran as an inline copy that imports the module and swaps the cost on the
  game side, so nothing here can be re-run from the repo. 011 says the same of its own numbers, and
  010 put its variant in a file. Both are fair complaints about this note.

## Why it belongs here

The README begins with a picture and ends with a bound game. Three notes now say what a gate cannot
see - frames (011), faults in the pilot's eyes (010), gaps (009) - and none says the objective, which
is the one part of the picture the game can read. If the formula standing in for the experience is
never checked against a person, the harness has quietly replaced the picture with its author's taste,
and every gate after it will agree with him.

001 called the moment a human takes the wheel the most valuable line in the log. This says what it is
valuable *for*: it is the only ground truth the gate does not compute.

## Smallest test

1. In 005's script, score the best game with off course only, and again with ram work only, leaving
   the sea's cost alone. Predict: the first leaves agreement unchanged to two decimals in all three
   logs, the second drives it below zero. If off course only moves agreement by more than 0.02 in any
   log, this note is wrong.
2. In a log that has the tap and its reason, take the minute before every *it wasn't holding* tap and
   every minute that ended in no tap, and compute the game's cost on both. If the tapped minutes are
   not dearer, the objective in the game is not the skipper's, and 003's step 5 has a second
   question. If they are dearer, the hand and the formula agree and this note has nothing to add.

## Sources

- `notes/experiments/which_game_is_good_enough.py`: `cost` (line 46), the sea's order (line 98),
  the game rows (lines 105-109), `agreement`, `order`. Every number above comes from an inline
  copy that imports the module and changes the cost on the game side only.
- Note 005 for the gate, the stop rule and its "one cost" caveat; 010 for the reweighting it did and
  the level question; 011 for the first thing the gate cannot see; 001 and 003 for the tap reasons
  and the Picture gate; 007 and 009 for legibility.
- Not checked: no paper on objective mis-specification was read, and nothing here is from a boat. The
  weights 8.0 and 4.0 are mine, picked to be far from 1.0.
