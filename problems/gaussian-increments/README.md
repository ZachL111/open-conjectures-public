# When do Gaussian increments order binomial and Poisson probabilities?

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate disproof and replacement theorem · Unrefereed preprint · Version 1**  
Published 2026-12-17T11:35:22Z · Original manuscript completed 2026-12-17T11:07:15Z

[Paper (PDF)](gaussian-increments.pdf) · [LaTeX](main.tex) · [Readable argument](proof.md) · [Integer verifier](verify.py) · [Output](verify.txt)

## Result

[Harremoës and Tusnády, Conjecture 7, p. 5](https://arxiv.org/pdf/1202.1125#page=5) compares each point probability with the normal mass between successive signed likelihood roots. The two proposed monotonicities both fail for binomials. The second also fails for Poisson. Section 1 gives a short analytic disproof, with a concrete choice $p_1/p_0=2^{-100}$ and its binomial reflection.

The substantial part of the manuscript determines **every adjacent comparison that remains valid uniformly over the parameters**. Write $p_i$ for the probability of count $i$ and $\Delta_i$ for the normal probability between signed roots at $i$ and $i+1$. Use the endpoint convention on [p. 3 of the original paper](https://arxiv.org/pdf/1202.1125#page=3). Set $A_i=\Delta_i/p_i$ and $B_i=\Delta_{i-1}/p_i$. All indices below refer to adjacent pairs $i,i+1$ in the support.

| Family | Where $A_i>A_{i+1}$ always holds | Where $B_i<B_{i+1}$ always holds |
|---|---|---|
| Poisson | All pairs | All except $i=1$ |
| Binomial with $n\ge2$ | All except $i=n-2$ | All except $i=1$ |
| Sums of $n\ge2$ independent Bernoulli trials, arbitrary interior probabilities | Only $i=n-1$ | Only $i=0$ |

Each excluded index admits a strict reversal for suitable parameters. For a single Bernoulli trial both comparisons hold. A consequence is strict log-concavity of the normal interval masses at the common interior indices. The proposed counterexamples do not affect the weaker Gaussian intersection property.

## Where the argument changes

- **Section 1** compares the first two steps as the probability of success tends to zero. The normal increment after one is smaller by a square-root logarithm than the conjecture allows. This part uses no computation.
- **Sections 2–3** use a moving interval of length one. A reciprocal integral is concave in the fraction of successes, giving separate estimates on the two sides of the mean. An integration by parts with the function $U$ controls the derivative of the interval mass. The positive margin in (5) persists when the reflected binomial comparison is passed to the Poisson limit. This proves strictness there. The formulas alone suffice for these sections.
- **Section 4** handles the endpoints. One comparison needs the compact rectangle $0\le1/n\le1/3$, $1/64\le p_1/p_0\le16$. Directed integer bounds cover that whole rectangle. The auxiliary estimates outside it are analytic with five rows of numerical constants checked in the same program.
- **Section 5** classifies the comparisons for unequal trials. An internal reviewer suggested extending the original four-trial example by repeating the first odds and padding the last. This yields reversals at every interior index. A separate tilt argument proves the two surviving inequalities.

## Search record and relationship to prior work

The [2012 paper](https://arxiv.org/abs/1202.1125) supplies the statistic, the endpoint convention, both ratio conjectures and a suggestion concerning unequal Bernoulli trials. The [conference text archived on GitHub](https://github.com/AmineMan/Project/blob/d815f1596286d9302439a7207e9d757789c0692e/PapersProject/Temporary/1569561085.txt) also contains Conjecture 7. Section 1 of our draft uses reciprocals of the two ratios and reverses their inequality directions accordingly.

[Zubkov and Serov](https://arxiv.org/abs/1207.3838) proved the binomial intersection bounds. [Harremoës (2014)](https://arxiv.org/abs/1402.0092) treats contingency tables and discusses independent Bernoulli sums. [Harremoës (2016)](https://www.kybernetika.cz/content/2016/6/943/paper.pdf) gives related tail bounds. A pointwise comparison placing the normal probability inside each discrete jump does not enforce an ordering of ratios at two successive jumps. The examples in Section 1 illustrate that distinction. The present proof is independent of the [companion manuscript on elections](../buckley-westen/) and [the table manuscript](../hypergeometric-intersection/).

On 17 December 2026 web and arXiv full-text searches combined the author names with *increasing property*, *intersection property*, *Conjecture 7*, *signed log-likelihood*, *likelihood ratio order*, *binomial*, *Poisson*, *Gaussian quantiles*, *saddlepoint*, *inequality*, *counterexample* and the paper identifier. Searches for alternate formulations also covered Ramanujan's binomial remainder and monotonicity of median estimates. Those questions compare particular thresholds or central probabilities rather than all adjacent normal increments.

Direct GitHub code searches used `"1202.1125" "increasing property"`, `"1202.1125" "Tusnády"`, `"Harremoës" "increasing property"`, the same query with `Harremoes`, and `"increasing property" "signed log-likelihood"`. Relevant matches included two copies of the conference text, bibliographic data and a Wikipedia archive. Repository, commit and issue searches included `"1202.1125" "binomial"`, `"Harremoës" "Tusnády" "Poisson"` and `"signed log-likelihood" "binomial" "intersection"`. No matching solution was identified. The check cannot rule out unpublished or differently indexed work. The short counterexample in particular may have been noticed independently.

## Reproduction and review

With Python 3.9 or newer and the standard library, run from this directory

```sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
```

Expected output includes five parameter groups, 2,293 closed rectangles and 6,879 distinct normal enclosures. Assertions must remain enabled. The verifier borrows the integer interval method and adapts routines for Machin's identity and the Gaussian integral from [the companion verifier](../hypergeometric-intersection/verify.py). The rational divergence, logarithm recurrence, monotone rectangular covers and large-parameter checks are specific to this problem.

Rebuild the paper by running this command twice in TeX Live with Latin Modern.

```sh
pdflatex -halt-on-error -jobname=gaussian-increments main.tex
```

OpenAI Codex and parallel research agents produced and internally reviewed the arguments. The result awaits independent human review or machine verification of the mathematical deductions. The program establishes the finite interval certificate conditional on its code and the reduction in Section 4. It does not certify the whole theorem or its priority.


The preprint corrects a derivative in the earlier draft. The tangent bound and conclusions are unchanged.
