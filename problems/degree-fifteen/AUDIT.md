# Proof and source notes

## Scope of the priority search

The comparison concerns **all coefficients** of the characteristic polynomial for arbitrary inequivalent irreducibles of the same degree. The trace can agree when the full polynomials differ. The improvement under study is specific to the first degree divisible by two distinct odd primes, together with a finite reduction in every such degree.

The search covered arXiv, mathematical papers and publicly indexed GitHub results for refined strong multiplicity one, distinguishing finite group characters, matching densities, characteristic polynomial agreement, local Euler factors, degree 15, the fractions 1/225 and 1/270, and bounds for support of translates. Some GitHub code queries were rate-limited. The comparison below records the closest results located. No priority guarantee is implied.

| Source | Comparison |
| --- | --- |
| [Local factors and refined strong multiplicity one, preprint 192, Theorem 1](https://github.com/ZachL111/open-conjectures-public/blob/2a954687a40f8110c10434c6c0eafecc3037f308/problems/local-factors/main.tex#L103-L124) | With largest prime 5 and two odd prime divisors, the stronger of its two lower bounds gives $5/(6\cdot 225)=1/270$. Section 2 of this paper restates the incidence argument so the additional rank constraints can be checked separately. |
| [Martin and Walji](https://arxiv.org/abs/1607.07586) | The general trace benchmark $1/(2n^2)$ gives 1/450 in degree 15. Their results on special classes of characters do not supply the all-pairs claim used here. |
| [Goldstein, Guralnick and Isaacs](https://arxiv.org/abs/math/0310169) | Their support and translate-dimension method motivates the incidence count. The matrix argument uses a bound of five points on each projective line and also controls the span of several translates. |
| [Rajan](https://arxiv.org/abs/math/0210235) | The implication from Ramanujan to the usual density threshold is prior work. This paper claims no priority for that implication. |

## Where the arithmetic enters

1. Below the threshold, trace disagreement and full polynomial disagreement coincide. Agreement is preserved by all powers. The trace support is therefore closed under taking roots.
2. The line bound and rank argument apply before setting $n=15$. The quotient in Theorem 2 divides out only those elements acting as the **same** scalar in both representations.
3. In degree 15 the defect and prime-part lemmas constrain each minimal prime set separately. Both programs check nesting **before** using uniqueness of the minimal set. Neither assumes that the first candidate is the actual set.
4. The initial rank box contains 12,705 pairs. After the rank, defect and parity tests 891 remain. Only 16 pairs admit a candidate section, with 36 section choices. The residual tests leave seven rows.
5. The seven rows require three arguments. For support size 10 a norm in the sixth cyclotomic field gives a contradiction. For sizes 340 and 680 a normal subgroup of order seven gives an incompatible lower bound. For size 230 the vanishing of the two virtual characters from squaring and cubing forces both projected ranks to be at least five, contradicting the average rank bound.

The two programs use the same mathematical restrictions. Agreement tests their implementation and cannot detect a false common lemma.

## What the Langlands source would have to supply

The last application uses a pair of irreducible unitary coordinates on **one** compact group, simultaneous Satake multisets and Haar means weighted by $\log Nv/Nv$. The relevant source is pinned to [constantterm/gln at 2e2c0bfdd88e](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474). Links below distinguish the target statements in Challenge.lean from declarations in Results/Main.lean.

* The [first declaration](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L127-L130) includes the [function-to-object comparison](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L22818-L22855). The classical input must satisfy the [cusp function predicate](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L3947-L3955) and the [Hecke normalization for every elementary symmetric function](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L3961-L3979).
* The [parameter declaration](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L157-L168) leads to [one datum and a correspondence](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L23120-L23133). Both parameters must use that same datum. Distinct classical forms are distinguished by ordinary strong multiplicity one once the matching of spectra holds.
* The [third declaration](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L178-L188) supplies Name.OverField for that datum. Its [Sums component](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L25540-L25542) includes [one Frobenius choice, simultaneous spectra and Chebotarev for the family](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L25449-L25455). The normalization premise is attached to untwistedness. The [logarithmic distribution field](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L25417-L25425) already uses [the mean needed for J](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L25347-L25348).

These pointers record a check of the statements. We did not replay the upstream kernel checks or formalize the identification of classical inputs. The paper makes the automorphic implication conditional on J. The arithmetic verifiers require no Langlands source files.
