# 024: Write the law again as if nothing came before

*2026-12-24. From making the [golden module](https://github.com/SuperInstance/constraint-theory-core/pull/10) of constraint-theory-core fast (a pull request, not merged when this was written). The proof is in [paper 2](https://github.com/SuperInstance/plato-papers/pull/6), section 6.*

## The story to remember

A cell's address was found by cutting a triangle in four, 26 times, each cut waiting for the one before. We had proved things about that loop and tuned nothing. Then we asked what one digit knows. It depends on three bits, at its own place, and on whether the triangle is upside down, which is the memory of all earlier cuts. **Upside down turns all three bits round, and the digit only asks which bit differs from the other two.** So the memory cancels. There is no loop: two exclusive ors, and 2,030 nanoseconds became 74.

**So:** before making a loop faster, ask what it carries from one step to the next, and whether the answer ever looks at it.

## Fast and exact are two jobs

The quick way uses floating point, which is sometimes wrong. It knows how wrong it can be, and says "not sure" near an edge. Then the slow, exact loop decides. Out of 20 million random directions 111 were passed on.

- **Keep the slow one.** It is the definition. The quick one may agree or be silent, nothing else.
- **Test where the quick one is weak.** Random directions would never have found a mistake at the edges. The tests put them there on purpose, and fail if too few are passed on.
- **Say who pays.** A direction exactly on an edge now costs 1.7 microseconds instead of 1.4, because both ways are tried.

This is [022](022-keep-it-exactly-drop-it-or-wait.md) once more: keep it exactly, or drop it, or wait until you are sure.

## Rocks

- The formula is **wrong on edges**: 84 of 396 directions made of small whole numbers. There the rule goes by the order of the corners, and the bits do not know it.
- We nearly wrote that nobody had found neighbours without a loop. Lee and Samet did in 2000. We had their paper on our own list and had not read what it says.
- Our first test of the new polynomials looked at the wrong range and would have passed whatever we did. We saw it only on reading it again. A stored point may lie outside its own room.
