# 008: Find the smaller shape

*2026-12-24. After a day of timing the fleet's slowest arithmetic.*

Five pieces of code got between two and nine hundred times faster, and not one answer changed.
None of it came from faster code for the same steps. Each time, the problem was a smaller shape
than the one the code was drawn around.

| Where | It was drawn as | It really is | Before | After |
|---|---|---|---|---|
| quilt, loading 8,000 cells | every name against every formula | a walk down a tree of letters | 17.9 s | 21 ms |
| ternary-types, 512 x 512 product | 134 million trits | 2 million words of 64 | 1459 ms | 3 ms |
| constraint-theory-core, nearest point | a search in a plane | a search along a circle | 203 ns | 62 ns |
| the same, any density | a table of every point | the two fractions beside a number | 6.1 s to build | nothing to build |
| tensor-spline, bspline training step | a 1024 x 1024 matrix | a thin row part times a thin column part | 79.7 ms | 0.2 ms |

Timed on one shared two-core machine. Yours will differ; the shapes will not.

## Four questions that found them

1. **Double it. What happens to the time?** Twice is fine. Four times means something is
   compared with everything. This one question found the worst of them in a minute.
2. **How many numbers does the answer depend on?** A point on a circle has one, not two.
3. **Does it split?** If a grid is a row part times a column part, never build the grid.
4. **Must it be tidied at every step?** Taking a remainder once at the end is the same sum.

## What did not work

- The spline's default basis, inverse distance, does not split. It got 1.8 times faster and no
  more. It could be *approximated* by about 35 pieces that do split, but for 16 control points
  that is more work than doing it directly.
- Bigger lookup tables for the ternary product: four rows at a time was best, and five was no
  better until the matrices were enormous.
- The table-free snap is slower per lookup than the table (about 500 ns against 62). It wins
  when you want a fine grid, little memory, or the whole numbers themselves.

## Why it belongs here

A harness that works backwards from a picture needs to know what each part *costs* as it
grows, not only whether it works. A demo with twenty cells is fast in any shape. So "real",
in the sense of [007](007-label-the-picture.md), should come with a size: *real at twenty*,
*real at twenty thousand*.

The old code was the best tool in the shop, too. Being slow and plainly right made it the
referee for the new code: millions of random cases, side by side, any difference a failure.
Keep the slow version. Keep it in the tests.

## Smallest test

Give the harness one more column: run each part at size n and 2n, and write down the ratio.
Flag anything above three. No cleverness needed; it would have caught all of these.

## Sources

- Boothby and Bradshaw, [Bitslicing and the Method of Four Russians Over Larger Finite
  Fields](https://arxiv.org/abs/0901.1413), 2009, for the ternary product.
- The work itself: [quilt #52](https://github.com/SuperInstance/quilt/pull/52),
  [ternary-types #4](https://github.com/SuperInstance/ternary-types/pull/4),
  [constraint-theory-core #8](https://github.com/SuperInstance/constraint-theory-core/pull/8),
  [tensor-spline #2](https://github.com/SuperInstance/tensor-spline/pull/2),
  [silo-core #2](https://github.com/SuperInstance/silo-core/pull/2).
