# Gaussian intersections for two-by-two tables

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate solution · Unrefereed preprint · Version 1**  
Published 2026-12-17T10:56:09Z · Original manuscript completed 2026-12-17T10:22:31Z

[Paper (PDF)](hypergeometric-intersection.pdf) · [LaTeX](main.tex) · [Verifier](verify.py) · [Expected output](verify.txt) · [Companion paper on elections](../buckley-westen/)

## What the inequalities give

[Harremoës, Conjecture 3, p. 3](https://arxiv.org/pdf/1402.0092#page=3) concerns a two-by-two contingency table with fixed positive row and column totals. Under independence, the upper left count $X$ has a hypergeometric law. For a feasible count $a$, let $G(a)$ be the signed square root of twice the table total $N$ times the empirical mutual information, with the sign of $a-\mathbb E X$. The manuscript proposes the strict inequalities

$$
\Pr(X<a)<\Phi(G(a))<\Pr(X\le a).
$$

In particular the normal distribution function evaluated at two consecutive signed roots brackets the exact one-sided Fisher probability. For a sample of two from four items with two marked, the lower-tail probability at zero is $1/6$. The bracket here is $\Phi(-\sqrt{8\log 2})<1/6<1/2$. This illustrates how wide even a valid bracket can be.

## Main points to review

1. **Strict lower tail, Section 2.** Reflect columns to work below the mean. Two further symmetries preserve the distribution of the deviation from the observed count. They ensure that the smaller diagonal cell is first and the smaller off-diagonal cell is below it. Marking one additional item then reduces the diagonal sum by one. A coupling gives the exact change in the lower tail. The main estimate shows that the Gaussian comparison decreases by more at this step. Check the orientation before applying the bounds on the Stirling remainders and the limit at a final zero cell.
2. **Independent Bernoulli sums, Section 3.** Under a common shift of log odds, the upper tail becomes strictly convex as a function of a normal probability. The [companion audit](../buckley-westen/audit.md) expands the derivative computation. This argument is shared by both manuscripts and is reproduced in each.
3. **Inclusive tail, Section 4.** The hypergeometric generating polynomial has only real nonpositive roots. The Bernoulli comparison therefore applies at its ordinary Cramér exponent. Conditioning two independent binomials on their total and comparing central masses bounds that exponent above by the table divergence. Below the mean this gives the inclusive side only. With the parameters in the example, the two exponents are $\log 6$ and $\log 16$. Treating them as equal would leave a gap in the proof.

## Earlier work and search limits

- [Harremoës (2014)](https://arxiv.org/abs/1402.0092) gives the problem, proves the cases of a zero count and an integral mean in Theorems 17–18, and suggests studying sums of independent Bernoulli variables in Section VII. The [2012 paper with Tusnády, p. 5](https://arxiv.org/pdf/1202.1125#page=5) also discusses a stronger monotonicity of ratios. This manuscript does not resolve that stronger question.
- [Zubkov and Serov](https://arxiv.org/abs/1207.3838) prove binomial bounds. A binomial comparison based on the sampled row alone misses the divergence of the complementary row. [Harremoës (2016)](https://www.kybernetika.cz/content/2016/6/943/paper.pdf) treats the negative binomial and related families. [Harremoës and Matúš (2020)](https://www.kybernetika.cz/content/2020/6/1111/paper.pdf) study divergence for sampling with and without replacement. Neither supplies the pointwise comparison for this table statistic.
- [Castelle and Laurent-Bonvalot, Lemma 2.5](https://www.numdam.org/item/AIHPB_1998__34_4_425_0.pdf#page=7) compare hypergeometric and Gaussian quantiles with additive error terms. The target here requires locating the signed likelihood root strictly inside each jump.
- [Mattner and Schulz](https://doi.org/10.1090/tran/6986) and [Mattner](https://arxiv.org/abs/2503.20852) address errors in the normal approximation. Uniform absolute error bounds at a standardized count do not place a signed likelihood root inside each jump, especially in the tails. [Robbins (1955)](https://heuklyd.github.io/papers/pdf/Robbins-1955.pdf) supplies the factorial remainder estimates used in Section 2.
- The search covered the web, full-text arXiv, [visible citations of the original paper](https://www.researchgate.net/publication/260022047_Mutual_information_of_Contingency_Tables_and_Related_Inequalities) and GitHub. It included English and Russian searches for the hypergeometric intersection conjecture, normal quantiles, Gaussian step bounds, signed likelihood roots, Fisher tests, two-by-two mutual information, Poisson-binomial tails and beta order statistics. Direct OpenAlex and Semantic Scholar API results were unavailable.
- On GitHub, the identifier `hypergeometricIntersectionConjecture` led to Google DeepMind's [overview](https://github.com/google-deepmind/formal-papers-2014/blob/4459a6d58ed9e38138d06774379201d283e0b3d4/arxiv/1402.0092/README.md) and [Lean statement](https://github.com/google-deepmind/formal-papers-2014/blob/4459a6d58ed9e38138d06774379201d283e0b3d4/arxiv/1402.0092/Papers/arxiv_1402_0092/Defs.lean). The overview labels the general case open and records formal proofs of the two special cases. Other code queries included `"1402.0092" "intersection"`, `"Harremoës" "intersection" "hypergeometric"` and `"Zubkov" "Poisson-binomial"`. Commit and issue searches with the author, the conjecture name and the signed log-likelihood wording yielded no earlier general solution. One issue matched a different paper on Rényi divergence.

No prior proof or direct implication of a broader theorem was identified in these searches. Indexing gaps, inaccessible or unpublished work and equivalent formulations under other names remain possible.

## Reproduction

Use Python 3.9 or newer with the standard library. From this directory run

```sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
```

The program enumerates all **132,470 ordered tables** with positive margins and total from 2 through 40. There are 886 tables at independence and 41,080 with a zero cell. It additionally checks the exact coupling identity and strict decrement comparison at all 12,754 steps in the chosen orientation.

The verifier uses integers scaled by $2^{200}$. It bounds $\pi$ by Machin's identity with alternating arctangent series and bounds logarithms by range reduction and the inverse hyperbolic tangent series. The normal probability uses the integral of $\exp(-D u^2)$ over $0\le u\le1$. Odd and even Taylor polynomials bound that integral by Taylor's remainder theorem. Directed rounding propagates the bounds, and comparison with the rational hypergeometric probability uses integer cross-products.

Run the following twice with TeX Live and Latin Modern to rebuild the paper.

```sh
pdflatex -halt-on-error -jobname=hypergeometric-intersection main.tex
```

OpenAI Codex and parallel research agents developed and checked the arguments. The proof does not rely on the finite enumeration. The work has had internal AI review only. Human review, proof-assistant verification and confirmation of priority remain open.
