# Integer bounds for the last prime

This companion to [the preprint](../fifteen.pdf) uses Lean 4.33.1 and Mathlib at revision `0df444a360eaa60ab8c11dca51a86af692955474`. In this directory run `lake update`, then `lake exe cache get` and `lake env sh verify.sh`. Warnings are errors. Both theorems print their axiom dependencies.

For the completed product of the first seven powers, let $s$ be its divisor sum and $d$ its positive deficiency. The last prime is $r>q$, and the excess is fifteen. The inequality $s+r(s-rd)\le15$ follows by testing the minimum last exponent two. When the exponent is larger, this proper divisor is deficient. Abundance at a finite exponent implies $rd<s+d$ by the limiting index.

| Theorem in [LastPrime.lean](LastPrime.lean) | Scope |
|---|---|
| `enclosure` | These two inequalities with $s>15$ imply $s<rd$ and $q(s+d-rd)\le16d$. |
| `accepts` | Given $A/F\le(s+d)/d\le B/G$ with positive denominators, the resulting interval passes both integer tests in the direct searches. |

All calculations in the two implications are over integers with exact division rounded down for positive denominators. The prime-factor reduction, construction of the enclosures, floating-point code, near-pole calculation, and program executions are outside the Lean development.
