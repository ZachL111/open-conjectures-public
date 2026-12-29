# Prior work and scope of the search

Research log · 29 December 2026

This paper studies a **sharp primitive version of Ramakrishnan’s refined strong multiplicity one conjecture in varying prime degrees**, together with the corresponding question for complete local factors. The general lower bound is already a known implication of Ramanujan. The draft uses the proposed Langlands correspondence only for the automorphic transfer in Section 9.

## Closest overlaps

| Source | Overlap and consequence for the draft |
|---|---|
| [Walji, A conjectural refinement of strong multiplicity one for GL(n)](https://arxiv.org/abs/1812.11232) | Section 1 states the trace problem, the general bound, its dependence on Ramanujan and the degree-three prediction. The general second-moment argument is background. |
| [Martin and Walji, Acta Arithmetica 179](https://doi.org/10.4064/aa170120-1-5) · [published text](https://www.impan.pl/shop/en/publication/transaction/download/product/92250) | Theorems 1.3 and 1.4 cover the small ranks and the rank-one group calculations. Corollary 1.5 already gives the upper construction $2/q$. On page 279 the authors suggest convergence to zero. They phrase it as a suggestion. The lower limit zero already follows from their work. Corollary 3.6 requires a condition on minimal lifts that fails for the centerless simple lifts used here. |
| [Grenfell, Trace disagreement in fixed degree](https://github.com/macklpgr/trace-disagreement/blob/14d201acd7fbc92cc14dc6fd3478d580d8237ed8/paper/main.tex) | Same-day GitHub draft. Sections 1–4 cover scalar reduction, attainment, strict divisibility and the compact spectrum in terms of finite data. Sections 6–9 treat arithmetic realization, prime degree with an infinite projective image and a conditional application in degree three. Those conclusions and the tensor argument are credited. The present calculation evaluates the finite primitive terms as the prime degree varies. |
| [Mattioni, Hexagon 2612.10013v1](https://hexagonmath.org/2612.10013v1) · [companion repository](https://github.com/ing-mattioni/four-prime-comparisons) | Preprint dated 28 December 2026 and repository dated 29 December. These cover degree two and related prime comparisons. The present classification starts above degree 23. |
| [Frobenius traces and joint Sato–Tate estimates](https://github.com/yanshaoqwq/gln-corollaries) | Related finite examples distinguish trace matching from matching coefficients of local factors. The distinction itself is established background. |
| [Rajan, On strong multiplicity one for ℓ-adic representations](https://repository.ias.ac.in/38317/1/2-PUB.pdf) · [component formula, Section 4](https://arxiv.org/abs/math/0410387) | The general Galois bound and the passage from polynomial conditions to component counts are prior results. |
| [Dixon and Zalesskii, 1998](https://doi.org/10.1112/S0024610798005778) · [2008 correction](https://doi.org/10.1112/jlms/jdm103) · [author copy](https://people.math.carleton.ca/~jdixon/Correction-PrimitGrp.pdf) | The correction adds cases where the socle acts imprimitively. Definition 1 explicitly excludes the relevant additional degrees. The original list alone would be insufficient. |
| [White, Character degrees of extensions of PSL₂(q)](https://www.math.kent.edu/~white/papers/autpsl2.pdf) | Used to distinguish the diagonal outer automorphism and the two half-degree models. |

## What remains to assess for originality

The proposed new content comprises the sharp lower bounds uniform over all primitive groups at the retained primes, the upper limit $(1-e^{-1})/2$, the explicit trace and characteristic-polynomial lists below one half, and the consequences of these evaluations. The arithmetic transfer uses established or explicitly hypothesized mechanisms. The prime-degree upper limit contradicts the convergence suggested in 2017, while convergence in density among the integers is consistent with the small examples.

No matching proof of these evaluations surfaced in the material searched. This does not certify priority. A preprint can be indexed late, use different terminology, or be visible only on a branch or in an attachment.

## Search coverage

The search combined general web results, arXiv metadata and full-text literature search, publisher and author copies, recent preprint platforms including Hexagon, and GitHub repository, README and source searches. The candidate screen included the [OpenAI math collection](https://github.com/openai/math), proposed consequences of the new Langlands repository and other circulated proof claims. The comparisons above record the closest hits. A final search revisited the prime-degree and below-half statements specifically.

Representative search expressions included the following.

- “Ramakrishnan” with “refined strong multiplicity one”, “density”, “Ramanujan”, “proof” and “Langlands”
- “Martin and Walji”, “distinguishing finite group characters”, “primitive characters”, “matching density” and “prime degree”
- “trace disagreement”, “trace disagreement spectrum”, “primitive pairs”, “below one half” and “characteristic polynomials”
- “Dixon Zalesskii”, “finite primitive linear groups of prime degree”, “correction” and “imprimitive socle”
- GitHub README searches for “trace disagreement”, “Martin and Walji” and the combination of “Ramakrishnan” with “multiplicity one”, followed by inspection of the relevant repositories

Searches were limited to accessible material. Public search does not cover every repository or unpublished manuscript. Some requests were rate limited, and targeted GitHub searches were repeated. The same-day Grenfell manuscript demonstrates why a search confined to published work would have missed a close overlap.

## Dependency on the Langlands repository

[constantterm/gln at 2e2c0bfdd88e](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474) supplies the model for (P) and (D). Section 9 gives the exact source locations. The [MIT verification record](https://math.mit.edu/~drew/gln/) distinguishes checking a formal proof of the challenge from assessing the meaning of the challenge statements. The manuscript retains that distinction. In particular it uses weighted logarithmic distribution, without assuming natural equidistribution for every joint parameter.

The independent review still needed concerns both the original mathematics of the preprint and the interpretation of the upstream formal statements.
