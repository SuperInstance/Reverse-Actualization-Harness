# 013: One fact per line, and the questions it buys

*2026-12-24. From a week spent answering the question "what is one line of a receipt chain",
and finding out that the smaller answer was the less answerable one.*

Every artifact in this repository eventually faces the same question: **what is one line of
this?** A minute of the log, a row of the table, a line of the picture. It sounds like a
formatting decision and it is not: it decides which questions a reader can answer cheaply
and which ones cost a walk through everything.

We had to answer that question for something that is not a boat - a receipt chain - and the
answer was measured rather than argued, so I am bringing it here.

## The measurement, somewhere else

The join work builds an index over a chain of receipts: 14 receipts that a sweep wrote, each
one saying several things at once (the run observed this function, the function calls that
one, the function produced two artifacts, the run did not see these bytes). The question was
what one line of the index is. Four shapes were built over the same chain and scored by the
questions a reader actually asks - what does the run say about 0x1bc, what does 0x1bc call,
which artifacts does it relate to, which bytes were not covered, what is the evidence, which
functions came out complete, what is related to it at all.

| shape | one line is | size | questions answered by a hop |
|---|---|---|---|
| A | one asserted fact, each naming the receipt behind it | 44 nodes, 48 edges | **8 of 8** |
| B | one receipt, the rest as properties | 15 nodes, 14 edges | 3 of 8 |

Shape B is less than half the size. Shape A answers every question from the lines touching
the thing the question names; shape B needs to read the whole index to answer half of them,
because the facts are inside a property instead of being lines of their own.

**The smaller artifact was the less answerable one.** That is the whole finding, and it is
not obvious in advance: the rule we were following asked for an addressable graph, and both
shapes satisfy it. The rule did not choose. The *questions* chose, and only by measurement -
we did not know which shape would win until we counted the edges a reader has to touch.

## What it says about a log

The log 003 describes is the harness's own receipt: a record of what the boat did, meant to be
read by someone deciding whether to trust it. It carries a line per minute with the
position, the heading, the heading error, the rudder command, the wave state. Those are
several facts in one line - and if a reader asks *"when did the boat first leave the course?"*
or *"was the skipper's hand early?"*, the answer is a walk through the log, because the line
that answers it is not a line that says it.

Shape A is what that looks like when a record is split at the fact: each observation becomes
its own line, named by a stable id, and the lines that came from the same minute stay joined
by that id. The log gets bigger. The questions get cheaper.

There is a second thing in the measurement that belongs to this repository. In shape A, every
line names the receipt behind it - the evidence. A reader who doubts a line can go and read
the receipt that backs it. That is the same move 001 made with the tap, and the same one 009
made with the gap list: the record says what it is standing on.

And a third: the rows that named nothing stable were **listed**, not quietly given an id.
A row whose subject is a label rather than an identifier is reported as unaddressed. A
simulation that produces a log line naming no observation - no boat, no time, no state - is
in the same position, and the honest thing to do with it is say so.

## What did not work

- **Arguing the shape.** We argued about it for a while before measuring. The argument went
  for the smaller shape, every time: it is a smaller file, and smaller is easier to keep in
  sync. Measuring was what turned that around.
- **Bytes as the tie-break.** The two shapes differ by less than 2x in size and by more in
  what a reader has to read. If the cost of an answer is not in the file size, the file size
  is not the argument.
- **A cost model that averaged.** Averaging the eight questions hides the thing that
  matters: in shape B, the questions a reader asks most often are the ones that got
  expensive. The median cost said "nearly the same"; the question-by-question count said
  "half of them are a scan".

## Why it belongs here

The harness's README ends at a bound game, and every note so far has been about what the
game must not hide: the gaps (009), the frames (011), the faults in the pilot's eyes (010),
the objective the formula stands in for (012). This is a note about the *shape of the record
those things would be read from*, and it is the first one that says: the reader's cost is
the thing to design for, and it is measurable.

A log is not a transcript. It is a set of claims, and someone will query it.

## Smallest test

Take the log 003 produces. Write a second log schema in which each line carries exactly one
fact, and every line names the observation it came from (the minute, the run, the boat) by a
stable id. Then ask the log the six questions a reader would actually ask of it:

1. when did the boat first leave the course by more than a degree?
2. how long was the boat under manual control?
3. what was the worst heading error, and when?
4. did the heading error get worse before the skipper took over?
5. which minutes does the log not cover?
6. what is the evidence for the worst minute?

Count the lines each schema has to read to answer each question, and say which schema
answers more of them by reading a handful of lines. The schema with more lines can win - if
it answers the questions a reader asks by reading a few lines. If it cannot, the log is a
transcript and not a record.

## Sources

- The join research, `SuperInstance/zword-research`: `docs/strategy/39-chain-graph.md`
  (the four shapes, the eight questions, the counts, and the rule that did not choose),
  and `docs/strategy/37-format-layer-and-blind-spot-receipt.md` (the blind-spot row as
  a derived output).
- The layer itself, `SuperInstance/zword-receipts` 0.3.0: `spec/graph.md` is the byte
  contract, `vectors/graph.json` is the index of the published chain, and
  `conformance/verify_graph.py` is an independent reader that reproduces it - a second
  implementation in another language, which is the only honest way to check that a shape is
  a contract and not a habit.
- Not checked: no boat, and no experiment on a real log schema. The counts are from the
  receipt chain, not from a simulator; the transfer is the claim, and the smallest test above
  is where it gets tested.
