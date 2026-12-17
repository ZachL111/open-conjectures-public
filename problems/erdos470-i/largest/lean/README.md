# Transfer of intervals of proper divisor sums

This companion to [the preprint](../largest.pdf) uses Lean 4.33.1 and Mathlib at revision `0df444a360eaa60ab8c11dca51a86af692955474`.

Run `lake exe cache get` followed by `lake env sh verify.sh` in this directory. The checked file prints the axiom dependencies of the main results. The verification uses only the standard Lean axioms.

| Theorem in [Intervals.lean](Intervals.lean) | Scope |
|---|---|
| `split_row` | Exact disjoint partition of the proper divisors of pm for m = pᵃA and p not dividing A |
| `prime_step` | Coverage of the new central interval under the step hypotheses, growth of its length and preservation of the gap bound |
| `gap_multiply` | The gap estimate after multiplying the other factor by a prime |
| `excess_lt` | Any unrepresented number at an abundant endpoint has excess below the lower end of the interval |
| `failed_cut` | The bound on the deficiency at a failed cutoff, assuming the prime and deficiency inequality used in the paper |

All subset sums in this development use subsets of actual finite sets. In particular the prime step uses Mathlib’s proper divisors. The gap predicate says that rounding down from an integer to an attainable sum costs strictly less than the specified gap, up to that distance beyond the total. The proof also establishes propagation for disjoint lists with a bounded gap.

The proof of coverage of the C++ search, the derivation of the inequality used in `failed_cut`, and the numerical exclusions are outside this formalization.
