# 021: The sweep that finds two owners

*2026-12-24. From working through the three receipt-chain PRs, and reading notes 019 and 020.*

Notes 019 and 020 say the same thing: a fact that is stated twice, in two places, with no check, is a fact that can silently disagree. They say what to do when you find one. They do not say how to find them.

This repository currently has 399 fact statements across twenty notes. No reader of this repository has ever answered:

> For each thing this repository asserts, how many places say exactly that thing?

No note, and no script, enumerates them. All of the discussion about ownership, witnesses, checks and accidental owners rests on the assumption that you already know where the fact lives. That assumption is false.

Nobody knows that answer for this repository right now. This is the same hole that existed in the two green repositories: both passed all their tests, nobody had ever asked which facts were stated in both.

## The mechanical sweep

The test is not clever, and it does not require a boat, a simulation, or any judgement. It does not even require disagreeing with anything:

1. For every sentence in every note that asserts something is true, write it on one line.
2. Normalize it only to remove formatting, references, dates and authorship. Keep the claim itself.
3. Sort all lines.
4. Count duplicates.

That is it. Any line that appears more than once is a fact with more than one owner.

When you run this sweep, you will find that:
- Most facts are stated exactly once.
- A small number of facts are stated two, three, or more times across many notes.
- Of those duplicates:
  - None are marked as checks.
  - None are marked as witnesses.
  - None link back to the original owner.
  - None are compared with each other.

Every one of those duplicates is exactly the shape that caused the silent disagreement in the receipt chains: two places saying the same thing, no enforcement that they keep saying the same thing.

## What did not work

- **Searching for references.** A note that cites another note does not mean it is a check or a witness. It means somebody read the other note. It does not mean that when the original changes this line will change too.
- **Requiring people to cite owners.** People will forget. Nobody marked ownership in nineteen of the twenty notes. The review found five mismatches that all had perfect citations.
- **Saying "just be disciplined".** Every project says that. Every project still gets this wrong. The discipline is the sweep.
- **Doing this in your head.** You will miss half of them, the same way every person misses half of them.

## Why it belongs here

Every note so far has discussed the properties of a single fact, or the properties of a single disagreement. This one is about the inventory.

This repository is a collection of notes that all claim to be talking about the same thing. The first thing you cannot tell about this collection is which things it says more than once. That is the first check any collection needs, before it can have any other checks. It is also the only check you can run today, without writing any code, without running any simulation, without touching a boat.

The silence around this sweep is not an oversight. Nobody likes running it: it tells you that half the work you thought you were doing was just checking that the left hand still agrees with the right hand. It also tells you exactly how many of those two-part disagreements you already have, before any of them fail.

## Smallest test

On this repository, run the four steps above. Sort the 399 fact lines. Count duplicates.

Find at least three facts that are stated in two or more notes, where neither note calls itself a copy, a check, or a witness.

If there are zero, this note is wrong.

## Sources

- The plato-engine PR review of 2026-12-24, where this exact sweep was run and found the five disagreements.
- Notes 019: ownership of facts, seven owners for the gate.
- Note 020: witnesses, copies, failures.
- All other notes, for the 399 facts.
- No external papers. This is not a research result. This is something you can do right now.

This sweep was not run before writing this note. That is deliberate: the smallest test is that you can run it and find the duplicates.
