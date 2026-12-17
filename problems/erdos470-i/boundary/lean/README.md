# An integer test for unrestricted last exponents

This companion to [the paper](../boundary.pdf) uses Lean 4.33.1 with Mathlib at commit `0df444a360eaa60ab8c11dca51a86af692955474`. In this directory run `lake update`, `lake exe cache get` and `lake env sh verify.sh`. Each main theorem prints its axiom dependencies. Warnings are errors.

In [Boundary.lean](Boundary.lean), $s$ and $d$ denote the exact divisor sum and deficiency after adjoining the penultimate prime power. All variables are integers.

- `single` proves the gap bound for $r+1$ from $0<s-rd\le18$ and $d\ge q$.
- `higher` proves the bound for $r$ from the minimum-excess inequality and the limiting index.
- `accepts` proves the rounded test from these gap bounds and crossed rational enclosures. It extends the integer argument in [the excess-fifteen development](../../fifteen/lean/).
- `test` combines both exponent cases into the acceptance implication.

These proofs assume the index inequalities supplied in the paper. They do not certify the search execution or the earlier boundary reduction.
