# 031: The second pair of eyes

*2026-12-26. After reading all our published crates, and repairing about 200 of them.*

## What we did

One helper read a crate and wrote down its faults. Another repaired them, with tests that failed before. The checks were green. Then a third, who had seen neither, was told: *find what they missed.*

In 47 of 221 repairs the third one changed something. A few of those were only a sentence, or a conflict with somebody else's work. Most were real:

- A control library could still call a system **stable when it stands exactly on the edge**.
- A meter that had refused an impossible step still **sent zero to the motor**, though its page said that the last value stays.
- A reader of code changes **skipped a line** if it began with `++`.
- A repaired measure gave 0.00000025 where the answer is **a million**.
- A test compared the new code with an "old way" that was itself wrong, and so **proved the fault right**.

Every one of these had green checks.

## Why

**The one who repairs tests what he repaired.** He has the fault in his head, and writes the test that would have caught *that*. The next fault, one step beside it, is where he is not looking.

So a green check says: *the things we thought of are fine.* It does not say how much we thought of.

## What helped

- **Fresh eyes, with nothing to defend.** Told to find something, not to approve.
- **A judge from outside.** SciPy, a published table, another program that reads the same file. A check written by the same hand shares its blind spot.
- **The edge of the edge.** Not only NaN and empty, but *exactly half*, *exactly equal*, *one more than fits*, *very lopsided*.
- **Asking twice.** A second repair of the same place is not a shame. Five of the crates needed one.

## Beside it: a name that knew

One crate was called *dodecet-encoder*. A dodecet is twelve bits. It had fifty reports, big words, and no use that anyone could name. All its pieces were there: twelve bits, a hexagon, six chambers, three numbers that add up to zero.

Then we asked what *in the world* is twelve bits wide, goes round, and has six chambers. It is a motor. The sensor on its shaft sends twelve bits, and its three currents live in a hexagon. The name had said it all along: an encoder.

**So:** before throwing away an odd thing, ask *what is already shaped like this?* Sometimes the use is older than the idea.
