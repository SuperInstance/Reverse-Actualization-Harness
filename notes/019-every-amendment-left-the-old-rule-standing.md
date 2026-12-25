# 019: Every amendment left the old rule standing

*2026-12-24. From reading the gate in every note that states one, after a review elsewhere found two
green repositories disagreeing about a fact neither of them could see.*

The lesson from that review is short: **a fact is stated once, where the decision lives, and every
other place either checks against it or names it.** This repository's central fact is its gate -
*when has a simulation been bound enough?* - and it has been stated in seven notes. Each one amended
the one before it and left the old text standing.

## The gate, as it currently exists

| Where | What the gate says | What it added |
|---|---|---|
| 001 | good enough when it would have made the same decision the water made | the question |
| 003 | beats "keeps turning as she is" on unseen days, and ranks two known settings the way the sea did | the first numbers |
| 005 | ranks two settings we have both tried as the water did, and more detail no longer changes the order | the stop rule |
| 010 | ...while it changes who wins, **or while it changes what the winner pays** | a level beside the order |
| 011 | **bind what is free, and bind whatever the gate's own metric cannot see** | two exceptions |
| 012 | the stop rule will never pull the objective in | a clause with no rule behind it |
| 015 | coverage needs a witness outside the writer | a clause about the record, not the game |

Read 005 alone - and 005 is the one a newcomer reads, because it is the one with an experiment and a
script - and you get a rule that 010, 011, 012 and 015 each showed to be insufficient, in four
different directions. Nothing in the repository says so. Each amendment is written as the whole rule
("So the stop rule would read...", "Two exceptions are needed"), and each note's own table reads as
complete, which is exactly the artifact 009 measured being read as finished.

## The notes' own licence does not cover this

`notes/README.md` says the notes may disagree with the README and with each other, and that nothing
here is a decision. That covers *disagreement*. It does not cover *ownership*: a note that says "the
stop rule would read..." is not disagreeing with 005, it is claiming to be where the rule lives.
Seven notes have made that claim, so the rule has seven owners, and an eighth can contradict any one
of them without contradicting the rule.

## The same shape, in the schema

The log's field list is stated three times and never compared. 003 lists one clock and six fields,
with the tap and its reason as an event. 011's table has eight rows, with `override reason` as a
field of its own. 014 and 015 build a synthetic crossing with "seven state facts a minute" and never
name the seven, and 014 puts a mode change among the events. So `autopilot mode` is a state column
in 003 and 011 and an event line in 014, and the seven cannot be checked against 003's six because
nobody wrote them down. The README promises field data lands in "the exact same schema the simulator
uses". There is no schema, only three descriptions of one.

## Telling a deliberate second owner from an accidental one

015 asked for a second recorder - a chartplotter's track, a heartbeat - because the writer's silence
would otherwise read as a claim: a lost tail looks like a calm passage. That second owner is worth
having. The gate's seven are not. The difference is cheap to test, and it is 017's shuffle test one
axis over:

**Delete one owner and ask the question again.** If the answer is unchanged, that owner was a copy.
If the question becomes unanswerable, it was a witness.

Delete 005's sentence and the stop rule still exists, in four other notes. Delete 015's second
recorder and "which minutes are missing" has no answer at all. The first is a fact stated seven
times; the second is a fact that needs two owners because the first one is allowed to be silent.

## What should own it

Not a `gate.md`. 009 and 011 both found that a separate document goes stale, and a document that
restates seven notes is an eighth owner. The gate is a decision about a run, so it belongs to the
run: the bound game should emit one row per clause - the order, what the winner pays, whether the
frames were mixed, whether the cost weights were varied, which minutes a second recorder covers - and
a clause with no row is an unchecked row. That is 009's derived gap list, applied to the rule instead
of to the model. The log stays a witness: it says what the boat did, and the gate's rows are computed
beside it, never read out of it.

## What did not work

- **Counting what a gate cannot see.** 012 already counted three notes that found such a thing.
  Counting more does not find the shape; the shape is that each amendment was written as the whole
  rule and the previous text was left in place.
- **Giving 005 the gate.** I drafted "005 should own it and the rest should cite it." Backwards:
  005's version is the one four later notes showed to be wrong.
- **Making the schema the corpus.** I wanted the field list to be this repository's stated-once
  artifact. It cannot be yet - three notes describe it, none owns it, and a corpus whose cases are
  three prose lists is a document that will go stale.

## Why it belongs here

This repository argues about what a simulation is allowed to claim. The gate is the one claim it
makes about itself, and it is currently made in seven places with no check between them - the failure
009 measured on a well-formed artifact read as complete, now sitting on the rule that decides when
the artifact is complete.

## Smallest test

1. For each of the seven rows above, name the artifact that checks it today. Predict: 005's script
   checks one clause, the order, and the other six have nothing behind them. If any of 010's, 011's,
   012's or 015's clauses can be computed from what the repository already has, this note is wrong
   about the count.
2. Have 005's script print one row per clause: the order, the favourite's cost, the order with the
   frames mixed, the order with the cost weights changed, the minutes a second recorder covers. If a
   clause cannot be turned into a row, it is an opinion and not a gate. Predict that at least one of
   the six cannot, and that the one which cannot is 012's objective.
3. Write out the field list from 003, 011 and 014 side by side. If they agree, the second section is
   wrong.

## Sources

- Notes 001, 003, 005, 010, 011, 012 and 015 for the gate sentences; 009 and 011 for why a separate
  document is the wrong owner; 014 and 015 for the seven unnamed state facts; 017 for the shuffle
  test; the top-level README for the schema promise.
- `notes/experiments/which_game_is_good_enough.py`: `cost` and the `truth` line are the only gate
  machinery in the repository. Every number in this note is a quotation, not a measurement.
- `/home/proart/projects/plato-engine/PR-REVIEW-2026-12-24.md` and
  `INNOVATION-THINK-2026-12-24.md`, for the rule and for the two findings I did not transfer: the
  pin nobody checked, and the five divergences between a stand-in and the thing it stood for.
- Not checked: no boat, no run of 005's script, and no paper on who should own a requirement. That no
  artifact checks six of the seven clauses is from reading the notes and the script.
