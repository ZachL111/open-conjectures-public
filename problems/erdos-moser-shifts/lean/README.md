# MoserShifts

Quadratic forms for the four shifts, separation of the coefficient ratios and the common-divisor bounds from the local identities.

The input to `MoserShifts.common_divisor` is the pair of local integer identities from the paper, with odd base $m$, distinct positive even $u=p-1$ and $w=q-1$, positive integer coefficients $b,c$ and any common divisor $g$ of $u,w$. The code doubles the leading quadratic coefficients, so $C=2A_1$ and $D=2A_2$.

- `of_local` derives both the integral quadratic expression and the four choices of coefficients. The odd offsets are positive or equal to $-1$.
- `separate` proves that the four ratios $B^2/C$ cannot coincide for distinct rows at a common offset. The proof cross-multiplies and uses integral polynomial inequalities.
- `dichotomy` proves that $g$ divides the difference of unequal offsets. At equal offsets it proves $g^2$ divides a **nonzero** difference of linear terms.
- `common_divisor` concludes the resulting linear or quadratic bound for $g$.

The source assumes the local identities. Moser's congruences, the analytic approximation theorems and the asymptotic conclusion about $pq$ are outside this formalization.

## Reproducing the check

With Lean 4.33.1 installed, run the following in this directory. This project uses only the Lean distribution.

```sh
lean -DwarningAsError=true MoserShifts.lean
```

The source ends with axiom reports. The recorded checks used only `propext`, `Classical.choice` and `Quot.sound`. OpenAI Codex developed the formalization.
