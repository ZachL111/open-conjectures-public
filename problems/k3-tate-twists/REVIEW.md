# Internal review and prior work

**29 December 2026 · Tate classes on Hilbert schemes of quadratic twists of K3 surfaces · Public version 1**

## Scope

The review found no fatal mathematical gap under the hypotheses stated in the paper. It separated the arithmetic assertions from earlier geometric results. The first draft's family construction follows directly from invariant theory and now appears as an application in Section 6. Theorem 9 in this public version addresses the distinct quantitative question of limiting proportions. The explicit example, exact mixed criterion and mixed-length asymptotic are the principal candidate contributions. Priority remains subject to independent review.

| Claim | Mathematical assessment | Priority assessment |
|---|---|---|
| Theorem 1 | Passed under the full ground-field convention and the assumption on Hodge endomorphisms. | The triangular bound and geometric argument are prior. The exact correction and all-degree converse appear to be a short arithmetic refinement. |
| Lemma 2 | Passed. Extraction requires nondegeneracy on the determinant subspace. | Standard invariant theory and algebraic correspondences. |
| Proposition 3 | Passed. Nonfaithful divisor action is handled by taking its image. | Standard character averaging and polynomial interpolation. |
| Theorem 4 | Passed. Verified both local models, recomputed ten point counts and found a shorter proof of the endomorphism assertion. | The characteristic-five fibre is published. The simultaneous construction at five and seven and the three arithmetic thresholds are candidates for priority. |
| Theorem 5 | Passed. The extra parity cost is attainable even on an occupied size-one copy. | No matching sharp criterion found. The geometric distinct-part obstruction has precedents. |
| Corollary 6 | Passed including length one and empty relation sets. | Direct consequence of Theorem 5. |
| Proposition 7 | Passed with length zero permitted on unused factors. | Discrete optimization of the proposed criterion. |
| Corollary 8 | Passed for nonzero squarefree integers divisible by five, with repetitions. | Application of the common inertia sign. |
| First draft’s Theorem 9 | Passed. Derivable without Theorem 5. | An application of invariant theory. Related Kummer constructions are public. |
| Theorem 9 in the public version | Passed internal review of the trace sign, Gaussian constants and critical subsequences. | No matching statement located. The character formula and asymptotic method have precedents. |
| Proposition 10 | Passed as conditional. | A reformulation assuming the analytic multiplicity input. |

## Attacks on the argument

### 1. Descent and the correction

Project a fixed partition to one nonzero multidegree of the unit, divisor, transcendental and point summands. The connected monodromy group acts trivially on the first, second and fourth types and as the special orthogonal group on the third. The full action on the volume line is the determinant. An invariant in that sector therefore requires the divisor factor to contain the same quadratic character. Divisor positions of one size are symmetrized with each other. This explains the weighted product of symmetric powers in the correction.

Putting two volume positions in the same size fails because their transposition kills the alternating tensor. A divisor and a transcendental position can share a size. They are different summands of the symmetric algebra. This distinction is decisive at 211. The size-one unit, ample divisor and point realize every extra codimension from zero to twice the spare length. Nonvanishing uses a polynomial algebra. Replacing its multiplication by cup product would leave a gap.

In even dimension both types may occur in the same tensor degree. The reflection distinguishing them need not be an algebraic correspondence. The pairing part is already algebraic, so one can subtract it before extracting the volume. Complete reducibility gives a perfect pairing on the connected invariant space. The two reflection eigenspaces are orthogonal, so each restriction is nondegenerate. Pair contractions and antisymmetrization recover the volume. A finite trace descends an invariant class with rational or ℓ-adic coefficients. This makes no integral assertion.

The verifier separately integrates over both components of O(4). On the connected component use the two standard SU(2) representations in tensor product. Swapping factors represents the other component. A twisted element is conjugate to the product of the swap and an action on one factor, with eigenvalues z, z⁻¹, 1, −1. Half the difference of the two integrals selects the determinant. Across 1,445 bidegrees with five model divisor representations the support agrees for corrections zero, one, two, three and infinity. These tests make no assertion of geometric realizability.

### 2. The explicit example

