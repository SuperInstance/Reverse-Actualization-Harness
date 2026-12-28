# 032: The sweep finds the quotations, not the owners

*2026-12-28. From running the sweep 021 asked for and deliberately left unrun, on this repository's thirty-one notes.*

[021](021-the-sweep-that-finds-two-owners.md) says the first thing this collection cannot tell is which things it says
more than once, and gives four steps: write every asserting sentence on one line, normalize away formatting,
references, dates and authorship, sort, count duplicates. It states that the repository has 399 fact statements across
twenty notes, and says the sweep was not run before writing. Nobody has run it since. I ran it.

## The sweep, as written, finds nothing

A sentence here is four or more words, with table rows and links dropped, lowercased and stripped of punctuation -
021's steps read as literally as I could take them.

**1,603 lines across 31 notes**, not 399 across 20, and the eleven extra notes do not account for it: about 52 a note
now against about 20 then. The number cannot be reproduced because nothing in 021 defines a fact statement.

Sorted, the duplicates are seven, and every one is furniture: *what did not work* (12), *why it belongs here* (11),
*the story to remember* (8), *what it seems to say* (2), *nothing here is from a boat* (2), *what follows for the
harness* (2), *it is written and tested, and waits for its repository* (2).

So 021's smallest test - find at least three facts stated in two or more notes, neither calling itself a copy - fails
as a method. The facts are there; 019 found seven gate statements by reading. The sweep cannot see them, because no
two notes state the gate in the same words.

## What it does find is the safe kind

Loosening the match to five-word phrases gives 191 phrases that appear in more than one note, and the ones with
content are quotations that name their source. The stop rule's clause, *only while it still changes who wins*, is
stated verbatim in 005, 010, 011 and 012, and each of the three later notes quotes 005 with a reference. Four owners,
and the least dangerous kind, because a quotation carries its source with it.

The dangerous kind is the sentence that claims to be the rule. *The stop rule would read...* appears in 010, 019 and
020, with three different continuations, sharing no five words with each other. A text sweep sorts by wording;
ownership is claimed by wording, and every claimant words it differently.

That inverts what 021 predicted. It expected duplicates that are unmarked, unlinked and uncompared. The duplicates a
machine can find here are marked and linked. The ones nobody marked are the ones it cannot find.

## A fact key does find them

The cheap key is the number. 014 and 015 both say *seven state facts a minute* and neither names the seven; 015 says
its counts "match 014's line totals". The arithmetic checks - 7 x 600 + 30 = 4,230 and 600 + 30 + 600 = 1,230 - and
the premise is owned by nobody. 015's agreement with 014 is a copy in 020's sense: computed from the same choice, so
no failure of one can make the other differ.

019 says the log's field list "is stated three times". It is stated four times, and the fourth disagrees.

| Where | The fields |
|---|---|
| 003 | one clock, then six: heading, rate of turn, rudder angle, speed, position, autopilot mode; the tap an event |
| 011 | eight rows, with `override reason` a field of its own and the clock a row |
| 013 | five: position, heading, heading error, rudder command, wave state |
| 014, 015 | "seven state facts", unnamed |

013's list has two fields no other note has (heading error, wave state) and lacks three that 003 has (speed, rate of
turn, autopilot mode). So the seven cannot be 003's six plus heading error without orphaning wave state, and 013's
*rudder command* is not 003's *rudder angle* - 011 already asked whether that is commanded, at the stock, or at the
blade. That is a disagreement about one fact, in four places, with nothing checking it, found on paper in an
afternoon. 019's census being off by one is the same failure, in the note that names it.

## What did not work

- **Comparing 399 with 1,603 as if one were wrong.** Neither is defined. The honest statement is that 021's number has
  no derivation and mine is one reading of its own four steps.
- **Loose matching.** Five-word phrases return the notes' shared vocabulary - *in the game and aboard*, *a well-formed
  artifact read as complete* - along with the quotes, and still miss every restatement.
- **Looking for the seven.** No note names them, and 014's and 015's tables do not need them named, which is exactly
  why nobody noticed.
- **Blaming 013.** It was describing a log line to make a point about shapes, not claiming the schema. The accident is
  that four notes describe one artifact in prose and none owns it.

## Why it belongs here

This repository's argument is that an artifact which looks finished is the dangerous one. Its own notes have the same
property: a count - *seven state facts*, *399 fact statements* - reads as a fact and is checked by nothing, and the
note that counted the owners of the schema miscounted. The rule 019 imported, that a fact is stated once where the
decision lives and every other place checks against it or names it, has been applied to the gate and to the schema by
argument and never by enumeration. This is the enumeration, and its first result is that the tool 021 specified cannot
do it.

## Smallest test

Take the four field lists above and try to write the seven. If one consistent set of seven exists that contains 013's
heading error and wave state and 003's six fields, this note's disagreement is a naming difference and this note is
wrong. If none exists, this repository has two schemas, and 014's and 015's line counts describe a log nobody has
specified.

## Sources

- The sweep: a throwaway Python script over `notes/001` to `notes/031`, kept out of the repository because this
  visit adds two files. Every count above comes from it.
- Notes 021 (the four steps, the 399, the unrun sweep), 019 (the seven gate statements, "stated three times"), 020
  (copy against witness), 014 and 015 (the seven, the totals, "these counts are mine"), 003, 011 and 013 (the field
  lists).
- `/home/proart/projects/plato-engine/PR-REVIEW-2026-12-24.md`, read for the rule and for the two findings 019 and
  020 did not transfer: five divergences between a stand-in and the core, each with one test, and a pin whose
  guarantee a squash merge would have broken. The review itself corrects the stronger claim that a squash would have
  made the pin unresolvable.
- Not checked: `INNOVATION-THINK-2026-12-24.md`, which I did not open. No boat, and no experiment on a real log.
