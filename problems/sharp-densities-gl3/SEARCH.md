# Search and priority review

29 December 2026 · Notes for the rank-three manuscript

## Candidate selection

The anonymous [constantterm/gln source](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) already advertises Ramanujan, Selberg and general reciprocity. Its [comparison targets](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/comparator.json) include Sato–Tate. The [multiplicity-one clause](https://github.com/constantterm/gln/blob/9924a353b78b2920c20fdf585ae0e302d6206451/Challenge.lean#L23634) uses agreement outside a finite set. The search of the statement file did not locate the sharp rank-three density theorem.

An initially promising application to ordinary reduction was screened out. [Dugongue’s simultaneous ordinarity reduction](https://github.com/Dugongue/MathProofs/blob/c38d3e8c49f7cb968d4a1c11de498109d3c0c7a8/OrdinaryPrimes/OrdinaryPrimes.md) already gives a conditional infinitude argument. [YixuanF-math, Theorem on Newton slopes and its corollary](https://github.com/YixuanF-math/rosen-geometric-hodge-frobenius-periods/blob/main/main.tex#L1241-L1326) claims a stronger density result. Their validity was not needed for the decision to avoid overlap.

## Earlier mathematics

| Source | What it supplies or already claims |
|---|---|
| D. Ramakrishnan, *Pure motives and automorphic forms* (1994), as stated in [Martin, Conjecture 6](https://arxiv.org/pdf/1511.00586#page=7) and [Walji, p. 1](https://arxiv.org/pdf/1812.11232#page=1) | The density threshold in all ranks. The deduction of the trace inequality assuming Ramanujan was already known. |
| [Martin and Walji, Acta Arith. 179 (2017)](https://www.impan.pl/shop/en/publication/transaction/download/product/92250) | Theorem 1.3 and Table 1 give the primitive finite-group bound and character statistics. Pages 280–281 discuss the full-factor version. Section 2.2 gives Serre’s sharp trace construction. A quadratic sign changes determinants in odd rank. |
| [Walji, Theorems 1.2, 1.4 and 1.6](https://arxiv.org/abs/1812.11232) | Prior adjoint-moment bounds, including 1/28 under weak adjoint automorphy for a general rank-three pair. Stronger estimates have additional hypotheses. The argument here adapts this line of work. |
| [Ramakrishnan and Wang, Theorem A](https://www.its.caltech.edu/~dinakar/papers/cusp-coh.pdf) | Cuspidality criterion underlying the low-rank constituent argument in Gan. |
| [Gan, version 3](https://arxiv.org/abs/2512.08307v3) | Theorems 8.2 and 8.4 identify cubic inductions from rank-one or rank-two constituents. The proof avoids the extra assumption preceding Theorem 10.1. |
| [Gan, Shin and Takanashi, 24 December 2026](https://arxiv.org/abs/2612.41383v1) | Pages 37–38 give the weak GL(3) adjoint transfer with unitary cuspidal summands. This removes an earlier discrete series condition. |
| [Takanashi, 24 December 2026](https://arxiv.org/abs/2612.41393) | Section 6, p. 13, records distinctness and orthogonal type outside cyclic induction. This also rules out norm-twist pairs in the case needed here. Corollary 21.1 gives the twist or dual alternatives for equal adjoints. Neither result is required as an input. |
| [Serre, §6.5, Lemma 8 and remark](https://www.numdam.org/item/10.1007/BF02698692.pdf#page=50) | The single-representation extremum for vanishing of the trace is tied to projective image of order equal to the square of the degree. |
| [Walji, Matching densities for Galois representations, p. 7](https://arxiv.org/pdf/1501.07343#page=7) | A disjoint twist of order three with zero-trace proportion 8/9 gives trace agreement 25/27. In unitary degree three the determinants also agree, so this supplies full-factor attainability. |
| [Gan, §§11.1–11.3](https://arxiv.org/pdf/2512.08307#page=47) | The order-27 Heisenberg representation and its automorphic induction are established constructions. |
| [Kaiser, Mean eigenvalues for simple, simply connected, compact Lie groups](https://arxiv.org/abs/math-ph/0609082) | Trace figures for the special unitary groups. The triangle calculation is elementary geometry. |
| [Mattioni, 28 December 2026](https://hexagonmath.org/2612.10013v1) | Disagreement spectrum below one quarter in rank two. |
| [A reformulated strong multiplicity one theorem](https://www.impan.pl/en/publishing-house/journals-and-series/acta-arithmetica/all/225/1/116488/a-reformulated-strong-multiplicity-one-theorem) | The abstract describes a different reformulation with a density result for GL(2). |
| [Uniform conductor improvements](https://github.com/zxcipo753/uniform-conductor-improvements-generalized-ramanujan-number-fields/blob/main/main.tex) | The degree-one multiplicity theorem assumes equality at all but finitely many absolute-degree-one places. This differs from controlling a positive exceptional proportion. |
| [gln-corollaries](https://github.com/yanshaoqwq/gln-corollaries) | Matching constructions include rank 14 and an icosahedral rank-three pair with 3/5 agreement. No universal 25/27 or primitive 5/7 theorem was found there. |

## Searches

Searched the web, the arXiv literature index, journal pages, author pages, GitHub repository descriptions and READMEs, commit messages and selected source files. Search combinations included

* “refinement of strong multiplicity one”, “Ramakrishnan”, “Walji”, “Martin–Walji”, “matching densities”, “local Euler factors”, “Hecke eigenvalues”, “lower Dirichlet density”, “lower natural density” and GL(3) or GL(n)
* “adjoint lift”, “triality”, “Gan”, “Takanashi”, “2612.41383”, “nonmonomial”, “density”, “prime powers”, “Rankin–Selberg” and “Hypothesis H”
* “2/27”, “25/27”, “1/18”, “5/7”, “characteristic polynomials”, “Heisenberg”, “odd rank”, “determinant”, “Serre” and “sharpness”
* ordinary and weak ordinarity, extremal Hodge–Tate weights, simultaneous ordinary primes, Serre, Ogus, and Mustaţă–Srinivas for the discarded candidate.

The pre-publication audit repeated full-text arXiv and web searches, including Hexagon, and GitHub repository, README and commit searches. It added queries for joint scalar subgroups, projective image, induction at equality, adjoint fibers, the two December triality preprints, Durfee and the fractions in both agreement and disagreement form. At revision `326449dcb606`, the [icosahedral construction](https://github.com/yanshaoqwq/gln-corollaries/blob/326449dcb6067266adde28121b4278ea53cedd6d/Icosahedral.md) concerns 3/5 agreement. A commit hit for “2/27” and “multiplicity one” in the [Tau Ceti roadmap](https://github.com/TauCetiProject/TauCetiRoadmap/commit/ec9c8b48e94b95288e73ee85c01edd989a08b17f) gave no evidence of this bound in the commit message. GitHub temporarily rate limited some searches. The five repository queries in the final batch succeeded on retry. Indexing delays, large files, unindexed repositories, private work and results phrased in other terms limit this review.

## Priority assessment

**What follows quickly from prior work.** With Ramanujan assumed, the trace inequality is classical. Under the same assumption the full-factor bound is a short consequence of the Rankin–Selberg second moment and the fixed-determinant triangle, after separating unequal determinants and norm twists. An accepted proof of Ramanujan would therefore give a short alternative derivation. Examples attaining both numbers follow from earlier constructions. Martin–Walji, p. 283, also record Durfee's induction necessity at the finite-group trace endpoint. The finite-group 2/7 theorem is theirs.

**What the manuscript adds.** The argument without Ramanujan uses the recent weak adjoint lift to get a strict gap as soon as either form is nonmonomial. Lemma 5 uses only one bounded fourth moment. The monomial case then yields the sharp full-factor constant. Proposition 7 converts an extremal lower natural density to a pointwise equality on a compact group, even with possible imaginary powers of the norm. It gives necessary and sufficient joint conditions and a converse with an actual limiting density. Equal adjoints and twisting alternatives alone do not specify those conditions.

Related work in the same research project treats compact trace disagreement and the conditional primitive bound. We make no separate priority claim for the compact trace criterion or for the broad twist-or-dual alternative. The rank-three proof here does not assume a compact parameter or joint equidistribution for an arbitrary automorphic pair.

The search found no earlier public source establishing the universal 2/27 full-factor bound together with these hypotheses, or the two-way automorphic equality classification. We also found no direct specialization of a prior theorem giving either result in this generality without the proposed Langlands inputs. This is a dated search finding. It cannot exclude another derivation, unindexed work or an error in the imported preprints.

