# Verification and Reproducibility Guide

Publication timestamp: `2026-12-16T19:39:06Z` (`2026-12-16T11:39:06-08:00`)

Last updated: `2027-01-01T01:00:34Z` (`2026-12-31T17:00:34-08:00`)

This document explains how to check file integrity, rebuild any of the 242 PDFs from LaTeX source, re-verify all 66 Lean 4.33.1 formalizations, and run the accompanying Python and C++ verification suites.

## 1. Cryptographic Integrity and Publication Timestamps

Every published PDF, LaTeX source, Lean file, and verifier script is hashed in [SHA256SUMS](SHA256SUMS) and indexed with exact UTC and PST publication timestamps in [MANIFEST.json](MANIFEST.json).

Verify all checksums from the repository root:

```sh
shasum -a 256 -c SHA256SUMS
```

Each paper PDF also embeds:
- Author metadata (`Zachary J. Lewis`) and document title.
- Publication date and time on Page 1 (`Published 16 December 2026, 19:39 UTC (11:39 PST)`).
- An end-of-paper `AI assistance and verification` section recording the publication timestamp, original manuscript completion timestamp, repository path, and exact scope of formal or computational checks.

## 2. Lean 4.33.1 Formalizations (66 Papers)

All 66 Lean formalizations target `leanprover/lean4:v4.33.1` and contain zero `sorry`, `admit`, or custom axioms. Each was checked with `-DwarningAsError=true` (or clean `lake build`) prior to publication.