The sextic is congruent modulo five to [Elsenhans–Jahnel, Example 1.6](https://arxiv.org/pdf/1006.1972#page=3) after the displayed coordinate change. The characteristic-zero equations differ. Confusing their Picard ranks would invalidate the paper. In the constructed lift the two components above the tritangent line are defined over the base. They have intersection matrix with diagonal −2 and off-diagonal 3, hence determinant −5.

The original check started from published traces. The new C++ computation starts from the sextic. Its last count is 95,367,474,609,376 over the field of 9,765,625 elements. It uses exact additive convolution, compares against direct summation through degree four and checks that the affine pair frequencies sum to the square of the field size. The bound of six times the field size keeps every convolution coefficient below the auxiliary modulus. A second run under undefined-behavior sanitization gave the same transcript.

Removing the two divisor eigenvalues and applying Newton identities yields the middle coefficient 5,859,375, forcing the positive reciprocal sign. The degree-20 polynomial is irreducible modulo 103. Its normalized fourth coefficient is −2/5. If a normalized root were a root of unity, irreducibility would make all of them algebraic integers, contradicting that coefficient. This independently bounds the geometric Picard rank at five.

At seven the affine singular ideal is exactly (x,y) and the other two charts exclude singularities at infinity. The lifted constant is 399, congruent to 7 modulo 49. The tangent cone is nondegenerate and the total space regular. These facts are needed for the inertia reflection in [Costa–Elsenhans–Jahnel, §2.5](https://arxiv.org/pdf/1610.07823#page=15).

The original large-prime certificate passed. The auxiliary prime is 61,787,838,410,341. The order of 103 modulo that prime is 20, and the last residue has constant coefficient 72. The shorter argument uses normalized Frobenius trace one. A permutation of the primitive idempotents of the connected commutant over the local field with no fixed point would force zero trace. A fixed idempotent acts as the identity by irreducibility. In this field a nonzero commutator difference would be invertible, impossible because reflection gives rank at most two. Thus the field acts faithfully on a one-dimensional eigenspace and is the scalar field. Irreducibility alone would not justify that conclusion.

The twist preserves the transcendental determinant in dimension 20 and changes the divisor difference to the required sign. The first determinant parts thus occur at 211 on the twist, 210 over the quadratic extension and never on the original over the rationals. None of these thresholds proves a failure of algebraicity.

### 3. Mixed products and the family construction

Parity on each twist counts all transcendental positions, including those used in pairings. The number of indices needing parity correction is even. Pairing these indices uses precisely one extra size-one position on each. Each inverse form and the volume are nonzero polynomials, hence so is their product. Testing only the sum of the capacities misses the boundary when individual lengths are triangular. At lengths (28,28,28) a relation of weight three works. A sole relation of weight one requires total length at least 85, attainable at (28,21,36). The balanced-allocation proof permits zero length on unused factors. Applying it to an externally fixed list of positive lengths requires the individual feasibility test.

The verifier checks 10,185 bidegrees with SO(3) weights independently of the optimizer, 49 unconstrained minima by enumeration, and selected rank-21 boundary cases. A shared nontrivial sign on inertia at five rules out all odd relations in Corollary 8. This uses the unique nontrivial quadratic character on tame inertia in odd residue characteristic.

**Direct derivation of the first draft’s Theorem 9.** For every proper subfamily the determinant characters are independent. Every invariant has even transcendental multiplicity on each distinct surface, so only pairings occur. On the full product taken once each, any nonempty permissible set of transcendental positions must include every surface. This forces the middle codimension. Insert one alternating tensor in 21 of them and pair the rest. Its algebraicity is equivalent to that of the volume by contraction. This argument uses no optimal threshold.

### 4. Theorem 9 in the public version

The result requires odd family size and a sole nonempty relation involving **all** twists. A unique singleton relation gives no determinant part at length one, and an even relation alone excludes every determinant part. The full hypothesis is essential.

Only all-even and all-odd parity patterns survive the finite action. The diagonal SO(21) integral keeps connected invariants and an extra circle selects the total middle degree. The trace of the covering involution separates the dimensions of the two local summands. After changing the sign of the generating variable its coefficients are strictly positive. This determines the larger summand for every length.

For lengths at least two, adjacent circle weights and the standard or symmetric-square orthogonal representation exclude every absolute maximum outside the identity. In SO(21) the negative identity is absent. At length one the inactive group must be integrated out separately in each summand. With a positive limiting proportion of length-two factors, those terms give uniform Gaussian domination and exponential decay away from the identity.

Direct enumeration of the circle and rotation weights recovers dimensions (3,21) and (240,84). The two normalized curvature coefficients are (0,2/3), (1/21,0), (23/240,1/20) and (1/21,1/2). The orthogonal group contributes 210 dimensions and the grading circle one. This gives the exponent 105 on the orthogonal ratio in the constant. The program tests the sign identity through length 64 and the Hessian ratios by exact rational arithmetic. The limiting argument itself is mathematical.

Every proportion in the unit interval is attainable along suitable subsequences. Fixing the number of squares by rounding down at the critical slope would give only a restricted interval. To obtain each interior limit one must choose the integer offset as well as the odd subsequence. Perturbations of order the square root of the number of factors give the endpoints while keeping the same limiting slope.

### 5. Analytic scope

The [proposed Langlands statement](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L24240-L24272) counts composition factors. Semisimplicity is needed to turn that count into fixed dimension. The numerical rank comparison uses both complementary codimensions. If cycles span both spaces, duality on invariants gives a full-rank matrix of rational intersection numbers. Conversely a deficient cycle image cannot have full numerical rank. The claimed pole order still requires the analytic hypothesis. This review checked the pinned statement and definitions, without replaying the Lean development. No general Tate or Hodge conjecture has been resolved here.

## Where the proposed result differs from earlier work

| Earlier source | Consequence for the novelty assessment |
|---|---|
| [Bhattacharjee, Mandal and Bhattacharya, source at a1c27fc](https://github.com/anaxia-research/H8/blob/a1c27fc29f5f74458ca2b8f4d2f24e38f1b2eaf8/tex/sections/11b_closuregraph.tex#L331-L355) | The geometric threshold d(d+1)/2 and the equivalence at that threshold already appear here. The proof also uses equal-part symmetrization. The rank-21 cutoff of 231 is prior work. |
| [rStation 226, Theorems A and C](https://rstation.ai/problems/hodge_conjecture/papers/226) | Gives a geometric bound by codimension and a product version. The draft makes no priority claim for the geometric inequality involving the distance from the two ends of cohomology. |
| [rStation 109, Theorem 4 and Corollary 4.3](https://rstation.ai/problems/hodge_conjecture/papers/109) | Discusses the Galois action on the determinant motive and twists of a Kummer surface. The Galois sign itself is known. |
| [Costa, Elsenhans and Jahnel](https://arxiv.org/abs/1610.07823) | Supplies determinant independence of ℓ, the reflection calculation and the double-plane twist rule. |
| [Elsenhans and Jahnel, Example 1.6](https://arxiv.org/pdf/1006.1972#page=2) | Supplies the rank-one surface in Section 6 and the characteristic-five fibre used in Section 4. The two characteristic-zero models have different Picard ranks. |
| [Zheng, quartic pencil](https://hexagonmath.org/2612.07734v1) and [Goel, high Picard rank](https://hexagonmath.org/2612.05380v1) | Give results for specified geometric families. Picard rank one alone is not a novelty claim. |
| [Pineda Montoya, §9.5](https://hexagonmath.org/pdf/2612.03735v1#page=39), [related determinant test](https://hexagonmath.org/pdf/2612.03732v1#page=19) and [mixed products](https://hexagonmath.org/2612.04019v1) | Related finite tests, motivic arguments and product results. The present question asks exactly when a signed class occurs under a specified full Galois group. |
| [Li, finite detection](https://hexagonmath.org/2612.02647v1) | Concerns a K3 surface over a finite field. The base fields of the present assertions are number fields. |
| [OpenAI, withdrawn manuscript](https://github.com/openai/math/blob/main/preprints/The-rational-Hodge-conjecture-for-products-of-K3-surfaces-October-4-2026/README.md) | The authors withdrew their general product claim on 6 October 2026. No part of its proof is used here. |
| [Tang–Zou, Corollary 1.5.2](https://arxiv.org/pdf/2602.19835#page=5) | Combined with rStation 226, Theorem A, already yields the fixed-field assertion when the smaller codimension is below the triangular bound. |
| [Saller, GitHub summary](https://github.com/sallerk/HC-k3-rm-powers/blob/0a02bedf6d599d9b6dde884c6eb76bcdeccf7d71/README.md) | Describes the distinct-part test for products of unequal Hilbert lengths in the real multiplication setting. The comparison uses the repository description. The Zenodo text was inaccessible in this search. |
| [rStation 107, Theorem D](https://rstation.ai/problems/hodge_conjecture/papers/107) and [Pineda Montoya, Theorem D.3](https://hexagonmath.org/pdf/2612.04019v1#page=59) with [GitHub source](https://github.com/sapinedamo/Hodge-Tate/blob/64fe2c1528e24ad3d63648d8a47d372691970463/papers/12-mixed-products/main.tex#L2369-L2441) | Arbitrarily large Kummer families support middle classes beyond those generated from proper subfamilies. Their algebraic classes and potential Tate or Hodge settings differ from the fixed-field question for twists. |
| [Zhang](https://arxiv.org/abs/1301.6129), [Zhan](https://arxiv.org/abs/1907.03330) and [Baird](https://arxiv.org/abs/2311.16287) | Cohomological characters and fixed loci of Hilbert schemes have a substantial literature. The covering involution trace is established machinery. |
| [Stolz–Tate](https://arxiv.org/abs/math/0610720) and [Franks–Walter, Proposition 3.1](https://arxiv.org/pdf/2004.14872#page=7) | Haar-integral asymptotics and growth of invariant tensors are classical inputs. The mixed arithmetic ratio, its constant, and the critical-slope interval require additional calculations. |

### How far the closest results go

[Zhan, Theorem 1.1](https://arxiv.org/pdf/1907.03330#page=2) provides the equivariant Hilbert scheme framework. After the arithmetic decomposition, the fixed-length growth is close to [Franks–Walter, Proposition 3.1](https://arxiv.org/pdf/2004.14872#page=7). For the latter comparison take the normalized identity in the endomorphisms of one representation, with the compact group acting by left multiplication. Its matrix coefficient is the normalized character. The vanishing of the infinitesimal trace and the absence of nontrivial scalar actions on the active group give the relevant hypotheses. The paper includes the direct integral proof.

[Stolz–Tate](https://arxiv.org/pdf/math/0610720#page=2) treat regular irreducible representations of compact connected semisimple groups. [Postnova–Reshetikhin](https://arxiv.org/pdf/1812.11236#page=2) treat large products for simple Lie algebras. The approximation after localization is a standard application of Laplace's method, including its [varying-phase form](https://arxiv.org/abs/1502.03266). For the mixed formula one must select the two admissible parity patterns over the ground field, impose total middle degree via a circle, compute the two Hessians for varying length proportions and compare the resulting constants. The continuum of limits then uses integer offsets at a common irrational slope. No earlier result giving this arithmetic formula or its critical-slope consequence was located.

### Search coverage and limitations

The review searched the web, arXiv full text, Hexagon, rStation, GitHub repository metadata, READMEs, commit messages and selected TeX sources. It checked the [Open Conjectures index](https://github.com/ZachL111/open-conjectures-public/blob/4a9cd84708ff62c3976c5deec28de4588bffb26d/README.md) and inspected related repositories on real multiplication, Chow detection, small transcendental dimension and Hodge experiments. Searches included these combinations.

- K3, Hilbert schemes, determinant, Tate classes, quadratic twists, Galois action, arithmetic thresholds, 210, 211 and 231
- Transcendental determinant, K3 powers, volume, proper subfamilies, Kummer cycles, mixed products, odd relations, geometric Picard rank and the Néron–Severi action
- Orthogonal tensor invariants, asymptotic multiplicities, compact group character integrals, Hilbert squares, involution traces, middle Tate dimensions and limiting proportions

Some GitHub searches were initially rate-limited. The main targeted commit searches were rerun successfully. Some supplementary searches used web indexing. Repository and commit searches cannot inspect all unindexed code, all versions, private manuscripts or equivalent formulations. No search can prove independence. Statements in recent research repositories are relevant to priority even when their proofs have yet to receive independent review.

The review was performed by OpenAI Codex with separate adversarial passes. No independent human referee or formal proof has certified the results.
