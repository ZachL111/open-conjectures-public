# Scope of the Tusnády result and prior work

**17 December 2026 · Research record** · [Proof](proof.md) · [Verifier](verify.py)

## What the source asks

J. Reiczigel, L. Rejtő and G. Tusnády, [*A sharpening of Tusnády’s inequality*](https://arxiv.org/abs/1110.3627), arXiv:1110.3627v3 (2011), pp. 2–3 and Appendix. Their Section 1 concerns positive even sizes. It proposes both an ordinary intersection inequality and a much tighter statement involving the inverse of a signed likelihood root. They identify ten trials and ten successes as the predicted worst case. They state the resulting uniform error target of 1.1036 in units of the Rademacher sum.

The [display labelled (1)](https://arxiv.org/pdf/1110.3627#page=2) contains a centering error. With $n$ in place of their $m$, its literal lower bound is $2(k-1)-n/2+0.8964$, which is $13.8964$ at $n=k=10$. Their inverse coordinate is at most 10 there. The [authors’ program](https://arxiv.org/html/1110.3627v3#S4) starts at the all-success tail, indexes by $i=n-k$, and subtracts the inverse coordinate from $n-2i-1$. This gives the centering $2k-1-n$. The same centering is the midpoint of the two adjacent Rademacher atoms. The main theorem uses this interpretation, gives the sharp constant in the stated coupling application and also treats odd sample sizes. The center for odd sizes is covered by symmetry.

Their [Section 3](https://arxiv.org/html/1110.3627v3#S3) separately suggests that their Figure 2 error curves converge. Section 6 of our proof treats those curves in the coordinates of the plotting code, including sequences approaching either endpoint.

## Closest results and comparisons

| Work | Relevance to this argument |
|---|---|
| [Carter and Pollard, *Tusnády’s inequality revisited* (2004), equation (2) and Theorems 1–2](https://arxiv.org/pdf/math/0508606) | The beta representation, Stirling expansions and normal tail comparisons are established tools. Their estimates do not give the tight finite interval for the inverse coordinate or identify its extremizer. Our proof compares Laplace transforms after changing to log odds. It uses the sign of a first moment at the central normalization. |
| [Zubkov and Serov (2013), theorem on p. 2 of the preprint](https://arxiv.org/pdf/1207.3838#page=2) | Their result, building on Alfers and Dinges, supplies the coarser intersection bounds. In Rademacher units the neighboring atoms are two units apart. This alone leaves a coordinate interval of width two, whereas the conjecture locates the jump in an interval of width 0.1036 on one side of its midpoint. |
| [Györfi, Harremoës and Tusnády (2012), pp. 5–6](https://arxiv.org/pdf/1205.1005#page=5) | For fixed large-deviation proportions the asymptotic correction in their Bernoulli example already yields the interior profile of Section 6. At success probability $1/2$ and target proportion $(1+u)/2$, twice their correction minus one equals $d(u)$. That asymptotic does not give the finite extremum or by itself control proportions approaching the boundary or the mean. |
| [Zubkov, 2014 presentation, slide 16](https://www.mathnet.ru/PresentFiles/8307/zub2014_01_16pres.pdf#page=16) | Discusses the even symmetric binomial case and the related large-deviation asymptotic. The surrounding slides concern full-step bounds. |
| [Harremoës, *Bounds on tail probabilities for negative binomial distributions* (2016), p. 965](https://www.kybernetika.cz/content/2016/6/943/paper.pdf#page=23) | Explicitly distinguishes the stronger symmetric conjecture from the general binomial inequalities and names it as a motivation. |
| [Ouimet, *An improvement of Tusnády’s inequality in the bulk* (2022), Theorem 1.1 and Remark 2.3](https://arxiv.org/pdf/2010.15917#page=2) | A refined normal correction in the central range. The restriction on the normal variate and the different correction leave the all-success and other extreme tails untreated by that bound. |
| [Castelle and Laurent-Bonvalot (1998), Lemmas 2.4–2.5](https://www.numdam.org/item/AIHPB_1998__34_4_425_0.pdf#page=7) | Linear Gaussian quantile comparisons with quadratic error terms. The original application concerns KMT approximation. A search for related coupling estimates led to the binomial question. |

The proof uses the standard [trigamma series, DLMF 5.15.1](https://dlmf.nist.gov/5.15#E1), Stirling’s formula and [Robbins’s factorial bounds](https://heuklyd.github.io/papers/pdf/Robbins-1955.pdf). The code adapts the integer interval arithmetic from the [companion hypergeometric project](../hypergeometric-intersection/verify.py). The analytic proof here is separate from that project's main theorem.

## Search and status

The search covered web indexes, full-text arXiv, the source PDF and HTML, English and Russian queries, and direct GitHub code, commit and issue searches. Terms included the authors’ names with and without diacritics, the arXiv identifier, 0.8964, 1.1036, 0.1036, sharper binomial continuity corrections, inverse divergence, normal quantile transform, symmetric binomial tails, KMT coupling, Tusnády's conjecture and likelihood roots. GitHub queries combining the arXiv number or the author names with the subject returned bibliographic records, a text corpus or unrelated work. Commit matches for “Tusnady” and “conjecture” concerned matching and discrepancy. No earlier solution of the corrected sharp numerical question was located.

This is a candidate proof developed with OpenAI Codex and research agents. The verification uses explicit integer intervals, with the finite computation forming part of the proof. Neither independent expert review nor formal verification is claimed. Indexing gaps, inaccessible manuscripts, other centering conventions and equivalent formulations can affect priority. In particular, the fixed-proportion asymptotic and the coarser full-step result have clear antecedents. The main claims for review are the finite sharp displacement bound and the extremizing pair.
