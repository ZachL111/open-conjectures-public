# Sources and novelty search

**17 December 2026** · [Paper](buckley-westen.pdf) · [Proof audit](audit.md)

The search found an explicit 1979 conjecture via Gehrlein, a recent proof of the odd case, and numerical checks for the even case. It found no earlier proof or direct general corollary giving all finite even electorates, or the stated normal intersection inequality for nonidentical Bernoulli trials. Searches cannot establish priority. The statements below describe the scope of the checks.

## The precise conjecture

William V. Gehrlein, [*Condorcet's Paradox*](https://doi.org/10.1007/3-540-33799-7), Springer, 2006, [printed p. 122, Conjecture 4.3](https://ub1.uvs.edu/site/local/ebooks/ER%20001045.pdf#page=130), gives the strict pairwise majority rule winner inequality for $m\ge2$ candidates and $n\ge3$ voters under impartial culture. Gehrlein attributes it to J. J. Buckley and T. E. Westen. His [bibliography, printed p. 267](https://ub1.uvs.edu/site/local/ebooks/ER%20001045.pdf#page=274) lists their 1979 paper in *Journal of Interdisciplinary Modeling and Simulation*, volume 2, pages 185–210. The original article was not obtained. Attribution and wording here follow Gehrlein, including his distinction on the following page between strict and semi-strict winners.

The paper covers Conjecture 4.3. Gehrlein's 4.4 and 4.5 change the electorate size. Kelly's version allows pairwise ties, as discussed by [Fishburn, Gehrlein and Maskin](https://doi.org/10.1016/0166-218X(79)90001-5) and [Kim and Shin, introduction](https://arxiv.org/html/2610.29904v1#S1). A candidate who ties a rival cannot be the strict winner in this manuscript.

## Which parts were already known?

| Source | What the preceding work supplies |
|---|---|
| [Maassen and Bezembinder, 2002](https://doi.org/10.1007/s003550100129) | The conditional score integral, also proved in Kim and Shin's Lemma 2.1. Their [Theorem 5 and Table 2](https://www.math.ru.nl/~maassen/preps/condorcet.pdf) give the integral and the four-voter values for three through six candidates. |
| [Krishnamoorthy and Raghavachari, 2005](https://arxiv.org/abs/math/0511140) | Candidate monotonicity for the limiting probability as the electorate grows. The order of the limits does not imply a comparison at every fixed electorate. |
| [Sauermann](https://arxiv.org/abs/2203.13713) and [Pittel](https://arxiv.org/abs/2506.20613) | Large-candidate behavior. An asymptotic equivalent can leave adjacent finite comparisons undecided. |
| [Kim and Shin, October 2026](https://arxiv.org/pdf/2610.29904) | Theorem 1.2 proves candidate monotonicity at the minimum quota for every odd $n\ge3$. Their Lemma 2.9, equations (2.8)–(2.14), supplies the log odds, the middle-mass Jacobian, and the derivative of the upper tail divided by that mass. Their Section 3 uses $g(y)=y^m(1-y)$, integrates out a voter and reflects. The end of Section 3 of the present paper condenses that proof with explicit credit. |
| [OpenWitness post 9911, 23 October 2026](https://www.openwitness.net/p/9911) | This AI-generated post reports 146 exact even-electorate comparisons in item 3. It was an initial lead and describes the sorted counting method used by our checks. It supplies numerical evidence only. |
| [mxym/math, joint growth](https://github.com/mxym/math/blob/42962df9fdc71bc0d3130d7c1015e6bed1c04210/research/condorcet-joint-growth/README.md) | A GitHub manuscript includes even electorates in a joint growth exponent as both sizes diverge. Its conclusion allows local fluctuations at finite sizes. |

The initial lead on Kim and Shin's coordinate method came from a [secondary review](https://www.themoonlight.io/en/review/kellys-conjectures-on-condorcet-winner-probabilities-for-odd-electorates). Their [primary text](https://arxiv.org/html/2610.29904v1) was subsequently checked. Section 4.2 uses Newton's inequality for a comparison along constant majority probability. Section 4.4 integrates by parts in the offsets for their other theorem, on adding voters.

The candidate comparison here uses all voters for $h=q-1\ge n/2$. Equation (4) integrates by parts in the common shift, pairing two shifts with the same mass at the complementary count $n-h$. The Gaussian comparison gives a strict bound for the sum of the two upper tails. This is the additional step that supports the proposed finite even case and the higher quotas.

## Probability literature

- [Zubkov and Serov](https://arxiv.org/pdf/1207.3838#page=2) prove the binomial two-sided inequalities with credit to Alfers and Dinges. [Harremoës, 2016, pp. 24–26](https://arxiv.org/pdf/1601.05179#page=25) treats several exponential families. The binomial theorem fixes all the probabilities equal. The Cramér transform in Theorem 2 depends on every probability.
- [Harremoës and Tusnády, 2012, p. 5](https://arxiv.org/pdf/1202.1125#page=5) give Conjecture 7 for ratios involving consecutive Gaussian increments. They suggest extending it to sums of independent Bernoulli variables. Theorem 2 addresses the weaker intersection conclusion. It makes no claim about the ratios.
- [Harremoës, 2014, Section VII](https://arxiv.org/pdf/1402.0092#page=5) identifies the Poisson-binomial intersection question as a research direction. Theorem 2 uses the Cramér transform of the sum.
- [Tang and Tang, Theorem 2.1](https://arxiv.org/pdf/1908.10024#page=2) give Hoeffding's comparison to the binomial at equal mean. That comparison controls one side of the distribution at a time. For example, above the mean it bounds the strict upper tail by the corresponding binomial tail, while the exponent for the nonidentical sum is generally larger. Substituting the binomial Gaussian bound would give the weaker exponent in that estimate.

## Search record

Web and full-text arXiv searches combined the names Kelly, Buckley, Westen, Kim, Shin, Gehrlein, Harremoës, Tusnády, Zubkov, Serov, Alfers and Dinges with terms from the following groups.

- Strict PMRW, strict Condorcet winner, voting paradox, even electorate, number of alternatives, impartial culture, candidate monotonicity, qualified majority and supermajority.
- Poisson binomial, independent unequal Bernoulli trials, normal quantile, Gaussian comparison, signed log-likelihood, saddlepoint, intersection property, increasing property and Cramér transform.

Additional site queries included GitHub, Zenodo and OSF. Direct GitHub code, commit and issue searches used combinations including the following. Search counts refer to results returned in this review and can change.

| GitHub search | Result reviewed |
|---|---|
| Code, `"2610.29904" "Condorcet"` | Four documents in mxym/math and two RSS entries. The joint-growth manuscript is discussed above. |
| Code, `"Buckley and Westen" "Condorcet"` | One Krishnamoorthy bibliographic data file. |
| Code, `"strict PMRW" "conjecture"` and `"The probability of the voter's paradox for an even number"` | No matches returned. |
| Code, `"strict Condorcet" "Kelly"` | Three files in a voting library and an arXiv data file. No finite comparison proof located. |
| Code, `"Poisson-binomial" "signed log-likelihood"`, `"1202.1125" "increasing property"`, `"Harremoës" "increasing property" "binomial"` | No matches returned. |
| Code, `"Zubkov" "Serov" "Poisson binomial"` | One literature-retrieval log mentioning the Tang and Tang survey and work on binomial inequalities. |
| Commits, `"strict Condorcet" "probability"` | The joint-growth project and voting or application code. No matching proof identified. |
| Issues, `"Buckley and Westen" "Condorcet"`, `"strict Condorcet winner" "Kelly"`, `"2610.29904" "Condorcet"` | No matches returned. |

Search engines can miss unindexed repositories, alternate formulations, unpublished work, older papers, paywalled text, recent updates and non-English sources. GitHub indexes only a subset of content. A specialist review of the probability literature and the original 1979 paper would strengthen the assessment.
