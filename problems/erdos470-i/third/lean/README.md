# Integer checks for the last prime

[TightGap.lean](TightGap.lean) uses Lean 4.33.1 and Mathlib at revision `0df444a360eaa60ab8c11dca51a86af692955474`. Run `lake update`, then `lake exe cache get` and `lake env sh verify.sh` from this directory. The verifier treats warnings as errors and prints the axiom dependencies.

The input $s$ is the divisor sum of a completed prefix, $d$ its deficiency, $e$ the final excess, $q$ the penultimate prime and $r$ the last prime.

| Theorem | Scope |
|---|---|
| `TightGap.narrow` | The minimum-exponent and limiting inequalities, $e<s$, $2e\le q$ and $0<q<r$ imply $e<d$, $s<rd$ and $q(s+d-rd)<2d$. |
| `TightGap.accept` | Given rational enclosures $A/F\le(s+d)/d\le B/G$, the gap and positivity hypotheses imply acceptance of any upper bound $z$ on admissible integers through $\lfloor B/G\rfloor$. The constant in the rounded test can be any integer at least two. |

The definition of the allowed residue classes, derivation of the arithmetic hypotheses, floating-point prefilter, splitting and enumeration are outside this Lean development.
