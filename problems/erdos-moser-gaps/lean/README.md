# GapPrinciple

Dimension counts and eventual vanishing under the jet and decay hypotheses, the contraction estimate and the zero-radius obstruction.

The proof works over the rationals and reals. It uses boxes of exponents instead of total degree. Restricting each exponent to be below $d$ puts the box in total degree at most $vd$ for $v$ coordinates. A fixed factor in the degree changes only the constant in the equation count.

- `auxiliary` produces a nonzero rational coefficient vector that kills every specified linear condition and evaluates eventually to zero. Use $v=3$ in the code for four coordinates and $v=2$ for three. It assumes an upper bound $C d^v$ on the linear conditions, a fixed common denominator for the values of each vector, and decay on the kernel.
- `contraction` bounds **all** partial sums from the truncated majorant inequality in the proof. Index $i$ in the file corresponds to term $i+1$.
- `no_exponential_reciprocal` rules out every geometric bound for the reciprocal coefficients, assuming the coefficient recurrence and the one-term moment lower bound. It applies to the derivative identity with the denominator coefficients as $b$ and the normalized reciprocal as $c$.

The power-sum expansion, construction of the coefficient maps, branch extraction, analytic changes of variable, and derivation of the hypotheses remain on paper. The formalization does not prove the gap theorem or the Erdős–Moser conjecture.

## Reproducing the check

With Lean 4.33.1 installed, run the following in this directory. Mathlib is pinned to commit `0df444a360eaa60ab8c11dca51a86af692955474`.

```sh
lake exe cache get
lake env lean -DwarningAsError=true GapPrinciple.lean
```

The source ends with axiom reports. The recorded checks used only `propext`, `Classical.choice` and `Quot.sound`. OpenAI Codex developed the formalization.