| Paper | Lean Directory | Dependencies | Verified Scope |
|---|---|---|---|
| [Binary rectangles](problems/arithmetic-search/binary-rectangles.pdf) | [problems/arithmetic-search/lean](problems/arithmetic-search/lean/) | Standalone (no Mathlib) | Transfer-matrix recurrences at widths 3, 4, and 5 from the grid definition |
| [Boolean and regular set families](problems/chen-wang-boolean/chen-wang-boolean.pdf) | [problems/chen-wang-boolean/lean](problems/chen-wang-boolean/lean/) | Mathlib `0df444a360ea` | Chen-Wang (8) Boolean factorial-ratio divisibility and q-analogue |
| [Euler-Sombor diameter](problems/graph-hunt-2/euler-diameter/euler-diameter.pdf) | [problems/graph-hunt-2/euler-diameter/lean](problems/graph-hunt-2/euler-diameter/lean/) | Mathlib `0df444a360ea` | Unique maximizer for the quadratic weight family at every order and diameter |
| [Mostar index](problems/graph-hunt-2/mostar/mostar.pdf) | [problems/graph-hunt-2/mostar/lean](problems/graph-hunt-2/mostar/lean/) | Mathlib `0df444a360ea` | Gowda's Conjecture 14 (twice minimum transmission bound and equality) |
| [Triplet Sombor index](problems/graph-hunt-2/triplet-sombor/triplet-sombor.pdf) | [problems/graph-hunt-2/triplet-sombor/lean](problems/graph-hunt-2/triplet-sombor/lean/) | Mathlib `0df444a360ea` | Triangle-free theorem (Conjecture 2) |
| [Independent domination](problems/graph-search/independent-domination.pdf) | [problems/graph-search/lean](problems/graph-search/lean/) | Mathlib `0df444a360ea` | Sharp worst ratio by order and minimal failure at 14 vertices |
| [Parity conjecture of Guo and Zeng](problems/guo-zeng-parity/guo-zeng-parity.pdf) | [problems/guo-zeng-parity/lean](problems/guo-zeng-parity/lean/) | Mathlib `0df444a360ea` | Guo-Zeng Conjecture 6.2: first criterion, corrected second criterion, divisibility, and the counterexamples n = 6 and n = 42 |
| [Weighted voter model with several options](problems/graph-hunt-2/weighted-voter/weighted-voter.pdf) | [problems/graph-hunt-2/weighted-voter/lean](problems/graph-hunt-2/weighted-voter/lean/) | Mathlib `0df444a360ea` | Weighted voter model on the triangle with rates 1, 4, 5: the error probability is 47/217, above the conjectured bound 1/9 |
| [Chung's gcd conjecture for binomial coefficients](problems/chung-gcd-band/chung-gcd-band.pdf) | [problems/chung-gcd-band/lean](problems/chung-gcd-band/lean/) | Mathlib `0df444a360ea` | Negation of Arxiv.2612.11603.gcdCoprimeBand_odd, with the gcd over the indexed band and over the set of values |
| [The gcd conjecture of Guo, Jouhet and Zeng](problems/gjz-gcd-equalities/gjz-gcd-equalities.pdf) | [problems/gjz-gcd-equalities/lean](problems/gjz-gcd-equalities/lean/) | Mathlib `0df444a360ea` | GJZ.second_equality_false, the negation of the second equality over all n and r, with the digit statistics defined from Nat.digits |
| [Parity conjectures of Guo and Zeng on the Catalan triangle](problems/catalan-triangle-parity/catalan-triangle-parity.pdf) | [problems/catalan-triangle-parity/lean](problems/catalan-triangle-parity/lean/) | Mathlib `0df444a360ea` | chain_catalan, corrected73_s1, printed73_false unconditional; conj_7_2_odd and conj_7_4_odd assume the integrality theorem of Guo and Wang |
| [Superpolynomial gaps between solutions in the Erdős–Moser equation](problems/erdos-moser-gaps/erdos-moser-gaps.pdf) | [problems/erdos-moser-gaps/lean](problems/erdos-moser-gaps/lean/) | Mathlib `0df444a360ea` | Dimension counts and eventual vanishing under the jet and decay hypotheses, the contraction estimate and the zero-radius obstruction. |
| [Pairs of large prime divisors in the Erdős–Moser equation](problems/erdos-moser-shifts/erdos-moser-shifts.pdf) | [problems/erdos-moser-shifts/lean](problems/erdos-moser-shifts/lean/) | Standalone (no Mathlib) | Quadratic forms for the four shifts, separation of the coefficient ratios and the common-divisor bounds from the local identities. |
| [Minimum degrees and the edge deck](problems/edge-core/edge-core.pdf) | [problems/edge-core/lean](problems/edge-core/lean/) | Standalone (no Mathlib) | Alternation and vanishing of signed path weights from the four- and five-label card equations. |
| [Robust hitting and cover times on four graph families](problems/walk-robustness/walk-robustness.pdf) | [problems/walk-robustness/lean](problems/walk-robustness/lean/) | Mathlib `0df444a360ea` | Cover comparison from ordered hitting times and the factor-two commute bound for reversible chains, from finite Bellman equations. |
| [Counterexamples to Kellner’s gcd conjecture for consecutive power sums](problems/kellner-gcd/kellner-gcd.pdf) | [problems/kellner-gcd/lean](problems/kellner-gcd/lean/) | Mathlib `0df444a360ea` | The complete disproof of the eventual upper bound in Kellner’s Conjecture 3 and the exact finite witness. The density and limsup refinements remain written arguments. |
| [Lifting the Erdős–Moser congruences through every prime up to 5000](problems/erdos-moser-lifts/erdos-moser-lifts.pdf) | [problems/erdos-moser-lifts/lean](problems/erdos-moser-lifts/lean/) | Standalone (no Mathlib) | The second-order expansion, exceptional valuation step and lifting from a scaled isometry. The derivation of the isometry, residue scan and combination of primes are outside Lean. |
| [Illumination of symmetrized matroid bodies](problems/hadwiger-matroids/hadwiger-matroids.pdf) | [problems/hadwiger-matroids/lean](problems/hadwiger-matroids/lean/) | Mathlib `0df444a360ea` | The simultaneous weight inequality under rank hypotheses, symmetry and numerical thresholds. The geometric reductions and induction remain on paper. |
| [Three consecutive degrees in edge reconstruction](problems/edge-degrees/edge-degrees.pdf) | [problems/edge-degrees/lean](problems/edge-degrees/lean/) | Standalone (no Mathlib) | Path reductions and iteration of attachment removal from the local move rules. Derivation from the edge deck and the component arguments remain on paper. |
| [Signed votes and finite powers of the nine-cycle](problems/c9-votes/c9-votes.pdf) | [problems/c9-votes/lean](problems/c9-votes/lean/) | Mathlib `0df444a360ea` | Both lower bounds, the projection from the fourth upper bound to the fifth and the final budget inequalities. The coloring reduction and exhaustive search for the fourth power remain outside Lean. | 
| [Primes in the Bernoulli denominator for the Erdős–Moser equation](problems/erdos-moser-denominator/erdos-moser-denominator.pdf) | [problems/erdos-moser-denominator/lean](problems/erdos-moser-denominator/lean/) | Mathlib `0df444a360ea` | The denominator bound and the gap up to the first admissible value above equality, directly from the power sum. The growth and spacing estimates remain written arguments. |
| [A sharp radius of local optimality for products of nine-cycle codes](problems/c9-exchanges/c9-exchanges.pdf) | [problems/c9-exchanges/lean](problems/c9-exchanges/lean/) | Mathlib `0df444a360ea` | The weighted projection inequality and injectivity on each restricted projection. The finite searches and the classification of exchanges are outside Lean. |
| [Borsuk partitions of Hermitian matrices](problems/borsuk-projectors/borsuk-projectors.pdf) | [problems/borsuk-projectors/lean](problems/borsuk-projectors/lean/) | Mathlib `0df444a360ea` | The real inequalities in the three overlap estimates. The topology, choice of phases and matrix arguments remain on paper. |
| [Extremal union-closed families need not be compact](problems/renaud-compact/renaud-compact.pdf) | [problems/renaud-compact/lean](problems/renaud-compact/lean/) | Mathlib `0df444a360ea` | Universal lower bounds on maximum frequency at sizes five and six in the respective conventions, both witnesses and the order-embedding obstruction. The asymptotic results are written proofs. |
| [Reciprocal squares and primes missing from the Erdős–Moser exponent](problems/erdos-moser-reciprocals/erdos-moser-reciprocals.pdf) | [problems/erdos-moser-reciprocals/lean](problems/erdos-moser-reciprocals/lean/) | Mathlib `0df444a360ea` | The full bound m ≥ p² + 2p + 4 directly from the equation for positive m and k, p an odd prime and p−1 dividing k. The additional residue conditions, shift bounds and analytic estimates remain on paper. |
| [The paired bound for signed polymatroids](problems/hadwiger-signed/hadwiger-signed.pdf) | [problems/hadwiger-signed/lean](problems/hadwiger-signed/lean/) | Mathlib `0df444a360ea` | Three counting implications for the deletion and upper-set tests. The geometric induction, order estimates and rational certificate are outside Lean. |
| [Eleven sets for real projective three-space](problems/borsuk-eleven/borsuk-eleven.pdf) | [problems/borsuk-eleven/lean](problems/borsuk-eleven/lean/) | Mathlib `0df444a360ea` | Lean checks the inner-product bounds for the three generator lists and the scalar implication in the spectrum lemma. The geometric argument and the cited lower bound are outside Lean. |
| [The three largest prime factors of an odd weird number](problems/erdos470-i/largest/largest.pdf) | [problems/erdos470-i/largest/lean](problems/erdos470-i/largest/lean/) | Mathlib `0df444a360ea` | The exact proper-divisor decomposition, transfer of central intervals and gap bounds, and the deficiency implication from the prime inequality. The search remains outside Lean. |
| [Odd weird squares with eight distinct prime factors](problems/erdos470-i/squares/squares.pdf) | [problems/erdos470-i/squares/lean](problems/erdos470-i/squares/lean/) | Mathlib `0df444a360ea` | Sufficiency and primitivity of the four rows, the deficiency-one criterion and the implication from excess two. The converse uses the candidate reduction as an explicit hypothesis. |
| [Prime pairs and the excess of an odd weird number](problems/erdos470-i/packing/packing.pdf) | [problems/erdos470-i/packing/lean](problems/erdos470-i/packing/lean/) | Mathlib `0df444a360ea` | Interval extension using complementary sums on two disjoint scaled copies, including a pair near a double. The prime selection, computations and descent remain outside Lean. |
| [Stabilization of weirdness along prime powers](problems/erdos470-i/carries/carries.pdf) | [problems/erdos470-i/carries/lean](problems/erdos470-i/carries/lean/) | Mathlib `0df444a360ea` | The stabilization theorem for every positive base and fresh prime, the four special tests and the example showing the cutoff can be attained. |
| [Prime triples and the arithmetic derivative](problems/prime-triples/prime-triples.pdf) | [problems/prime-triples/lean](problems/prime-triples/lean/) | Mathlib `0df444a360ea` | Lean checks the change of variables, collision and residue identities, a local identity and the implication from unbounded triples to the derivative statement. The analytic existence proof remains on paper. |
| [Parity tests and dissociated columns](problems/davenport-codes/davenport-codes.pdf) | [problems/davenport-codes/lean](problems/davenport-codes/lean/) | Mathlib `0df444a360ea` | Lean proves the binary syndrome bound with factor (2m + 1)ᵠ and dissociation of the seven columns. The group algebra, sharper dimension estimate and orbit classification are outside Lean. |
| [Small prime factors of cyclotomic values at primes in an arbitrary set](problems/cyclotomic-prime-factors/cyclotomic-prime-factors.pdf) | [problems/cyclotomic-prime-factors/lean](problems/cyclotomic-prime-factors/lean/) | Mathlib `0df444a360ea` | Lean checks a finite weighted second moment and absorption under explicit assumptions. It does not establish the analytic inputs or the threshold. |
| [Extending witnesses in union-closed families](problems/frankl-extension/frankl-extension.pdf) | [problems/frankl-extension/lean](problems/frankl-extension/lean/) | Mathlib `0df444a360ea` | Lean proves the one-point witness extension and iteration assuming Frankl’s conclusion for smaller families. The quantitative results are on paper. |
| [Borsuk partitions with two side strips](problems/borsuk-strips/borsuk-strips.pdf) | [problems/borsuk-strips/lean](problems/borsuk-strips/lean/) | Mathlib `0df444a360ea` | Lean checks the scalar inequality for dimension nine and two scalar steps for the side strips and central region. The geometric reduction remains on paper. |
| [Nine missing primes in the Erdős–Moser equation](problems/erdos-moser-nine/erdos-moser-nine.pdf) | [problems/erdos-moser-nine/lean](problems/erdos-moser-nine/lean/) | Mathlib `0df444a360ea` | Lean checks the polynomial reduction under stated hypotheses. The shift and counting arguments remain on paper. |
| [Almost all values of a ternary quadratic form over primes](problems/ternary-prime-values/ternary-prime-values.pdf) | [problems/ternary-prime-values/lean](problems/ternary-prime-values/lean/) | Mathlib `0df444a360ea` | Lean checks the two polynomial transformations, inverse map identities, translations and modular identities. No analytic or density assertion is formalized. |
| [Absorption and spanning in signed polymatroids](problems/hadwiger-absorption/hadwiger-absorption.pdf) | [problems/hadwiger-absorption/lean](problems/hadwiger-absorption/lean/) | Mathlib `0df444a360ea` | Lean checks four finite implications of the spanning and counting hypotheses. It does not verify illumination of the geometric bodies. |
| [Collisions of generalized arithmetic derivatives](problems/derivative-collisions/derivative-collisions.pdf) | [problems/derivative-collisions/lean](problems/derivative-collisions/lean/) | Mathlib `0df444a360ea` | The complete noninjectivity theorem for integer-valued functions satisfying the product rule on positive integers. This rules out a bijection. The stronger theorem prescribing a common divisor is a written proof. |
| [An exceptional set for a ternary quadratic form over primes](problems/ternary-exceptional-set/ternary-exceptional-set.pdf) | [problems/ternary-exceptional-set/lean](problems/ternary-exceptional-set/lean/) | Mathlib `0df444a360ea` | The algebraic changes of variables, collision and local identities, and the two choices in Corollary 2. The prime estimates and exceptional set theorem are written proofs. |
| [Infinite chains for the arithmetic derivative](problems/derivative-tree/derivative-tree.pdf) | [problems/derivative-tree/lean](problems/derivative-tree/lean/) | Mathlib `0df444a360ea` | Pruning with pairwise disjoint sets of children, the common-stage argument and construction of a strictly increasing infinite inverse chain under explicit weight and seed hypotheses. Prime estimates and the arithmetic application are on paper. |
| [Shared divisors in the Erdős–Moser equation](problems/erdos-moser-overlap/erdos-moser-overlap.pdf) | [problems/erdos-moser-overlap/lean](problems/erdos-moser-overlap/lean/) | Mathlib `0df444a360ea` | The pair and triple congruence lifts with their stated algebraic inputs. The size estimates and number-theoretic consequences remain on paper. |
| [Pairs and graph reconstruction](problems/deck-pairs/deck-pairs.pdf) | [problems/deck-pairs/lean](problems/deck-pairs/lean/) | Mathlib `0df444a360ea` | Local assignments from constant extension counts, including simultaneous consistency on small sets. The group and graph reductions are outside the formalization. |
| [Fractional covers and product stability](problems/c9-fractional/c9-fractional.pdf) | [problems/c9-fractional/lean](problems/c9-fractional/lean/) | Mathlib `0df444a360ea` | Counting and competition lemmas for witnesses and the resulting summation. The product theorem and classification are not fully formalized. |
| [Critical Syracuse laws and ternary tilings](problems/collatz-critical-tilings/collatz-critical-tilings.pdf) | [problems/collatz-critical-tilings/lean](problems/collatz-critical-tilings/lean/) | Mathlib `0df444a360ea` | The Laurent-support contradiction under the stated support and leading-term assumptions. The Mahler reduction and measure arguments are on paper. |
| [Local constraints and illumination of signed polymatroids](problems/hadwiger-local/hadwiger-local.pdf) | [problems/hadwiger-local/lean](problems/hadwiger-local/lean/) | Mathlib `0df444a360ea` | A growth inequality, an exponent implication, the threshold calculation at 27, an integer count and a covariance sign. Geometry, sampling and the table reduction remain outside Lean. |
| [Excess fifteen and the prime factors of odd weird numbers](problems/erdos470-i/fifteen/fifteen.pdf) | [problems/erdos470-i/fifteen/lean](problems/erdos470-i/fifteen/lean/) | Mathlib `0df444a360ea` | The last prime gap inequality and acceptance by the integer filter from exact enclosures. The program runs, floating-point inequalities and long intervals remain outside Lean. |
| [Shifted primes and the excess of a weird number](problems/erdos470-i/pressure/pressure.pdf) | [problems/erdos470-i/pressure/lean](problems/erdos470-i/pressure/lean/) | Mathlib `0df444a360ea` | Subtraction at a divisor cutoff, divisibility for odd exponents, finite prime costs and the covariance implication for the auxiliary 11/20 estimate. The asymptotic theorem and shifted-prime certificate are separate. |
| [A common divisor of divisor sums and a uniqueness theorem](problems/erdos470-i/shared/shared.pdf) | [problems/erdos470-i/shared/lean](problems/erdos470-i/shared/lean/) | Mathlib `0df444a360ea` | Divisibility of geometric sums, the extra determinant factor from exclusive primes, and the local cost inequalities. The distribution estimates and uniqueness theorem are on paper. |
| [Three prime factors above 31 in an odd weird number](problems/erdos470-i/boundary/boundary.pdf) | [problems/erdos470-i/boundary/lean](problems/erdos470-i/boundary/lean/) | Mathlib `0df444a360ea` | The last-prime gap for exponent one and for all higher exponents, combined with acceptance of the integer test. The search tree and initial reduction remain outside Lean. |
| [The third prime of an odd weird square on at most eight bases](problems/erdos470-i/third/third.pdf) | [problems/erdos470-i/third/lean](problems/erdos470-i/third/lean/) | Mathlib `0df444a360ea` | The last-prime gap and the integer acceptance test for an upper bound on admissible primes. The reductions, rounding analysis and runs remain outside Lean. |
| [Squarefree values of the arithmetic derivative](problems/derivative-squarefree/derivative-squarefree.pdf) | [problems/derivative-squarefree/lean](problems/derivative-squarefree/lean/) | Mathlib `0df444a360ea` | Reduced fractions and a determinant identity, the packing estimate and the divisor omission calculation. The asymptotics and prime estimates are outside Lean. |
| [Sharp prime means for ternary Egyptian fractions](problems/erdos-straus-sharp-means/erdos-straus-sharp-means.pdf) | [problems/erdos-straus-sharp-means/lean](problems/erdos-straus-sharp-means/lean/) | Mathlib `0df444a360ea` | Determinant, covariance and separation identities for quadratic points. The spectral estimates, sieve and mean value results are written proofs. |
| [A sharp threshold for graph expansion under relative fractional packing](problems/relative-packing/relative-packing.pdf) | [problems/relative-packing/lean](problems/relative-packing/lean/) | Mathlib `0df444a360ea` | The universal product comparison and failure of a complement map for the two-pentagon example, and the simultaneous rounding lemma for saturated edges. The threshold argument is on paper. |
| [Directional intersections for the nine-cycle](problems/c9-directional/c9-directional.pdf) | [problems/c9-directional/lean](problems/c9-directional/lean/) | Standalone (no Mathlib) | The excess threshold, pattern counting, closed walk persistence, partner colors and projection arithmetic. The slice enumeration, labels and numerical certificate are checked separately. |
| [Alternating sections and reconstruction](problems/deck-lifting/deck-lifting.pdf) | [problems/deck-lifting/lean](problems/deck-lifting/lean/) | Mathlib `0df444a360ea` | The subgroup elimination induction assuming the stated support and transport properties. The permutation group and reconstruction arguments are on paper. |
| [Three prime pairs in the Erdős–Moser equation](problems/erdos-moser-three-pairs/erdos-moser-three-pairs.pdf) | [problems/erdos-moser-three-pairs/lean](problems/erdos-moser-three-pairs/lean/) | Mathlib `0df444a360ea` | The completion identity, common-divisor congruence, polynomial identity, invariance under shear and a three-minor identity. The number theoretic estimates are written proofs. |
| [Illumination and the largest additive set](problems/hadwiger-stability/hadwiger-stability.pdf) | [problems/hadwiger-stability/lean](problems/hadwiger-stability/lean/) | Mathlib `0df444a360ea` | The scaling inequality, two growth steps, explicit costs and two scalar code-size bounds. Geometry and the sampling proof remain on paper. |
| [Three primes at a divisor gap](problems/erdos470-i/ternary/ternary.pdf) | [problems/erdos470-i/ternary/lean](problems/erdos470-i/ternary/lean/) | Mathlib `0df444a360ea` | The integer certificate using Mathlib’s definitions. The analytic existence step and the converse are outside Lean. |
| [One odd prime in the divisor sum](problems/erdos470-i/single/single.pdf) | [problems/erdos470-i/single/lean](problems/erdos470-i/single/lean/) | Mathlib `0df444a360ea` | Lemma 3 from the explicit hypothesis `Global Shape.Local`. The project checks the constants and all local estimates. It does not rebuild the upstream cyclic inequality or formalize the remaining arguments. |
| [Abelian saturation on two and three letters](problems/abelian-saturation/abelian-saturation.pdf) | [problems/abelian-saturation/lean](problems/abelian-saturation/lean/) | Mathlib `0df444a360ea` | Theorems 1 and 2, the binary counting identity and the impossibility of binary quadratic saturation. |
| [The measurable planar Steinhaus problem](problems/steinhaus/steinhaus.pdf) | [problems/steinhaus/lean](problems/steinhaus/lean/) | Mathlib `0df444a360ea` | The two squared pairing estimates imply a finite second moment. The analytic estimates and the final contradiction are outside Lean. |
| [Exact supersaturation for Eventown](problems/eventown/eventown.pdf) | [problems/eventown/lean](problems/eventown/lean/) | Mathlib `0df444a360ea` | Theorem 1 in full, including the construction and O’Neill’s bound on unordered pairs. |
| [The measurable Steinhaus problem for arbitrary lattices in dimension at least three](problems/steinhaus-lattices/steinhaus-lattices.pdf) | [problems/steinhaus-lattices/lean](problems/steinhaus-lattices/lean/) | Mathlib `0df444a360ea` | Translation inequalities for finite-measure indicators and the contradiction from the sampling and pairing estimates. The two estimates are hypotheses. |
| [Uniqueness of the optimal nodes in the interpolation problem of Erdős](problems/interpolation/interpolation.pdf) | [problems/interpolation/lean](problems/interpolation/lean/) | Mathlib `0df444a360ea` | Uniqueness, symmetry, all minimizing permutations, strict positivity of the critical Hessian and the exact value rule via rational equations at every order. |

### Checking Lean for preprint 230

~~~sh
(cd problems/interpolation/lean && lake exe cache get && lake build && lake env leanchecker --fresh --verbose Erdos1131)
sh problems/interpolation/verify.sh
(cd problems/interpolation && python3 -B small.py | diff -u small.txt -)
~~~

The [Lean guide](problems/interpolation/lean/) maps the theorem statements to the argument. The [numerical checks](problems/interpolation/) use the Python 3.9+ standard library. The separate small minimal-polynomial calculation uses SymPy 1.14.

### Checking Lean for preprint 223

~~~sh
(cd problems/steinhaus-lattices/lean && lake exe cache get && lake build && lake env leanchecker --fresh --verbose Obstruction)
sh problems/steinhaus-lattices/verify.sh
~~~

The [Lean guide](problems/steinhaus-lattices/lean/) matches the two hypotheses to Section 6 and gives offline replay instructions. The Python 3.9+ checks cover the exponents and finite instances of the volume and sphere identities.

### Checking Lean for preprint 221

~~~sh
(cd problems/eventown/lean && lake exe cache get && lake build && lake env leanchecker --fresh --verbose Minimum)
(cd problems/eventown && python3 verify.py | diff -u check.txt -)
~~~

See the [Lean guide](problems/eventown/lean/) for the theorem statements and offline checking instructions. The Python 3.8+ tests include exhaustive enumeration through ground set size five and independent finite checks for the Walsh and spread arguments.

### Checking Lean for preprint 220

~~~sh
(cd problems/steinhaus/lean && lake exe cache get && lake build && lake env leanchecker --fresh --verbose FiniteMoment)
sh problems/steinhaus/verify.sh
~~~

The [Lean guide](problems/steinhaus/lean/) matches the two input estimates to the paper and explains offline replay. The Python 3.9+ checks cover the rational bounds, circle identities and finite sieve examples.

### Checking Lean for preprint 214

~~~sh
(cd problems/abelian-saturation/lean && lake exe cache get && lake build && lake env leanchecker --fresh --verbose Saturation)
~~~

The [project guide](problems/abelian-saturation/lean/) also explains the offline replay. Both main statements have separate specifications. The binary audit checks equality with the set of two-component letter counts.

### Checking Lean for preprint 183

~~~sh
(cd problems/erdos470-i/single/lean && lake update && lake exe cache get && lake env sh verify.sh)
~~~

### Checking Lean for preprint 179

~~~sh
(cd problems/erdos470-i/ternary/lean && lake update && lake exe cache get && lake env sh verify.sh)
~~~

### Checking papers 171, 172, 173, 175, 176, 177, 178 in Lean

The directional intersection project uses standalone Lean. The other projects pin Mathlib. The scripts elevate warnings to errors and print the axiom dependencies. Compare their output with the corresponding checked.txt.

~~~sh
(cd problems/derivative-squarefree/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/erdos-straus-sharp-means/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/relative-packing/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/c9-directional/lean && sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/deck-lifting/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/erdos-moser-three-pairs/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/hadwiger-stability/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
~~~

### Checking the Lean companion to preprint 169

The directory instructions describe the individual scopes. From each new Lean directory run `lake update`, `lake exe cache get` and `lake env sh verify.sh`. Each uses the pinned toolchain, treats warnings as errors and reports axiom dependencies.

### Checking the Lean companions to preprints 164–168

The directory instructions describe the individual scopes. From each new Lean directory run `lake update`, `lake exe cache get` and `lake env sh verify.sh`. Each uses the pinned toolchain, treats warnings as errors and reports axiom dependencies.

### Checking the Lean companions to preprints 158–163

The directory instructions describe the individual scopes. From each new Lean directory run `lake update`, `lake exe cache get` and `lake env sh verify.sh`. Each uses the pinned toolchain, treats warnings as errors and reports axiom dependencies.

### Checking papers 148, 149, 150, 151, 152, 153, 154, 157 in Lean

Each project pins Mathlib. The scripts elevate warnings to errors and print the axiom dependencies. Compare their output with the corresponding checked.txt.

~~~sh
(cd problems/derivative-collisions/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/ternary-exceptional-set/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/derivative-tree/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/erdos-moser-overlap/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/deck-pairs/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/c9-fractional/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/collatz-critical-tilings/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/hadwiger-local/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
~~~

### Checking papers 141, 142, 143, 144, 146, 147 in Lean

Each project pins Mathlib. The scripts elevate warnings to errors and print the axiom dependencies. Compare their output with the corresponding checked.txt.

~~~sh
(cd problems/cyclotomic-prime-factors/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/frankl-extension/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/borsuk-strips/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/erdos-moser-nine/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/ternary-prime-values/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/hadwiger-absorption/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
~~~

### Checking papers 136, 137 in Lean

Each project pins Mathlib. The scripts elevate warnings to errors and print the axiom dependencies. Compare their output with the corresponding checked.txt.

~~~sh
(cd problems/prime-triples/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/davenport-codes/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
~~~

### Checking the four odd weird number projects

Keep the four sibling directories together. The prime-pair project imports the interval proof, and the stabilization project imports both modules from the square paper. Each project pins Mathlib at the same commit. The scripts treat warnings as errors and print axiom dependencies.

~~~sh
set -eu
for project in largest squares packing carries
do
    (cd "problems/erdos470-i/$project/lean" && lake update && lake exe cache get && lake env sh verify.sh)
done
~~~

The complete stabilization theorem is formalized. The other projects cover the particular statements in the table. Their search reductions or computations still require independent review.

### Checking paper 129 in Lean

This project pins Mathlib. The script elevates warnings to errors and prints the axiom dependencies. Compare its output with checked.txt.

~~~sh
(cd problems/borsuk-eleven/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
~~~

### Checking papers 118, 120 and 121 in Lean

Each project pins the same Mathlib revision. The scripts elevate warnings to errors and print the axiom dependencies. Compare their output with the corresponding checked.txt.

~~~sh
(cd problems/hadwiger-signed/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/renaud-compact/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/erdos-moser-reciprocals/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
~~~

### Checking papers 109, 110 and 115 in Lean

Each project pins the same Mathlib revision. The scripts elevate warnings to errors and print the axiom dependencies. Compare their output with the corresponding checked.txt.

~~~sh
(cd problems/erdos-moser-denominator/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/c9-exchanges/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
(cd problems/borsuk-projectors/lean && lake exe cache get && lake env sh verify.sh > actual.txt && diff -u checked.txt actual.txt)
~~~

### Checking papers 87, 89, 91, 92 and 94 in Lean

Each project has a local script, a pinned toolchain and an axiom report. For paper 87, the optional replay below checks all fourteen proof modules again with Lean's kernel checker. The theorem on the eventual logarithmic bound is unconditional. Its stronger density and subsequence claims remain written proofs.

~~~sh
(cd problems/kellner-gcd/lean && lake exe cache get && REPLAY=1 lake env sh verify.sh)
(cd problems/erdos-moser-lifts/lean && sh verify.sh)
(cd problems/hadwiger-matroids/lean && lake exe cache get && lake env sh verify.sh)
(cd problems/edge-degrees/lean && sh verify.sh)
(cd problems/c9-votes/lean && lake exe cache get && lake env sh verify.sh)
~~~

### Checking the Lean projects for papers 76, 77, 78 and 80

The first and fourth commands below use the Mathlib revision pinned in the project. Lake downloads the dependencies. The other two need only Lean 4.33.1. Each source prints the axiom dependencies of the stated results. See each project's README for the precise hypotheses and the parts of the argument that remain on paper.

```sh
(cd problems/erdos-moser-gaps/lean && lake exe cache get && lake env lean -DwarningAsError=true GapPrinciple.lean)
(cd problems/erdos-moser-shifts/lean && lean -DwarningAsError=true MoserShifts.lean)
(cd problems/edge-core/lean && lean -DwarningAsError=true EdgeCancellation.lean)
(cd problems/walk-robustness/lean && lake exe cache get && lake env lean -DwarningAsError=true CoverTransfer.lean)
```

### Running the standalone Lean project for binary rectangles

```sh
cd problems/arithmetic-search/lean
lake build
```

### Running the original 10 Mathlib-backed Lean projects

Each Mathlib-backed project pins Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474` in `lakefile.toml` and ships a `verify.sh` script that compiles every module from source with `-DwarningAsError=true` against a prebuilt `.lake/packages` tree:

```sh
# Option A: fetch Mathlib once via Lake inside one project, then reuse its .lake/packages
cd problems/chen-wang-boolean/lean
lake exe cache get
lake build

# Option B: recheck all 10 projects against an existing prebuilt packages directory
PACKAGES=/path/to/.lake/packages
for proj in   problems/chen-wang-boolean/lean   problems/graph-search/lean   problems/graph-hunt-2/triplet-sombor/lean   problems/graph-hunt-2/mostar/lean   problems/graph-hunt-2/euler-diameter/lean   problems/guo-zeng-parity/lean   problems/graph-hunt-2/weighted-voter/lean   problems/chung-gcd-band/lean   problems/gjz-gcd-equalities/lean   problems/catalan-triangle-parity/lean
do
  bash "$proj/verify.sh" "$PACKAGES"
done
```

## 3. Fourier Phase Verification

Eight q-series unimodality papers (`wz-b`, `wz-dixon`, `wz-f4`, `wz-g2`, `wz-partitions`, `wz-sporadic`, `super-narayana/unimodality`, and `super-narayana/unimodality/c2`) share exact integer/rational interval routines for local contour domains.

During pre-publication auditing on 15 December 2026, a unit-scaling bug in an earlier internal draft of `problems/super-narayana/unimodality/local.py` (affecting three phase upper bounds in `wz-b`, `wz-dixon`, and `wz-g2`) was caught, repaired, and regression-tested before all affected transcripts and PDFs were regenerated. All published PDFs and verification logs in this repository incorporate the corrected constants.

Run the phase regression check and independent Bernstein-polynomial verification suite from the repository root:

```sh
# 1. Phase regression check (independent 40/41-term alternating rational series)
(cd problems/super-narayana/unimodality && python3 -B test_phase.py | diff -u phase-regression.log -)

# 2. Independent Bernstein-polynomial check of all 26 local domains and 4 variance bounds
(cd problems/contour-audit && python3 -B bernstein.py | diff -u expected.log -)

# 3. Secondary local integral, harmonic, and profile checks
(cd problems/contour-audit/other && ./verify.sh)

# 4. Full per-paper verification runners for all 8 contour papers
for dir in wz-g2 wz-dixon wz-b super-narayana/unimodality     super-narayana/unimodality/c2 wz-f4 wz-partitions wz-sporadic
do
  (cd "problems/$dir" && ./verify.sh)
done
```

## 4. Per-Paper Python and C++ Verification Scripts

Every paper directory under `problems/` includes its own `README.md` (or `audit.md`) and verification programs (`verify.sh`, `check.sh`, `verify.py`, `check.py`, `replay.py`, or C++ checkers). Examples of fast standalone exact checks:

```sh
(cd problems/wallisch && python3 -B replay.py | diff -u replay.txt -)
(cd problems/chen-wang-boolean && python3 -B check.py)
```

For [Unambiguous nondeterministic excursions](problems/nondeterministic-excursions/), run `sh problems/nondeterministic-excursions/verify.sh` from the repository root with Python 3.9 or later. The two programs compare accepted paths with exhaustive enumeration and finite-state predictions with explicit reachable sets. These finite checks complement the written proofs.

The two probability papers share a Gaussian comparison for independent Bernoulli sums. Both verifiers use the Python standard library. Run the following from the repository root with Python 3.11 or later.

```sh
sh problems/buckley-westen/verify.sh
sh problems/hypergeometric-intersection/verify.sh
```

[Strict Condorcet winners](problems/buckley-westen/) checks election counts and derivative identities exactly and samples the Gaussian inequality numerically. [Gaussian intersections](problems/hypergeometric-intersection/) uses integer bounds for every positive-margin table of total at most 40. Each program compares its output with a saved transcript. The universal claims rely on the mathematical arguments in the papers.

### Preprints 68–75

Run each script from the repository root with Python 3.11 or later. The first six use the standard library. The last two require `mpmath==1.3.0` in the active Python environment. Each script compares its output with the saved transcript and stops on a difference. Leave Python assertions enabled.

```sh
sh problems/john-sections/verify.sh
sh problems/hypercube-winners/verify.sh
sh problems/tusnady/verify.sh
sh problems/gaussian-increments/verify.sh
sh problems/condorcet-margins/verify.sh
sh problems/vertex-forests/verify.sh
sh problems/beta-gamma-counts/verify.sh
sh problems/hypergeometric-coupling/verify.sh
```

The finite checks play different roles in these results.

| Preprint | Scope of verification |
|---|---|
| [68. Central sections](problems/john-sections/) | Numerical scalar and variation checks, exact projection and partition cases. The proof is analytic. |
| [69. Local winners](problems/hypercube-winners/) | Exhaustive small cube counts and rational checks of the inequalities used in the case split. |
| [70. Binomial coupling](problems/tusnady/) | Integer bounds for 2,450 cases through sample size 99. This certificate is part of the argument with corrected centering. |
| [71. Gaussian increments](problems/gaussian-increments/) | The counterexamples are analytic. The replacement theorem uses a certificate covering 2,293 rectangles. |
| [72. Condorcet margins](problems/condorcet-margins/) | Exact checks of identities and constants. The voter comparison covers sufficiently many candidates for each fixed even electorate. |
| [73. Forests](problems/vertex-forests/) | Exact weighted examples and the obstruction to stability. The main theorem concerns a restricted class of weights. |
| [74. Beta and gamma counts](problems/beta-gamma-counts/) | Numerical tests at the proposed optima and beyond. |
| [75. Hypergeometric coupling](problems/hypergeometric-coupling/) | Numerical tests of 9,785 quantile cells. The deduction assumes the proposed intersection bound in [paper 67](problems/hypergeometric-intersection/). |

### Preprints 76–86

Run the commands from the repository root with Python 3.11 or later. Paper 86 also requires g++ with C++17 support. The scripts compare new runs against the saved transcripts. Paper 86 includes two separate nine-cycle examples illustrating the limits of proposed proof methods.

```sh
sh problems/erdos-moser-gaps/verify.sh
sh problems/erdos-moser-shifts/verify.sh
sh problems/edge-core/verify.sh
sh problems/markov-robustness/verify.sh
sh problems/walk-robustness/verify.sh
sh problems/bounded-separation/verify.sh
sh problems/reverse-robustness/verify.sh
sh problems/galton-comparison/verify.sh
sh problems/tree-deficits/verify.sh
sh problems/schejter/verify.sh
sh problems/balanced-splits/verify.sh
```

| Preprint | Scope of the computational checks |
|---|---|
| [76. Superpolynomial gaps between solutions in the Erdős–Moser equation](problems/erdos-moser-gaps/) | The analytic proof compares pairs of solutions. The verifier checks initial series coefficients and parameter counts. An isolated solution need not supply a second point. Finiteness remains open. |
| [77. Pairs of large prime divisors in the Erdős–Moser equation](problems/erdos-moser-shifts/) | The verifier checks the quadratic identities, exceptional case and exponents. The proof requires no computational assumptions. The condition is necessary for sufficiently large solutions. |
| [78. Minimum degrees and the edge deck](problems/edge-core/) | The verifier checks local equations in small cases. The proofs are combinatorial. The general edge reconstruction conjecture remains open. |
| [79. Stationary bias beyond the mixing scale](problems/markov-robustness/) | The program checks arithmetic and finite birth–death recurrences. The existence of the large cores and the asymptotic estimates are analytic. |
| [80. Robust hitting and cover times on four graph families](problems/walk-robustness/) | The finite tests concern currents, potentials and walk identities. The transfer argument and asymptotic estimates are analytic. |
| [81. A bounded-degree separation of walk thresholds](problems/bounded-separation/) | The graph need not be regular. The lower estimate uses the comparison in the companion paper. The finite checks do not establish the asymptotics. |
| [82. Robust hitting and fragile covering](problems/reverse-robustness/) | The limiting thresholds are derived analytically. The program checks finite instances of the estimates. |
| [83. Survival bounds for generalized Poisson branching processes](problems/galton-comparison/) | The sign lemma and iteration argument are analytic. The uniqueness calculation in the interval lemma uses the integer verifier and its interval reductions. |
| [84. Universal laws for independent sets in subcubic trees](problems/tree-deficits/) | The code compares counts on expanded trees with the three-state recurrences. It tests the approximation, sign claims and bipartite graph bounds. Unimodality remains open. |
| [85. Multiple illumination of Schejter's body](problems/schejter/) | The verifier checks both tables and three radius inequalities. The argument concerns a specific complex body. The general real illumination question remains open. |
| [86. Balanced splits of odd polygons with large total chord length](problems/balanced-splits/) | The proof for odd sizes from 15 onward uses two interval certificates. The smaller cases rely on the unrefereed work of Yorgancı and Codex cited above. The nine-cycle examples in the repository are separate from this proof. |

### Preprints 87–94

Run from the repository root. Use Python 3.11 or later with assertions enabled. Papers 88 and 94 need a 64-bit system with g++ supporting C++17. Paper 88 uses OpenMP. The last script accepts a worker count, here set to six. Its replay checks all four searches.

~~~sh
sh problems/kellner-gcd/verify.sh
sh problems/forbidden-ratios/verify.sh
sh problems/erdos-moser-lifts/verify.sh
sh problems/kellner-ratios/verify.sh
sh problems/hadwiger-matroids/verify.sh
sh problems/edge-degrees/verify.sh
sh problems/clique-cover/verify.sh
sh problems/c9-votes/verify.sh 6
~~~

| Preprint | Scope of the computational checks |
|---|---|
| [87. Counterexamples to Kellner’s gcd conjecture for consecutive power sums](problems/kellner-gcd/) | The Python script checks the two seed computations and the exact witness. The formal disproof is independent of the script. |
| [88. Forbidden ratios of consecutive power sums and prime-power coefficients](problems/forbidden-ratios/) | The C++ programs check the arithmetic, branch coverage and prime powers. The Python example handles one ratio separately. This leaves ratio 2 open. |
| [89. Lifting the Erdős–Moser congruences through every prime up to 5000](problems/erdos-moser-lifts/) | The program classifies all unit residues in the indicated range. The exponent can vary with the precision. |
| [90. Uniform bounds for integer ratios of consecutive power sums](problems/kellner-ratios/) | The small-prime examples use exact Bernoulli arithmetic. The general estimates are analytic. |
| [91. Illumination of symmetrized matroid bodies](problems/hadwiger-matroids/) | The proof uses a finite table of rational bounds. Matroid, multigraph and laminar tests check examples. |
| [92. Three consecutive degrees in edge reconstruction](problems/edge-degrees/) | The program tests graph replacements, the path rules and a family of examples. The proof is combinatorial. |
| [93. Cover time on dense weighted expanders](problems/clique-cover/) | The program checks occupation, capacity and transform identities on examples. The large-order estimates require the analytic proof. |
| [94. Signed votes and finite powers of the nine-cycle](problems/c9-votes/) | The C++ searches and reduction to votes are essential to the fourth-power upper bound. Replaying the search can take substantial time. |

### Preprints 95–101

Run from the repository root. Use Python 3.11 or later with assertions enabled. Papers 95 and 98 need a 64-bit system with g++ supporting C++17. Paper 95 uses OpenMP and runs the complete prime sieve. Paper 101 uses the direct lattice-count option.

~~~sh
sh problems/erdos-moser/verify.sh
sh problems/edge-reconstruction/verify.sh
sh problems/hadwiger-graph/verify.sh
sh problems/shannon-nine/verify.sh
sh problems/minimum-wiener-entropy/verify.sh
sh problems/median-radius/verify.sh
sh problems/rank-two-nonreal/verify.sh
~~~

| Preprint | Scope of the computational checks |
|---|---|
| [95. Divisibility and denominator digits in the Erdős–Moser equation](problems/erdos-moser/) | The C++ verifier checks the divisibility certificate and the excluded prime divisors. Python checks sizes and local identities. The analytic argument remains on paper. |
| [96. Edge reconstruction at average degree fifty-eight](problems/edge-reconstruction/) | The program tests finite tree instances, norms and constants. The general proof uses structural results in the cited Cogentic manuscript. |
| [97. Illuminating convex bodies with graph constraints](problems/hadwiger-graph/) | Integer tests cover small graph constraints and grid examples. The proof requires a condition on the supporting normals. |
| [98. The fourth and fifth strong powers of the nine-cycle](problems/shannon-nine/) | The finite enumeration treats three-dimensional codes from size 77 onward. Paper 94 gives stronger bounds with a different argument. |
| [99. Minimum Wiener entropy in trees and graphs](problems/minimum-wiener-entropy/) | Finite graphs and rational inequalities test parts of the argument. The proof gives no explicit threshold. |
| [100. Local descent for weighted centers of median graphs](problems/median-radius/) | The program checks small dimensions. The sharp asymptotic uses the unrefereed circuit lower bound of Kuhlmann, Oertel and Wengiel. |
| [101. Arbitrarily many nonreal zeros in rank two](problems/rank-two-nonreal/) | The verifier checks 28 exact Laguerre certificates and two sets of direct lattice counts. The asymptotic proof uses stationary phase and complex analysis. |

### Preprints 102–108

The first four papers concern Erdős 470(i). None settles the existence of an odd weird number. Read the proof in each paper along with the computational checks. Use Python 3.11 or later with assertions enabled and a 64-bit system with g++, GMP and GMPXX. Run these commands from the repository root. The first command downloads an external dependency at a specific Git revision. The driver checks its SHA-256 digest before import.

```sh
set -eu
work=$(mktemp -d)
curl -fsSL https://raw.githubusercontent.com/grp06/erdos-470/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/finite.py -o "$work/finite.py"
p=problems/erdos470-i
python3 -IB "$p/abundancy/check.py" "$work/finite.py" > "$work/bound"
diff -u "$p/abundancy/check.txt" "$work/bound"
sh "$p/largest/verify.sh"
sh "$p/squarefree/verify.sh" > "$work/squarefree"
diff -u "$p/squarefree/verify.txt" "$work/squarefree"
python3 -B "$p/squarefree/audit16.py" > "$work/audit"
diff -u "$p/squarefree/audit16.txt" "$work/audit"
sh "$p/squares/verify.sh"
for q in erdos536 erdos675
do
    python3 -IB "problems/$q/checks.py" > "$work/$q"
    diff -u "problems/$q/checks.txt" "$work/$q"
done
python3 -IB problems/erdos866/check.py > "$work/erdos866"
diff -u problems/erdos866/check.txt "$work/erdos866"
```

| Paper | What the programs establish |
|---|---|
| [102. A one percent bound for the excess of an odd weird number](problems/erdos470-i/abundancy/) | Two finite index bounds, pairing inequalities and cutoff calculations. The full proof also uses the written [arguments of grp06](https://github.com/grp06/erdos-470/tree/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound). |
| [103. The three largest prime factors of an odd weird number](problems/erdos470-i/largest/) | Three exclusions with two choices of filters and search order in one C++ implementation. Both runs rely on the same interval lemma. |
| [104. Squarefree odd weird numbers need at least eleven prime factors](problems/erdos470-i/squarefree/) | Deficiency and excess searches, offset triples and last-pair tests. The optional all-integer replay uses the same prefix enumeration. The proof invokes two lemmas from [paper 5](problems/erdos470-i/structure/cluster/). |
| [105. Odd weird squares with eight distinct prime factors](problems/erdos470-i/squares/) | Interval certificates and signed divisor-sum equations. The four rows characterize the primitive case. No solution of a row was found. |
| [106. Equal-weight divisor separation and LCM triangles](problems/erdos536/) | Finite probability identities, multiplicity bounds and examples. The asymptotic argument is in the manuscript. |
| [107. A quantitative sieve for squarefree returns](problems/erdos675/) | Polynomial inequalities and averages on finite spaces. The first-return and short-interval estimates rely on the written proof. |
| [108. Six summands and generalized Sidon sets](problems/erdos866/) | Small four-average equivalence tests and examples of both constructions. These tests do not certify the asymptotic estimates. |

### Preprints 109–117

Run from the repository root with Python 3.11 or later and assertions enabled. Papers 110 and 116 also require a C++17 compiler. The script for 110 compares the search output with the first six lines of the transcript. Run the separate Lean check above for the last two lines.

~~~sh
sh problems/erdos-moser-denominator/verify.sh
sh problems/c9-exchanges/verify.sh
sh problems/deck-components/verify.sh
sh problems/hadwiger-polymatroids/verify.sh
sh problems/giuga-count/verify.sh
sh problems/frankl-density/verify.sh
sh problems/borsuk-projectors/verify.sh
sh problems/odd-perfect-groups/verify.sh
sh problems/erdos-straus-forms/verify.sh
~~~

| Preprint | Scope of the computational checks |
|---|---|
| [109. Primes in the Bernoulli denominator for the Erdős–Moser equation](problems/erdos-moser-denominator/) | Python checks the unit counts and determinant identity on examples. |
| [110. A sharp radius of local optimality for products of nine-cycle codes](problems/c9-exchanges/) | Python checks 188 rational covers. C++ exhausts the one-cube cases used by the projection argument. |
| [111. Multisets and components in graph reconstruction](problems/deck-components/) | Checks the numerical thresholds, small actions and signed arrays for equality. |
| [112. Illumination of signed polymatroids](problems/hadwiger-polymatroids/) | Checks the rational expectation bounds and sample instances. |
| [113. Counting signed Giuga numbers by complementary divisors](problems/giuga-count/) | Checks the constants and local criteria. The analytic estimates remain on paper. |
| [114. A density gap for union-closed families](problems/frankl-density/) | Checks finite examples and rational constants. Existence of the density gap rests on the proof. |
| [115. Borsuk partitions of Hermitian matrices](problems/borsuk-projectors/) | Tests the cap inequalities. The sharp complex projector result in size three is due to Kang. |
| [116. High even exponents in odd perfect numbers coprime to fifteen](problems/odd-perfect-groups/) | Two independent C++ sieves must agree on the full weight table. Python verifies the tail estimates. |
| [117. A factorization-free batch test for the Erdős–Straus equation](problems/erdos-straus-forms/) | Checks the first batch method and the second method’s bilinear identities. The fast reporting step in the second method is theoretical. |

### Preprints 118–121

Run from the repository root with Python 3.11 or later and assertions enabled.

~~~sh
sh problems/renaud-compact/verify.sh
sh problems/giuga-scales/verify.sh
sh problems/erdos-moser-reciprocals/verify.sh
sh problems/hadwiger-signed/verify.sh
~~~

| Preprint | Scope of the computational checks |
|---|---|
| [118. Extremal union-closed families need not be compact](problems/renaud-compact/) | Classifies the small separating families. The unrestricted lower bounds and both witnesses also have Lean proofs. |
| [119. Prime gaps in complementary divisors of signed Giuga numbers](problems/giuga-scales/) | Checks all 801 rational matrix inequalities using integer arithmetic, plus the tail constants and final exponent. The counting and limiting arguments are on paper. |
| [120. Reciprocal squares and primes missing from the Erdős–Moser exponent](problems/erdos-moser-reciprocals/) | Tests local identities and small residue classes. The statements for large solutions rely on rational approximation to log 2. |
| [121. The paired bound for signed polymatroids](problems/hadwiger-signed/) | Checks the profile exclusions and remaining finite orders with rational arithmetic. The proof uses Sun and Vritsiou in low dimensions. |

### Preprints 122–129

Run from the repository root with Python 3.11 or later and assertions enabled. Paper 125 also requires g++ with C++17 support.

~~~sh
sh problems/collatz-tree-growth/verify.sh
sh problems/goldbach-twin-level/verify.sh
sh problems/deck-symmetry/verify.sh
sh problems/c9-cliques/verify.sh
sh problems/erdos-straus-profile/verify.sh
sh problems/frankl-stability/verify.sh
sh problems/odd-perfect-exponents/verify.sh
sh problems/borsuk-eleven/verify.sh
~~~

| Preprint | Scope of the computational checks |
|---|---|
| [122. The odd-step spectrum of Collatz inverse trees](problems/collatz-tree-growth/) | Checks the word formula on finite inverse trees and tests small correction steps. The limiting rates are written proofs. |
| [123. Goldbach and twin-prime alternatives at a fixed distribution level](problems/goldbach-twin-level/) | Checks rational inequalities, Euler factors and a Chebyshev example. No verification of the assumed distribution level is claimed. |
| [124. Alternating groups and graph reconstruction](problems/deck-symmetry/) | Tests small array counts, coefficient estimates and numerical inequalities. The reconstruction argument is a written proof. |
| [125. Clique covers and unique maximum codes in the nine-cycle cube](problems/c9-cliques/) | Enumerates clique covers using C++17. Python tests the examples, plane transforms and representatives. The product argument is on paper. |
| [126. Quasi-linear interval tests for unit fractions](problems/erdos-straus-profile/) | Compares the grouped tests and final marks with exhaustive finite checks. The bit bounds are analytic. |
| [127. Sharp stability for dense union-closed families](problems/frankl-stability/) | Tests missing rows, restoration, shadow bounds, perturbations and exact-size constructions. The compactness argument uses paper 114. |
| [128. Many exponents with no small prime dividing their successor in an odd perfect number](problems/odd-perfect-exponents/) | Tests cyclotomic residue classes and the sieve denominator on small examples. No explicit asymptotic threshold is claimed. |
| [129. Eleven sets for real projective three-space](problems/borsuk-eleven/) | Enumerates extreme rays and tests inner products using integers. The spectrum reduction is a written proof with partial Lean checks. |

### Preprints 130–135 and revisions of 103 and 105

The commands for 103 and 105 in the earlier section continue to apply. Version 2 of 103 changes the cutoffs and the interval certificate search. Its shell script also runs the four supplementary searches for the case of third prime 31 and a Python check on the ratios. Version 2 of 105 adds a Lean project and retains the computational files. The manifest preserves the hashes and publication times for both first versions.

Each link below leads to the instructions and dependencies for that paper.

| Paper | What the checks cover |
|---|---|
| [130. Prime pairs and the excess of an odd weird number](problems/erdos470-i/packing/) | Prime-pair tests, short divisor sums and two finite searches. Use the pinned external dependency and commands in the linked instructions. The unrestricted descent also uses written lemmas. |
| [131. Prime multiplicities and short lists for the two-unit divisor equations](problems/erdos470-i/multiplicity/) | Two searches for the prime-count bounds and rational checks on the constants. The argument for large least primes is analytic. |
| [132. Stabilization of weirdness along prime powers](problems/erdos470-i/carries/) | Lean checks stabilization, the special cases and the switch at exponent two. See the Lean section above. |
| [133. Excess five and the prime factors of odd weird squares](problems/erdos470-i/five/) | The linked instructions specify the hardware, arithmetic filters, reductions and exact checks. The deductions from the earlier four-row reduction are on paper. |
| [134. Subgraphs of minimum degree two on 21, 27, 33 or 39 vertices](problems/erdos614/) | Finite checks of cycle configurations and path lengths. The asymptotic bounds and stability argument are on paper. |
| [135. Thin additive bases with two representation bounds](problems/erdos1192/) | Small-group checks of the lifting and counting identities. The asymptotic construction is on paper. |

### Preprints 136–140

Run from the repository root with Python 3.11 or later and assertions enabled.

~~~sh
sh problems/prime-triples/verify.sh
sh problems/davenport-codes/verify.sh
sh problems/carmichael-converse/verify.sh
sh problems/giuga-rankin/verify.sh
sh problems/erdos-straus-packets/verify.sh
~~~

| Preprint | Scope of the computational checks |
|---|---|
| [136. Prime triples and the arithmetic derivative](problems/prime-triples/) | Tests collision identities, signed moments, square-root multiplicities and local factors. The limiting estimates are written proofs. |
| [137. Parity tests and dissociated columns](problems/davenport-codes/) | Enumerates the ternary profiles and their orbits. The classification uses this finite computation. The general group algebra bound is a written proof. |
| [138. A converse for Pomerance’s counting conjecture](problems/carmichael-converse/) | Tests stopping divisors, rough parts and product counts on finite examples. The analytic argument is on paper. |
| [139. Counting counterexamples to the Giuga primality test](problems/giuga-rankin/) | Checks reduced exponent arithmetic, recovery by congruences and a partition identity. No nonexistence assertion follows. |
| [140. An interval test for unit fractions without gcds](problems/erdos-straus-packets/) | Compares the modular iteration, candidate lists and final marks with direct search. The tests still use grouped divisibility. |

### Preprints 141–147

Run from the repository root with Python 3.11 or later and assertions enabled.

~~~sh
sh problems/cyclotomic-prime-factors/verify.sh
sh problems/frankl-extension/verify.sh
sh problems/borsuk-strips/verify.sh
sh problems/erdos-moser-nine/verify.sh
sh problems/collatz-inverse-cost/verify.sh
sh problems/ternary-prime-values/verify.sh
sh problems/hadwiger-absorption/verify.sh
~~~

| Preprint | Scope of the computational checks |
|---|---|
| [141. Small prime factors of cyclotomic values at primes in an arbitrary set](problems/cyclotomic-prime-factors/) | Tests residue counts, overlaps, random sieve weights and Bonferroni bounds. The analytic estimates and the threshold proof are on paper. |
| [142. Extending witnesses in union-closed families](problems/frankl-extension/) | Checks witness extensions, mixed traces and chains through dimension four. The limiting and minimax arguments are written proofs. |
| [143. Borsuk partitions with two side strips](problems/borsuk-strips/) | Verifies the arithmetic for fourteen dimensions on 41 intervals. The geometric argument uses prior contact and covering results. |
| [144. Nine missing primes in the Erdős–Moser equation](problems/erdos-moser-nine/) | Tests finite numerical inequalities and polynomial reductions. The argument uses the reciprocal bound from preprint 120. |
| [145. Prescribed gap statistics in Collatz inverse trees](problems/collatz-inverse-cost/) | Tests finite words and inverse trees. The entropy, limit and stationarity proofs are on paper. |
| [146. Almost all values of a ternary quadratic form over primes](problems/ternary-prime-values/) | Tests finite model identities, local factors and small representations. The limiting argument remains on paper. |
| [147. Absorption and spanning in signed polymatroids](problems/hadwiger-absorption/) | Checks 428 residual orders with exact arithmetic using the method of paper 121. The reduction depends on that paper. |

### Preprints 148–157

Run from the repository root with Python 3.11 or later and assertions enabled.

~~~sh
sh problems/derivative-collisions/verify.sh
sh problems/ternary-exceptional-set/verify.sh
sh problems/derivative-tree/verify.sh
sh problems/erdos-moser-overlap/verify.sh
sh problems/deck-pairs/verify.sh
sh problems/c9-fractional/verify.sh
sh problems/collatz-critical-tilings/verify.sh
sh problems/collatz-root-spectrum/verify.sh
sh problems/erdos-straus-all-numerators/verify.sh
sh problems/hadwiger-local/verify.sh
~~~

| Preprint | Scope of the computational checks |
|---|---|
| [148. Collisions of generalized arithmetic derivatives](problems/derivative-collisions/) | Tests signed prime assignments, descent construction, adjacent collisions and divisibility of input pairs. |
| [149. An exceptional set for a ternary quadratic form over primes](problems/ternary-exceptional-set/) | Tests the weights, congruence densities, character signs and exact-order grouping. No analytic estimate is verified by finite tests. |
| [150. Infinite chains for the arithmetic derivative](problems/derivative-tree/) | Checks the eight residue classes, 11,322 ternary and 1,222 binary edges and every initial deletion set on a 15-vertex tree. |
| [151. Shared divisors in the Erdős–Moser equation](problems/erdos-moser-overlap/) | Tests the local integer identities and checks the exponent comparisons exactly. |
| [152. Pairs and graph reconstruction](problems/deck-pairs/) | Tests the finite combinatorial reductions and estimates. The permutation group and graph arguments are written proofs. |
| [153. Fractional covers and product stability](problems/c9-fractional/) | Checks explicit alphabets and the count of 810 from the classification. The general completeness proof is on paper. |
| [154. Critical Syracuse laws and ternary tilings](problems/collatz-critical-tilings/) | Checks exact distributions, finite affine identities, and the three-gap criterion. This does not test forward convergence. |
| [155. Exceptional roots of Collatz inverse trees](problems/collatz-root-spectrum/) | Checks inverse words, concatenations, costs, window averaging and finite mixture identities. The asymptotic statements use preprint 145. |
| [156. Three unit fractions across all numerators](problems/erdos-straus-all-numerators/) | Compares the divisor rows with a direct search through denominator 101. The estimates for prime sums and bit complexity are proved on paper. |
| [157. Local constraints and illumination of signed polymatroids](problems/hadwiger-local/) | Checks the finite direction tables for three exceptional coordinates and selected inequalities, with finite tests of conditional sampling. |

### Preprints 158–163

Each link below leads to the instructions and dependencies for that paper.

| Paper | What the checks cover |
|---|---|
| [158. Excess fifteen and the prime factors of odd weird numbers](problems/erdos470-i/fifteen/) | Two direct searches and a continued fraction search with planted controls. The starting row depends on papers 105 and 133. The directory includes AVX-512F and GMP requirements. |
| [159. A mixed moment for the prime factors of shifted primes](problems/erdos470-i/shift/) | Two rational verifiers check the finite inequalities and integrals using the same knot table. The passage to prime statistics is analytic. |
| [160. Shifted primes and the excess of a weird number](problems/erdos470-i/pressure/) | Finite tests of constants and inequalities, plus the scoped Lean results above. The main coefficient uses the shifted-prime paper. |
| [161. Balancing divisors in two arithmetic congruences](problems/erdos470-i/balancing/) | Small solutions check the divisor bounds and model trajectories check the alternating choices. The counting argument is on paper. |
| [162. Prime pairs for almost-perfect bases](problems/erdos470-i/windows/) | Exact tests on an even almost-perfect base. The exceptional set estimate uses an external theorem about primes in short intervals. |
| [163. Weak quadratic tails and peak sizes for thin additive bases](problems/erdos1192-tail/) | Finite models check indicator moments, including repeated indices. The asymptotic construction and lower bounds are on paper. |

### Preprints 164–168

Each link below leads to the instructions and dependencies for that paper.

| Paper | What the checks cover |
|---|---|
| [164. Height bounds for odd weird squares of excess seven or eleven](problems/erdos470-i/height/) | Seven-prime searches, two bounded eight-prime searches, congruence certificates and residual cases. See the AVX-512F and GMP requirements in the directory. |
| [165. Short lists of divisors for rough weird numbers](problems/erdos470-i/cover/) | Exact local minima, family thresholds and sample progression counts. The prefix argument and the estimates for sporadic solutions use the references in the paper. |
| [166. A common divisor of divisor sums and a uniqueness theorem](problems/erdos470-i/shared/) | Finite examples of the determinant and local costs, with the Lean implications listed above. The prime distribution inputs are analytic. |
| [167. Odd exponents and large prime supports](problems/erdos470-i/oddpowers/) | Rational interval bounds and finite checks of the sieve algebra. The exponent depends on the shifted-prime and prefix estimates in preprints 159 and 160. |
| [168. Three prime factors above 31 in an odd weird number](problems/erdos470-i/boundary/) | Two integer searches at different precisions, positive controls and a Lean companion. Starts from Theorems 1 and 5 of version 2 of paper 103. |

### Preprints 169–170

Each link below leads to the instructions and dependencies for that paper.

| Paper | What the checks cover |
|---|---|
| [169. The third prime of an odd weird square on at most eight bases](problems/erdos470-i/third/) | Unbounded third-prime and exponent exclusions, fourth-prime intervals and planted equalities. See the directory for the AVX-512F and GMP requirements. |
| [170. A size bound for odd weird squares on eight primes](problems/erdos470-i/ninety/) | Bounded excess-eleven search using the preceding third-prime and exponent bounds. Includes a second calculation of every deferred prefix and each of six final obstructions. |

### Preprints 171–178

Run from the repository root with Python 3.11 or later and assertions enabled.

~~~sh
sh problems/derivative-squarefree/verify.sh
sh problems/erdos-straus-sharp-means/verify.sh
sh problems/relative-packing/verify.sh
sh problems/c9-mixed/verify.sh
sh problems/c9-directional/verify.sh
sh problems/deck-lifting/verify.sh
sh problems/erdos-moser-three-pairs/verify.sh
sh problems/hadwiger-stability/verify.sh
~~~

| Preprint | Scope of the computational checks |
|---|---|
| [171. Squarefree values of the arithmetic derivative](problems/derivative-squarefree/) | Checks congruences, the divisor selection, truncation, product bounds and finite identities. The analytic estimates remain written arguments. |
| [172. Sharp prime means for ternary Egyptian fractions](problems/erdos-straus-sharp-means/) | Checks parameter and matrix identities on finite examples. Neither the spectral bounds nor the sieve follow from these computations. |
| [173. A sharp threshold for graph expansion under relative fractional packing](problems/relative-packing/) | Enumerates local saturation cases, two pentagons and sample Kneser graph parameters. |
| [174. Mixed products of the nine-cycle with complements of cycles](problems/c9-mixed/) | Checks explicit constructions and exhaustively excludes the two upper-bound cases. Requires g++ with C++17 support. |
| [175. Directional intersections for the nine-cycle](problems/c9-directional/) | Checks the integer certificates from the archived rows. For complete regeneration use python3 -I verify.py –full inside the directory with GNU C++17 and BMI2. |
| [176. Alternating sections and reconstruction](problems/deck-lifting/) | Tests numerical inequalities, elimination examples, swaps and connected incidence multisets. |
| [177. Three prime pairs in the Erdős–Moser equation](problems/erdos-moser-three-pairs/) | Checks identities, local residues, the coefficient table, determinant examples and exponent comparisons. |
| [178. Illumination and the largest additive set](problems/hadwiger-stability/) | Tests 373,760 cases of the priority rule, code bounds and numerical thresholds. |

### Preprints 179–180

Run `sh verify.sh` in each listed directory with Python 3.9 or newer. These finite checks are separate from the written proofs.

| Paper | Checks |
|---|---|
| [179. Three primes at a divisor gap](problems/erdos470-i/ternary/) | Tests the divisor gap formula, the converse, 3,664 expansions and three synthetic positive controls. The actual products in these controls are deficient. |
| [180. The excess of a primitive weird number](problems/erdos470-i/excess/) | Tests prefix ratios and sums, repeated primes, random stopping counts, phases and a small example of consecutive sums. |

### Preprints 181–182

Run `sh verify.sh` in each listed directory with Python 3.9 or newer. These finite checks are separate from the written proofs.

| Paper | Checks |
|---|---|
| [181. Primitive weird numbers are sparse among primitive abundant numbers](problems/erdos470-i/relative/) | Tests index spacing, divisor layers, random stopping products and the odd squarefree construction. |
| [182. Thin rectangles on modular hyperbolas and three arithmetic congruences](problems/erdos470-i/inversebox/) | Tests determinants, three arithmetic functions, polynomial substitutions and the probability weights used on residue classes. |

### Preprint 183

Run `sh verify.sh` in each listed directory with Python 3.9 or newer. These finite checks are separate from the written proofs.

| Paper | Checks |
|---|---|
| [183. One odd prime in the divisor sum](problems/erdos470-i/single/) | Two scripts compare the height and index bounds, all 1,228 small prime supports and the repunit collision test. They verify the exceptional certificate at 31 and the small signed offsets. |

### Preprints 184–186

Run `sh verify.sh` in each listed directory with Python 3.9 or newer. These finite checks are separate from the written proofs.

| Paper | Checks |
|---|---|
| [184. Descent for primitive weird numbers of large excess](problems/erdos470-i/descent/) | Checks stopping rules, prime omissions, cutoffs, divisor ratios and exchanges of pairs. A separate test uses even bases and formal parameters to check the extension inequalities. |
| [185. Geometric sums of varying length and the rank of local divisor sums](problems/erdos470-i/localrank/) | Compares local ranks and valuation supports, verifies the arithmetic weights of the geometric sums and tests repeated square classes at length three. |
| [186. Odd powerful numbers with two odd primes in the divisor sum](problems/erdos470-i/powerful/) | Reconstructs the 3,758 triples, verifies short-vector certificates at three precisions, screens 306,778,532 pairs of lengths, and checks the small exceptional bases and an explicit representation. |

### Preprint 187

Run `sh verify.sh` in [the paper directory](problems/sharp-densities-gl3/) with Python 3.10 or newer. The script uses only the standard library, compares its output with the supplied transcript and exits on a mismatch.

| Paper | Checks |
|---|---|
| [187. Sharp densities in strong multiplicity one for GL(3)](problems/sharp-densities-gl3/) | Checks the sharp finite examples, all 66 pairs in a family of Heisenberg representations, two counterexamples to weaker criteria, a 24th-root grid and the GL(3,2) order counts. The analytic proof, the general equality theorem and the automorphic inputs require mathematical review. |

### Preprint 188

Run `sh verify.sh` in [the paper directory](problems/prime-disagreement/) with Python 3.9 or newer. The optional argument is the path to the pinned upstream challenge, as described in the paper README.

| Paper | Checks |
|---|---|
| [188. Prime degrees in refined strong multiplicity one](problems/prime-disagreement/) | Compares permutation counts, projective actions, torus orders and affine fixed points. The optional source check verifies a file digest and declaration locations. The proofs are written arguments. The general automorphic transfer assumes (P) and (D). |

### Preprints 189–190

Run `sh verify.sh` in each directory with Python 3.10 or later. Each program checks finite examples and needs only the standard library. The general arguments remain unrefereed.

| Paper | Checks |
|---|---|
| [189. Sharp trace densities for regular algebraic cusp forms](problems/regular-trace-densities/) | Tests the small-union lemma and the two-step stabilizer argument, including examples with distinct conjugate stabilizers. |
| [190. Simultaneous trace zero for elliptic curves and modular forms](problems/joint-trace-zero/) | Reconstructs central convolution on projective groups at five primes and checks 30 joint norm and density formulas. |

### Preprints 191–192

Run `sh verify.sh` in each directory with Python 3.9 or newer. The scripts use the standard library and compare the output with the recorded transcripts.

| Paper | Checks |
|---|---|
| [191. Local agreement of sums of Hecke characters](problems/borel-agreement/) | Counts all units modulo 91, compares 1,423,276 pairs of character lists, verifies 19 signed constructions and tests the support estimates. The all-rank induction is a written argument. |
| [192. Local factors and refined strong multiplicity one](problems/local-factors/) | Tests spectra in 72 Heisenberg cases and ten mixed degrees, all 168 elements in the primitive example and five diagonal grids. The general bounds and their arithmetic transfer require mathematical review. |

### Preprints 193–194

Run `sh verify.sh` from each paper directory with Python 3.10 or later. Both scripts use the standard library and compare the output with the supplied transcript. Keep the accompanying TeX file beside `main.tex` when rebuilding.

| Paper | Checks |
|---|---|
| [193. The Lang–Trotter average for products of two elliptic curves](problems/lang-trotter-average/) | Checks local matrix counts, trace distributions at one and two primes, the scaling identity and index-four character corrections. The asymptotics and the Galois image estimates require the written proofs. |
| [194. Small sums of two Frobenius traces](problems/lang-trotter-fixed-pair/) | Checks trigonometric identities, frequency exclusions and trace collisions in finite fields. The estimates for actual curves assume Hypothesis R. The model constructions are written arguments. |

### Preprint 195

Run `sh verify.sh` in the paper directory with Python 3.10 or later. The program checks finite examples and needs only the standard library. The general arguments remain unrefereed.

| Paper | Checks |
|---|---|
| [195. Sparse Euler products and the original Birch and Swinnerton-Dyer conjecture](problems/bsd-sampling/) | Checks 564 local factors, 20 vertical increments and shift determinants through degree 16. |

### Preprint 196

Run `sh verify.sh` in the paper directory with Python 3.10 or later. The script uses only the standard library and compares the transcript. Allow several hundred MB of memory for the largest group.

| Paper | Checks |
|---|---|
| [196. Prime zeros of Ramanujan’s tau function and projective character bounds](problems/lehmer-projective/) | Checks seven projective group norms by central convolution, local valuation formulas, determinant filters, trace congruences and placements of zeros. The general theorems require the written arguments. |

### Preprints 197–198

Run `sh verify.sh` in each paper directory with Python 3.9 or later. The checks use only the standard library. The analytic proofs remain unrefereed.

| Paper | Checks |
|---|---|
| [197. The Weyl–Schanuel law and Sato–Tate for the universal family of cusp forms](problems/weyl-schanuel/) | Tests last-row elimination through rank five, fixed rows of 40,446 matrices and 4,200 local inversion identities. |
| [198. The rank of the twists in a weak converse theorem](problems/converse-twists/) | Tests the twist thresholds, the three-variable Jacobian and the counts of archimedean factors. |

### Preprint 199

Run `sh verify.sh` in the paper directory with Python 3, SymPy 1.14.0 and mpmath 1.3.0. The script compares the output with the included transcript.

| Paper | Checks |
|---|---|
| [199. Quantum unique ergodicity on moving horocycles](problems/horocycle-que/) | Checks 366 interval counts, Hecke expansions through power 13, 110 moment exponents, angular integrals and Airy profiles. The asymptotic estimates require the written arguments. |

### Preprint 200

Run `sh verify.sh` in the paper directory with Python 3.10 or later. The program checks finite examples and needs only the standard library. The general arguments remain unrefereed.

| Paper | Checks |
|---|---|
| [200. Affine pair correlation and strongly distinct zeros of L-functions](problems/affine-zeros/) | Checks 36 Fourier moment identities, 300 affine iterations and 38,406 tests with repeated or shared targets. |

### Preprints 201–202

Run `sh verify.sh` in each paper directory using Python 3.10 or later. Paper 201 uses the standard library. Paper 202 also uses NumPy and SciPy. The finite checks do not certify the analytic estimates or the infinite constructions.

| Paper | Checks |
|---|---|
| [201. Recovering elliptic L-functions from short prime products](problems/prime-windows/) | Tests 42 prime cutoffs, local inversion, fitted variances, kernel frequencies, moving cutoffs and thresholding in finite noisy spectra. |
| [202. Half-space discrepancy for joint Sato–Tate moments](problems/angle-halfspaces/) | Checks 840 Fourier coefficients, 54 scale and normal combinations, four central excesses and 120 integration-by-parts comparisons. |

### Preprints 203–204

Run `sh verify.sh` in each paper directory with Python 3.10 or later and assertions enabled. The least-prime verifier uses the standard library. The prime-race verifier also needs `python-flint==0.9.0` and uses Arb at 105 bits. Both scripts compare their output with the accompanying transcripts. The analytic proofs and GRH assumptions are outside these checks.

| Paper | Checks |
|---|---|
| [203. The least prime in a progression and a sharp Fourier inequality](problems/least-prime/) | Checks the rational test integrals, three prime-count bounds and two brackets for the extremal equation. |
| [204. Positive lower density in the Shanks–Rényi prime number race](problems/prime-races/) | Checks 3,125 signed entries, ordering coverage, Hardy function signs, phase margins and scalar bounds. The integer relations among zero ordinates remain untested. |

### Preprint 205

Run `sh verify.sh` in [the paper directory](problems/k3-tate-twists/) with a C++17 compiler, Python 3.10 or newer and SymPy. The script recomputes ten finite-field point counts from the sextic and compares both computational transcripts with the supplied files.

| Paper | Checks |
|---|---|
| [205. Tate classes on Hilbert schemes of quadratic twists of K3 surfaces](problems/k3-tate-twists/) | Checks local equations and the Frobenius polynomial, 11,630 model bidegrees, 49 unrestricted minima, the sign identity through length 64 and the Hessian constants. The general cycle and limit arguments require mathematical review. |

### Preprints 206–207

Run `sh verify.sh` from each paper directory with Python 3.10 or later. Both scripts use the standard library and compare the output with the supplied transcript.

| Paper | Checks |
|---|---|
| [206. Recovering the local laws in vertical Sato–Tate](problems/ma-vertical/) | Certifies two Mellin zero disks by rational inequalities and tail bounds. The analytic arguments, including the Wasserstein estimate, are written proofs. |
| [207. Vertical Sato–Tate in short intervals of traces](problems/short-vertical/) | Checks complete character sums, translation maxima, matrix counts and shifted correlations. Theorem 1(3) and the exact asymptotics in Theorem 8 specify additional assumptions. |

### Preprints 208 and 209

Run `sh verify.sh` in each paper directory with Python 3.10 or newer. Both use the standard library. The finite tests cover the identities listed below. All prime-race probability results assume GRH and linear independence, and the analytic proofs have no Lean verification.

| Paper | Checks |
|---|---|
| [208. Unbiased prime number races and rigidity of limiting laws](problems/prime-race-rigidity/) | Enumerates normalized triples, checks congruence fibers and selected prime-power factorizations, and compares Gaussian angles with quadrant probabilities. |
| [209. Leaders and sharp thresholds in prime number races](problems/prime-race-leaders/) | Tests the conductor formula, congruence classes, entropy bounds, extremal constructions and Gaussian ordering calculations. The optional source audit locates the pinned challenge statements. |

### Preprint 210

Run `sh verify.sh` in the paper directory with Python 3, NumPy and SciPy. Add `--build` to check a temporary Tectonic rebuild. See [the audit](problems/cusp-random-waves/AUDIT.md) for the scope of each calculation.

| Paper | Checks |
|---|---|
| [210. Random waves high in the modular cusp](problems/cusp-random-waves/) | Checks 11,134 arithmetic identities, phase determinants, two-center sampling, the logarithmic fourth-moment coefficient and bounded Airy windows at orders 6, 8 and 10. These tests do not verify spectral limits. |

### Preprint 211

Run `sh verify.sh` in [the paper directory](problems/joint-gaps/) with Python 3.10 or newer. Both checks use only the standard library.

| Paper | Checks |
|---|---|
| [211. Simultaneous gaps at the symmetry point](problems/joint-gaps/) | Verifies four interval bounds by outward rounding and checks the trace identities on cycles of orders 6, 10 and 14. The checks cover finite calculations only. Theorem 1 uses GRH. Theorems 6 and 7 concern abstract random measures. |

### Preprint 212

In [Characteristic polynomial disagreement in degree fifteen](problems/degree-fifteen/), run `sh verify.sh` with Python 3.10 or later. Two integer computations reproduce the same seven rows from Section 7. Sections 8 and 9 exclude the rows by hand. The checks do not verify the representation theory or the conditional automorphic application.

### Preprint 213

Run `sh verify.sh` in the paper directory with Python 3.10 or later. The script uses only the standard library and compares the transcript.

| Paper | Checks |
|---|---|
| [213. Exact local traces and prime zeros in the weight-twelve Hecke recurrence](problems/exact-traces/) | Enumerates local trace fibres and scalar depths, tests character averages, and checks conductor projections, prime weights and exact lifts. The general theorems require the written arguments. |

### Preprint 215

[The largest modulus in a disjoint covering system with one repeated modulus](problems/hashimoto/hashimoto.pdf)

Run `sh verify.sh` in [the paper directory](problems/hashimoto/) with Python 3.9 or later. This checks the 395 lists, the formula and residue witnesses through 4,096 repetitions. The README gives the optional record-by-record comparison with the published Maple file. The two general theorems have proofs independent of the programs.

### Preprint 216

[Prime divisors in saturated disjoint covering systems](problems/beebee/beebee.pdf)

Run `sh verify.sh` in [the paper directory](problems/beebee/) with Python 3.9 or later. The transcript covers the explicit constants, small coset systems, the prime-exponent encoding, the graph inequality and direct checks of the conditional identities. The proofs are independent of the computations.

### Preprint 217

[Growth of restricted order and bounded-gap thresholds](problems/basis-growth/basis-growth.pdf)

Run `sh verify.sh` in [the paper directory](problems/basis-growth/) with Python 3.9 or later. Exact finite examples test conditional resampling, the weighted support replacement and the lower-bound construction. The asymptotic statements are proved mathematically and have no dependence on the program.

### Preprint 218

[Turán equality for the cross-polytopes in dimensions three and four](problems/cross-polytopes/cross-polytopes.pdf)

Run `sh verify.sh` in [the paper directory](problems/cross-polytopes/) with Python 3.9 or later. The checks cover orbit counts, residues, weights and sample quadratures. The three-dimensional examples include integer interval arithmetic and explicit tail bounds. The analytic proofs are independent of the numerical tests.

### Preprint 219

[Turán equality for operator norm balls](problems/operator-norm-balls/operator-norm-balls.pdf)

Run `sh verify.sh` in [the paper directory](problems/operator-norm-balls/) with Python 3.9 or later. The exact-arithmetic checks include the one-variable Laplace identity, determinant ratios for fractional powers, rectangular volumes and orbit Jacobians. The analytic proofs are independent of the finite tests.

### Preprint 222

[Superpolynomial chromatic numbers for congruent ball packings](problems/chen/chen.pdf)

Run `sh verify.sh` in [the paper directory](problems/chen/) with Python 3.8 or later. The script checks line incidences, forbidden-distance matrices, record reconstruction and parameter arithmetic. The asymptotic theorem is proved analytically.

### Preprint 224

[Supersaturation for Oddtown at and below the square-root scale](problems/oddtown/oddtown.pdf)

Run `sh verify.sh` in [the paper directory](problems/oddtown/) using Python 3.8 or newer. The proof uses a finite enumeration of rank inequalities in Section 4.6, reproduced by `basis.py`. Appendix A uses the arithmetic in `nine.py`. The remaining scripts check small examples and the arithmetic of the constructions.

### Preprint 225

[A common modulus in squarefree covering systems](problems/common-modulus/common-modulus.pdf)

Run `sh verify.sh` in [the paper directory](problems/common-modulus/) with Python 3.9 or later and a C++17 compiler. The integer computation is part of the proof. It checks the prime recursion, both overlap estimates and all 5,700 profiles on 950 assignments against the archived transcript.

### Preprint 226

[A five-letter word without weak abelian squares](problems/five-letter-walk/five-letter-walk.pdf)

Run `sh verify.sh` in [the paper directory](problems/five-letter-walk/) with Clang supporting signed 128-bit integers and Python 3.9 or later. The exact calculation is part of the proof. It covers the slopes and all triple boxes, including the 503 requiring arbitrary precision, and checks the word and eight Fourier projection intervals against the manuscript.

### Preprint 227

[Uniqueness of the maximum two-distance set in dimension 23](problems/two-distance-23/two-distance-23.pdf)

Run `sh verify.sh` in [the paper directory](problems/two-distance-23/) with Python 3.9+ and a C++17 compiler with GCC or Clang bit-counting builtins. The exact computations are part of the proof. They include the two-sphere and coordinate searches, a binary completion test and 9,280 rational inequalities.

### Preprint 228

[Two distances and isosceles triangles in dimension 24](problems/two-distance-24/two-distance-24.pdf)

Run `sh verify.sh` in [the paper directory](problems/two-distance-24/) with Python 3.9+ and a C++17 compiler supporting signed `__int128`. The exact computations are part of the proof. They include 69,918,852 root-plane profiles, binary linear algebra, 203 shell profiles and two implementations checking all eleven four-point certificates.

### Preprint 229

[Uniqueness of maximum two-distance sets in dimensions 22 and 24](problems/two-distance-equality/two-distance-equality.pdf)

Dimension 22 requires no computation. For dimension 24, run `sh verify.sh` in [the paper directory](problems/two-distance-equality/) with Python 3.9+ and a C++17 compiler supporting signed `__int128`. The proof includes 69,561,260 root-plane profiles, the binary two-mark lemma, 203 shell profiles and two implementations checking all eighteen four-point certificates.

### Preprint 231

[Covering subsets by consecutive letters of a cyclic word](problems/covering-cycles/covering-cycles.pdf)

The proofs require no computation. For exact examples, run `sh verify.sh` in [the paper directory](problems/covering-cycles/) with Python 3.9 or later. The four scripts check the Euler tours, cyclic slots, translated words and the strict linear construction, including signed crossings and the inequalities for nested levels.

### Preprint 232

[The measurable Steinhaus problem for periodic configurations](problems/steinhaus-periodic/steinhaus-periodic.pdf)

The analytic proof is on paper. Run `sh verify.sh` with Python 3.9 or later in [the paper directory](problems/steinhaus-periodic/) for the exact exponent checks and finite tests of the projection, profile, angular and band identities. A [transcript](problems/steinhaus-periodic/check.txt) is included.

### Preprint 233

[Two-distance and isosceles sets in fourteen dimensions](problems/two-distance-fourteen/two-distance-fourteen.pdf)

The [manuscript](problems/two-distance-fourteen/main.tex) gives a proof without computational steps. Its two even-dimensional arguments use different sample sizes. The one for dimensions 4 modulo 8 bounds the two-distance maximum by d(d+1)/2 + 1, which suffices for the isosceles result. See the [sources and scope](problems/two-distance-fourteen/PRIOR-WORK.md).

### Preprint 234

[Partial Steinhaus sets in three dimensions](problems/partial-steinhaus/partial-steinhaus.pdf)

Use `sh verify.sh` with standard Python 3.9 or later in [the paper directory](problems/partial-steinhaus/). The scripts test every unordered pair separately for each construction, count the symmetry candidates for eleven and check the formulas and tables. The degree theorem for all primes has a symbolic proof. These finite theorems leave Goldstein and Mauldin’s Conjecture 3.5 about sufficiently large primes open.

### Preprint 235

[The Gauss circle second moment in short intervals of integer radii](problems/gauss-windows/gauss-windows.pdf)

Run `sh verify.sh` in [the paper directory](problems/gauss-windows/) with a C++17 compiler supporting the standard special functions. The program checks disk counts at the first 100 integer radii and compares rolling sums with direct summation on 23,512 windows. The proof of uniform convergence is analytic. See the [proof audit](problems/gauss-windows/audit.md) for the checks and their limits.

### Preprint 236

[Nowhere-zero 5-flows on two classes of cubic graphs of oddness six](problems/five-flow-six/five-flow-six.pdf)

Run `sh verify.sh` with Python 3.9 or later in the [paper directory](problems/five-flow-six/). The script checks the cut table, terminal choices, boundary counts, walk inequalities and tree projections. It tests the flow construction on 80 graphs with specified factors. The general oddness-six case remains open. See [scope and sources](problems/five-flow-six/PRIOR-WORK.md).

### Preprint 237

[Failure of fixed-charge specific heat bounds for scalarized black holes](problems/black-hole-specific-heat/black-hole-specific-heat.pdf)

Run `sh verify.sh` in [the paper directory](problems/black-hole-specific-heat/) with Python 3, NumPy and SciPy. Shooting and boundary-value collocation independently reproduce the two violations at a common mass and charge. These floating-point tests illustrate the analytic proof. See the [audit](problems/black-hole-specific-heat/audit.md) for the hypotheses, prior work and limits of verification.

### Preprint 238

[Sharp bounds for winding currents on bidirectional Markov rings](problems/physics/winding-currents/winding-skewness.pdf)

Run `sh verify.sh` in the [paper directory](problems/physics/winding-currents/) with Python 3.9 or later, NumPy and SciPy. The scripts check 523 exact ring cases, 512 fourth-cumulant cases and specific witnesses. Numerical affinity crossings illustrate the analytic argument. See the [recorded output](problems/physics/winding-currents/check.txt).

### Preprint 239

[Schmidt attainment for the nonlocal stabilizer Rényi entropy of two qutrits](problems/physics/qutrit-magic/qutrit-magic.pdf)

Run `sh verify.sh` in the [paper directory](problems/physics/qutrit-magic/) with Python 3.10 or later and the included certificate.json. Integer arithmetic checks 45 polynomial identities over 9,144 monomials, 2,489 positive rational terms, the aligned formula and both endpoint remainders. See the [recorded output](problems/physics/qutrit-magic/check.txt).

### Preprint 240

[Sharp bounds for Hartman–Maldacena growth under the null energy condition](problems/physics/entropy-growth/entropy-growth.pdf)

Run `sh verify.sh` in the [paper directory](problems/physics/entropy-growth/) with Python 3, SymPy and mpmath. The script tests curvature identities in bulk dimensions four through six and samples the hyperbolic constructions. The result concerns the symmetric connected branch. See the [recorded output](problems/physics/entropy-growth/check.txt).

### Preprint 241

[Winding-current skewness under a Fano factor constraint](problems/physics/winding-fano/winding-fano.pdf)

Run `sh verify.sh` with Python 3.9 or later and SymPy in the [paper directory](problems/physics/winding-fano/). Symbolic checks include the constrained derivative and the finite-affinity comparison. The scripts compare cumulant formulas on 260 inputs and test 91,860 rate assignments by a separate transfer calculation. The general bounds are analytic. See the [audit](problems/physics/winding-fano/audit.md) and [recorded output](problems/physics/winding-fano/check.txt).

### Preprint 242

[Unbounded thermodynamic volume at fixed black hole mass](problems/thermodynamic-volume/thermodynamic-volume.pdf)

Run `sh verify.sh` in the [paper directory](problems/thermodynamic-volume/) with Python 3, SymPy, NumPy and SciPy. Exact checks cover selected identities, estimates and 15,161 spin tuples. Numerical checks recompute the equilibrium at nearby pressures and match observables across four-band examples. See the [audit](problems/thermodynamic-volume/audit.md) and [recorded output](problems/thermodynamic-volume/verification.txt).

## 5. Rebuilding PDFs from LaTeX Source

Every manuscript compiles cleanly with either Tectonic or pdfLaTeX (all references are embedded in each `.tex` file):

```sh
# With Tectonic
cd problems/<paper-dir>
tectonic -X compile main.tex

# Or with pdfLaTeX
cd problems/<paper-dir>
pdflatex -no-shell-escape -halt-on-error main.tex
pdflatex -no-shell-escape -halt-on-error main.tex
```

## 6. Review Status

All 242 papers are unrefereed preprints. Machine checks and Lean 4 formalizations verify only the explicitly specified theorems, recurrences, or finite certificates documented in each paper's `AI assistance and verification` section. Independent human peer review and complete literature/priority checks remain outstanding.
