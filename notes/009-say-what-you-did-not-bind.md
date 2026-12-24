# 009: Say what you did not bind

*2026-12-24. After a week making a receipt chain a stranger could check, and
watching it lie.*

There is a hole in "imagine first, lazy detailing", and it is the same hole we
found in the receipt chains.

The axiom says detail is pulled into existence only when a boundary demands it.
That is the right instinct and it is half a discipline: the parts you did **not**
bind are not in the picture, so the picture looks finished. A reader cannot tell
the difference between "the boat held 3.2 degrees in that swell" and "we never
modelled the swell". We measured what happens when a reader meets a chain that
only carries its good news: a decision model given the honest rows **over-claimed
30% of the time**, at confidence 0.55, and every single over-claim landed on a
question whose true answer was *partial*. Not one of them was a failure of care.
It was the reading of an artifact that looked complete.

So: **the picture carries a gap list, and the gap list is an output.**

## Three things that came out of the receipt work

**1. Derive the gaps from the same reports the picture is built from.** We made
the blind-spot rows a first-class output of the sweep, derived from the sweep own
coverage and range reports. A producer cannot drop them by forgetting, because
forgetting is not how they go missing: they go missing when somebody writes the
row list by hand. The same is true of a simulation. If the gap list is written
by hand it goes stale the week the picture changes; if it falls out of the
reports, it cannot.

**2. Two verdicts, never one.** Our chain verifier answers two questions
separately: is the artifact internally coherent, and does it say what the world
says. A simulation can be perfectly coherent and wrong. Any harness that reports
one number for "is this simulation good" has hidden one of them.

**3. The checker writes its own record, never into the thing it checks.** Our
verification rows go into a separate chain, the chain being audited is
byte-for-byte unchanged afterwards, and that property is a test rather than a
promise. The same shape belongs here: running the harness against the field must
not be able to change the harness.

## What did not work

- **A human-authored checklist of what is not modelled.** It reads well and goes
  stale, because it is not derived from the same evidence the picture is.
- **Asking the reader to be careful.** The over-claim was not carelessness; it
  was a well-formed artifact read as complete. Caution is not a property you can
  ask for.
- **A per-claim confidence field.** Confidence about a sentence is the wrong axis.
  The uncertainty in this domain lives in the *gap*, not in the wording.
- **A separate gap document.** It becomes a second thing to keep in sync, and
  sync is where the lies were coming from in the first place.

## Why it belongs here

The harness says the last mile is compiled output. This says the same thing about
the *front* of the pipeline: the boundary list is the primary artifact, because
it is what tells you what to bind next, and its absence is exactly what makes a
simulation look finished. A sim that ships without its gaps has shipped a claim
it cannot support.

There is a second reason, and it is about the humans. The README wants every
moment a person takes the wheel logged. But a person taking over a simulation
needs to know what the machine was *sure* about and what it merely guessed -
otherwise the override is a guess about a guess. The gap list is what makes a
handover legible.

## Smallest test

Take the autopilot demo from [003](003-smallest-autopilot.md). Delete its gap
list. Ask a decision model what the boat does when the fog bank rolls in.

If it answers confidently, the gap list is load-bearing and the harness needs it.
If it hedges anyway, the gap list was decoration and we can put it down.

## Sources

- The join research, `SuperInstance/zword-research`:
  `docs/strategy/36-false-complete-challenge.md` (the over-claim measurement and
  the two readers), `docs/strategy/37-format-layer-and-blind-spot-receipt.md`
  (the blind-spot row as a derived output), `docs/strategy/39-chain-graph.md`
  (the index over the rows, and the rule that an audit writes its own row).
- The layer itself, `SuperInstance/zword-receipts`: the blind-spot rows come out
  of the sweep own coverage and range reports, and the verifier returns
  `chain_ok` and `signature_ok` separately.