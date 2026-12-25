# 022: Keep it exactly, drop it, or wait for a push

*2026-12-24. From the six papers in [plato-papers, `series/`](https://github.com/SuperInstance/plato-papers/tree/feature/paper-series/series). Follows [018](018-time-is-the-steady-thrust.md).*

Anything we record can be split into a *move* and a *remainder*: which room and where in it, how large and what shape, how far down and what is there. The papers come to one rule about the move:

| If | Then | Example |
|---|---|---|
| nothing depends on it | drop it, by a rule, so that equal things look equal | the scale of a neuron |
| something depends on it | store it once, exactly | the room of an attitude, the address of a place |
| it is hidden | do not guess. Write in units of what you can see, and wait | how large the other boat is |

## The proof of concept

A boat's log in 11 bytes a second: attitude, direction of another boat, and its distance *in lengths of itself*. No metres anywhere. In three simulated worlds, 1, 3 and 10 times the size, the three logs are the same byte for byte on a steady course. Two seconds after our engine pushes, all three differ, and a minute later the length of the other boat can be read from the log: 11.99, 35.9 and 119 m, where the truth is 12, 36 and 120.

**The metres then apply backwards.** Everything before the push was written in the other boat's lengths, so one manoeuvre gives scale to the whole recording.

## What follows for the harness

- **Log ratios now, with our own thrust and turns beside them.** The scale can be worked out afterwards, but only if our own push was recorded. That column is the one not to lose.
- **Two recordings can be compared by their bytes.** If the canonical forms are equal, the encounters were the same up to scale, as finely as the log can tell.
- **A short push is worth nothing.** Five seconds of gentle thrust gave a boat of negative length. Twenty gave 5 percent, sixty gave 1.
- **See the size too, or turn.** With bearings alone there is, for each encounter, one steady thrust that teaches nothing, and it is exactly the one that would bring the two boats together. With apparent size as well, any push will do.

## What did not work

- The first layout of the attitude in this log was worse than the plain code everyone uses, because it stored a fact three times. A good lattice laid out carelessly loses.
- The second layout could not hold one rotation in 150,000, and our test missed it, because it never went through the bytes. *Test what is written, not what was meant.*
- The rooms have the smaller *worst* error and the larger *average*. If the average is what matters, use the plain code.
- All of this is simulated, without noise in the log. A real camera and a boat that turns come next. **It is not a lookout.**
