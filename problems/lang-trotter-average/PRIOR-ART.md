# Research and priority notes

Search cutoff 29 December 2026. These notes record the closest results located and the comparisons that determined the scope of the two papers. The search found no matching public proof of the three product trace-sum predictions in the ranges given here. This search cannot certify priority. A proof with different terminology, an unindexed manuscript, a recent upload, or a more general theorem could change the assessment.

[Family paper](README.md) · [Fixed-pair paper](../lang-trotter-fixed-pair/README.md)

## Choice of problem

The initial screen included automorphic strong multiplicity one, joint Sato–Tate, individual Fourier coefficients and trace counts. The pair form of Lang–Trotter has a specific connection with tensor-product L-functions and an explicit published formulation against which partial results can be tested. The main risk is a change of quantifiers. Fixed curves, variable curves, two separately prescribed traces, a single prescribed sum and a growing band of sums are five different problems.

## What was taken from the Langlands repository

- [constantterm/gln at revision 2e2c0bfdd88e](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474). The relevant declaration is [Results/Main.lean, lines 132–138](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L132-L138). Its pair assertion is defined in [Challenge.lean, lines 22055–22073](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L22055-L22073). Specialize to the two symmetric powers in unitary normalization and inspect the tensor local parameters. The uniform dependence on their two degrees must still be derived.
- [Andrew Sutherland’s verification page](https://math.mit.edu/~drew/gln/) explains the scope of the independent Lean checks. Even a successful proof check requires a separate mathematical review of the specification. The review covered the declarations and the verification report. It did not include rebuilding the Lean development or certifying the proposed correspondence.
- The needed analytic assertion also appears in [Wenxuan Chen, Theorem 1.3 and Lemma 13.2](https://hexagonmath.org/pdf/2612.04694v2) and related claims in the [OpenAI mathematics repository](https://github.com/openai/math/blob/main/preprints/The-Birch-and-Swinnerton-Dyer-conjecture-for-abelian-varieties-over-number-fields-December-25-2026/build/main.tex#L6902-L6912). The fixed-pair paper explicitly assumes R. The family paper uses none of these new claims.

## Trace sums in families

| Source | Comparison |
| --- | --- |
| [H. Chen, N. Jones and V. Serban, arXiv:2006.11269](https://arxiv.org/pdf/2006.11269) | Conjecture 1.0.5 treats a nonzero trace on a fixed product. In the [journal edition](https://doi.org/10.1007/s11139-021-00543-3), Remark (iv) after Theorem 1.0.6 discusses zero. The end of §2.4 on pp. 401–402 separately anticipates the mean, normal order and the average of individual constants. The examples on p. 411 agree with our direct counts for valuations one and two. Section 6 of the family paper details why its proof uses the defining counts. |
| [A. Akbary and J. Parks, arXiv:1711.00176](https://arxiv.org/pdf/1711.00176) | Each of two traces is fixed. Summing fixed-target asymptotics over a range growing with p needs uniform estimates. |
| [C. David, D. Koukoulopoulos and E. Smith, arXiv:1510.05935](https://arxiv.org/pdf/1510.05935) | Theorem 4.2 is the analytic input. Proposition 4 of the family paper is an application with variables p and t. The two discriminants coincide at T = 0. The main term uses one common determinant. This step is particularly close to the general theorem. |
| [Banks and Shparlinski](https://arxiv.org/abs/math/0609144) and [Cochrane and Shi](https://www.math.ksu.edu/~cochrane/research/xyequvmodm.pdf) | Earlier small-box change of variables and the fourth-moment inequality. We keep a squared norm after projecting onto trace tuples and apply it a second time at a modulus with two prime factors. |
| [N. Jones, Averages of elliptic curve constants](https://homepages.math.uic.edu/~ncjones/avgconstants.pdf) and [Pairs of elliptic curves with maximal Galois representations](https://homepages.math.uic.edu/~ncjones/serreproducts.pdf) | The first studies constants for single curves. The second supplies the large sieve and Serre pair criterion. Its height family does not directly give arbitrary rectangular boxes. Theorem 8 uses two one-parameter slices and [Lombardo’s index theorem](https://arxiv.org/pdf/1501.04600). |
| [Hamakiotes, Lee, Mayle and Wang, arXiv:2603.24915](https://arxiv.org/pdf/2603.24915) | A close precedent for moments of constants for Serre pairs, concerning coprimality of reduction group orders. Compare their §6 with the signed determinant factors in Lemma 11. |
| [Baier and Jones, arXiv:0801.3946](https://arxiv.org/pdf/0801.3946) | A refinement and averaging of constants over trace targets for one curve. Compare Theorem 2 for open joint images, exceptional primes and zero. |

[Cojocaru, Grant and Jones](https://homepages.math.uic.edu/~ncjones/co-gr-jo5.pdf) study maximal images in one-parameter families. The uniformity in the two fixed coefficients in Lemmas 9 and 10 is important for the application here.

## Fixed curves and what was already known

- [Peng-Jie Wong, Theorem 1.11](https://www-math.nsysu.edu.tw/~pjwong/stuff/RefinementsSMO.pdf) already has exponent 5/6 for equality of the two traces up to sign under mixed GRH. For fixed forms the saving is a factor (log x)^(1/3) in the denominator. His hypothesis needs a smaller set of powers. The fixed-pair paper studies the logarithmic factor under R, nonzero fixed sums, a growing window, and obstructions to better exponents from separate character bounds. No priority claim is made for 5/6.
- [Cojocaru and Wang, Theorem 1](https://arxiv.org/pdf/2205.15192) give bounds under Dedekind GRH for trace sums on products. [Cojocaru, Hinz and Wang, Theorems 1 and 3](https://doi.org/10.1112/blms.13091) treat common Frobenius fields and linear relations. Their stronger exponent with additional hypotheses including pair correlation is an important distinction.
- [Amri, Theorem 4.1](https://arxiv.org/pdf/2211.10523) uses a conjectural Chebotarev–Sato–Tate error. [Thorner](https://arxiv.org/pdf/2404.06482) and [Kumar, Kumari and Mishra](https://arxiv.org/pdf/2604.17532) concern effective joint distribution. The passage from fixed intervals to thin strips and then to an individual integer needs separate estimates.
- [Grenfell, Sharp box discrepancy from joint Sato–Tate moments](https://github.com/macklpgr/joint-sato-tate-moments/blob/0c9f02d3ee25a696b20492c2a95856c944b10a71/paper/main.tex) is a close GitHub comparison for the abstract moment problem. The geometry and arithmetic constraints in the fixed-pair paper differ. The two obstruction theorems there also differ from one another. The integer sequence need not satisfy the finite-group tests, and the abstract measure need not come from integer traces at primes.

[Pham, Theorem 1.3](https://hexagonmath.org/pdf/2612.04869v2) treats individual traces on one elliptic curve. For a comparison with the two-curve question, see the separate targets in Theorem 5 of the fixed-pair paper.

## Search scope

The search included general web results, arXiv metadata and full-text searches, author-hosted papers, journal versions where accessible, Hexagon, public GitHub repository and code searches, and site-restricted searches for other public preprints including Zenodo and OSF. Coverage of MathSciNet was incomplete. GitHub code search depends on indexing and the default branch. Repository results and author pages can change. The linked manuscripts can change with later versions.

Search terms included spelling variants of Lang–Trotter, products of non-CM elliptic curves, fixed sum of Frobenius traces, equal traces up to sign, common Frobenius fields, normal order, average constants, Serre pairs, joint Sato–Tate, mixed symmetric powers, the authors’ names, and the paper identifier 2006.11269. Further GitHub combinations included “Serre pairs” with “Trotter”, “Serre pair” with “Frobenius” and “Jones”, and “Serre pairs” with “Galois”.

Other public leads checked included [gln-corollaries](https://github.com/yanshaoqwq/gln-corollaries/blob/main/JointSatoTate.md), [explicit-sato-tate-lang-trotter](https://github.com/robertkohahimn/explicit-sato-tate-lang-trotter), [cartan-involution-frobenius-traces](https://github.com/robertkohahimn/cartan-involution-frobenius-traces), [J0-23-collision-primes](https://github.com/Dojo-1/J0-23-collision-primes) and [mixed products](https://github.com/david44hello/paper_strong_tate_joint_sato_tate_mixed_products). These sources were screened for overlap. The manuscripts do not depend on their claims. The scope and level of checking varied by source. The absence of a match in this set does not establish that no other proof exists.
