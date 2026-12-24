# 014: One fact per line is the index, not the log

*2026-12-24. From re-reading 013's transfer to the boat, and running its own six questions on a
log that also has to survive a crash.*

[013](013-one-fact-per-line.md) measured four shapes of an index over a chain of receipts and found
the smallest shape the least answerable. It then transferred the finding to the log 003 describes:
split the line at the fact, and the questions get cheaper. I think the transfer is the weak part,
and the measurement says why.

## What was measured, and on what

An index over a chain. In shape A every line names the receipt behind it, so the receipts did not go
away - they became the thing the facts hang from, and the 44 nodes are facts *plus* the record they
came from. That artifact is built after the chain exists, by a reader who can see all of it, from a
sweep that has already finished. The boat's writer is none of those: it writes while the ram is
moving, it does not know the questions, and it can lose power in the middle of a line.

## The coarse log line is already split at the fact

013's shape B was expensive because the facts sat *inside a property* of a node whose subject was
something else. A minute of the boat's log is not that. Its subject is the minute, and every fact
about that minute is a column of it: one read, all seven facts. The address was always (minute,
field). What splitting adds is addressability for facts whose subject is *not* a minute - every tap,
every minute the rudder went past twenty degrees, every minute with no close. That is an index, and
an index is a second artifact, built later, when the questions are known.

## The measurement, on 013's own questions

A synthetic crossing: 600 minutes, seven state facts a minute, 30 taps, one minute planted off
course. **Coarse** is one line a minute, all facts, terminated. **Fine** is one line a fact, each
naming its minute. **Hybrid** is the state line, event lines of their own, one close marker a
minute. Lines read, with no index built in advance - a reader answering from the file as written:

| question | coarse | fine | hybrid |
|---|---:|---:|---:|
| 1 when did she first leave the course by more than a degree | 201 | 1418 | 413 |
| 2 how long was she under manual control | 600 | 4230 | 1230 |
| 3 what was the worst heading error, and when | 600 | 4230 | 1230 |
| 4 did the error grow before the hand | 600 | 4230 | 1230 |
| 5 which minutes does the log not cover | 600 | 4230 | 1230 |
| 6 the evidence for the worst minute, once you know which | 1 | 7 | 2 |
| 7 (010) course over ground against the compass, 60 steady minutes | 60 | 425 | 125 |
| 8 (012) the minute before each of 30 taps, once the taps are listed | 60 | 60 | 60 |

The fine shape is never cheaper. It is seven times dearer on every question that looks at more than
one minute, and the only row where it ties is the one where the reader already holds an index of
taps. **One fact per line is cheap once you have an index, and 013 measured the index.** Nor is
size the argument: 94, 107 and 96 bytes a minute. What grows is the lines a scan has to walk.

## What a split costs in honesty

Presence-coded and absence-coded facts mean different things when they are missing, and nothing in
a fact-line says which it is. A missing heading line means *not recorded*; a missing tap line means
*nobody took the wheel*. In a coarse line they are both inside a line that is either there or not.

So I cut each stream at 20,000 random byte offsets, as a logger losing power does, and asked a naive
reader whether anybody took the wheel in the damaged minute.

| shape | damaged minutes the record does not mark | false "no tap" |
|---|---:|---:|
| coarse | 0 - the minute is simply absent from a dense run of ids | 0 of 1085 |
| fine | 15565 of 18667 (83%) | 903 of 1043 (87%) |
| hybrid, with a close marker | 0 - the close is missing | 0 of 1198 |

This is [006](006-from-mending-the-fleet.md)'s "a receipt proves nothing was changed, not that
everything was written", one axis over, and it lands on the failure
[009](009-say-what-you-did-not-bind.md) measured: a well-formed artifact read as complete. A split
does not create the hole. It makes the hole look like an answer.

## What I would do instead

Split the **events**, keep the **states**, close every minute. States stay as columns of one line a
minute: they are presence-coded, they are what the sea and the skipper both experienced, and a
truncated line is a gap in a dense run of ids. Events - the tap and its reason, a mode change, a
producer change - get lines of their own, because they are the facts a reader asks about by subject
and the only ones whose absence reads as a claim. One close marker a minute says how many facts the
minute was supposed to write: it costs one line, it is the coverage report 009 wants derived rather
than authored, and it turns a hole back into a hole.

## What the other notes would need, and would not get

009's gap list falls out of the close markers. 011's frames do not split: a frame is a property of
the producer, so one-fact-per-line either repeats it on every line or joins back to a header - and
011 already put it in a header a producer cannot forget. A compass swapped mid-minute gives one
minute two producers, so the minute id has to carry the producer epoch. 010's second opinion
(course over ground against the compass) and 012's tap-minute comparison are both joins over an
interval, so they are scans in every shape, and no shape of the record fixes 012's censoring.

## What did not work

- **Arguing the fine shape is smaller.** It is not, in bytes. The argument has to be about lines
  read, and there it loses.
- **Counting only the point questions.** With an index in hand the fine shape ties, and the table
  would have read like agreement with 013. The scan rows decide it.
- **Ordering the events first.** Writing the tap before the states moves the false answer from "no
  tap" to "the heading is missing", which a reader handles as unknown. It is not enough: nothing
  says the minute is short, and 009's reader over-claims on partial rows anyway.

## Why it belongs here

The README's flywheel reads the log three ways - replay it, fit the model to it, study the moments a
person intervened - and all three are interval questions over a file written by a machine that was
busy. A record designed for hops serves a reader who already knows what to ask, and this harness
does not know yet: 005, 010, 011 and 012 each found a question nobody had asked of the same log.

013 is right that the reader's cost is the thing to design for and that it is measurable. This says
the cost has two parts, and the part that decides it is not the shape of the line: it is whether the
reader has an index, and whether a missing line can be told from a missing fact.

## Smallest test

Write the log 003 produces three ways - one line a minute, one line a fact, and the hybrid above -
and with no index built in advance answer 013's six questions and 010's and 012's two, counting
lines read. Predict: the fine shape is never cheaper and about seven times dearer on every question
spanning more than one minute. Then cut each stream at 200 random byte offsets and ask whether
anybody took the wheel in the damaged minute. Predict: the fine shape says "no" on most cuts that
land on a tap minute, and the other two never do. If the fine shape ties on the scans, or produces
no false answer under a crash, 013's transfer holds and this note is wrong.

## Sources

- Notes 013 (the shapes, the questions, the transfer), 003 (the log's fields), 006 (the missing
  line), 009 (the reader that over-claims on a partial row), 010 and 012 (the two added questions),
  011 (the frame as a property of the producer).
- Every number comes from a throwaway script on a synthetic crossing - 600 minutes, seven state
  facts a minute, 30 taps, one minute planted 1.4 degrees off. The boat, the tap positions, the
  byte lengths and the crash model are mine. Nothing here is from a boat. The script is not in the
  repository, because I had two files to add, so these figures cannot be re-run from here; the
  construction above is the whole of it.
- Not checked: 013's source documents in `SuperInstance/zword-research`, so I took its counts as
  reported and argued only with the transfer. No paper on log formats or crash consistency was read.
