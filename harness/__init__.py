"""reverse-actualization-harness 0.1: tools that run, standard library only.

- ledger: give every claim a state (drawn, simulated, shadowed, real) that only a run can raise,
  and derive the gap list from the same rows (notes 007, 009).
- record, witness, join: a sensor tape with both clocks, "could not read" in place of a number,
  and a witness outside the writer that finds the minutes the tape missed (notes 011, 015, 028, 033).
- status: write the README's status block from a ledger, so no sentence there claims more
  than a run shows.
"""
__version__ = "0.1.0.dev0"
