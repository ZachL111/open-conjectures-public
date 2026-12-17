# Survival bounds for generalized Poisson branching processes

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed proof and correction · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:12:16Z · Original manuscript completed 2026-12-17T12:13:38Z

[Paper (PDF)](galton-comparison.pdf) · [LaTeX](main.tex) · [Integer verifier](verify.py) · [Transcript](verify.txt)

Reinhard Bürger conjectured two bounds on survival through generation $n$ in a supercritical Galton–Watson process with generalized Poisson offspring. See the [published article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12945936/) at the end of §5.8 after equation (5.39). The comparison matches the extinction probability $q$ and the derivative $\gamma$ of the offspring generating function at $q$. It estimates the survival probability by $(1-q)/(1-q\gamma^n)$.

Theorem 1 proposes a proof at every mean $m>1$, using the exact thresholds defined by the zeros in §1. It also establishes their existence, uniqueness and ordering.

- For $0\le\lambda\le\lambda_2$ the estimate is strictly above the survival probability at every positive generation.
- For $\lambda_0\le\lambda<1$ it is below, with equality only at generation one when $\lambda=\lambda_0$.
- For $\lambda_2<\lambda<\lambda_0$ the two generating functions cross, yet the estimate **can remain an upper bound forever**. This corrects the statement just after the conjecture if read as universal. Both eventual reversal and persistent strict upper bounds occur on open subintervals at every mean. Section 5 gives a criterion for reversal. Whether its limiting ratio equals one at a unique intermediate parameter remains open.

The equivalent bounds on extinction are (3.7) and (3.10) in the article. Reversal refers to the fractional linear estimate as in (3.10) and (3.11). Section 2 also exhibits equality in the necessary condition associated with (3.14).

## Reproduce the proof calculation

From this directory, run Python 3.10 or later with assertions enabled. The verifier uses only the standard library.

```sh
python3 -I verify.py | diff -u verify.txt -
```

The integer calculation forms part of the proof of Lemma 4. It covers 1,251 closed rectangles, bounding the tests and their derivatives on each whole rectangle. It also checks a numerical example independently from the original formulas. The latter check illustrates the thresholds at $m=1.3$. The comparison once the signs are known, and the proof about iteration, are analytic. Review should include the sign reductions, the treatment near $t=0$, the interval arithmetic and the uniformity of the product limit in §5.

Build twice with TeX Live and Latin Modern.

```sh
pdflatex -no-shell-escape -halt-on-error -jobname=galton-comparison main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=galton-comparison main.tex
```

## Prior work and search record

- [Bürger, Journal of Mathematical Biology 92, 40 (2026)](https://doi.org/10.1007/s00285-026-02349-7) supplies the fractional linear comparison method and the general implication from pointwise bounds to survival bounds. The obstacle is the sign of the generating-function difference in this particular family. Its Schwarzian derivative can change sign. Numerical examples and small-excess-mean expansions appear in §5.8. The [original preprint](https://arxiv.org/html/2503.21403v1) uses different numbering.
- [Bürger’s April 2026 addendum](https://arxiv.org/abs/2604.04848) already treats the separate negative binomial conjecture. Its inclusion in Remark 3 illustrates the method. We make no priority claim for that family.
- Searches on 17 December 2026 covered web and arXiv text for the paper title, both arXiv identifiers, Bürger and Burger, “generalized Poisson” and “generalised Poisson”, Galton–Watson survival bounds, fractional linear generating functions, Schwarzian derivatives, critical values and equation numbers (5.38) and (5.39).
- GitHub searches covered code, commits and issues with the DOI suffix, the two arXiv identifiers paired with Poisson or Galton, and combinations of “generalized Poisson” with “Galton-Watson” and “fractional linear”, or “Bürger” and “conjecture”. The [Atlas Lean overview](https://github.com/facebookresearch/atlas-lean/blob/cb9c3a5f615d57e235d0c9d88f547bee15613219/graph/roadmap/Biology/population-genetics/haldane-s-survival-probability-of-a-beneficial-m/finite-horizon-survival-in-galton-watson-processes/fractional-linear-bounds-on-galton-watson-survival-probabilities.md) discusses other bounds from the paper. We found no proof there of the generalized Poisson conjecture.

No earlier solution or direct corollary for these thresholds surfaced in the material checked. Indexing and search coverage are incomplete. Priority, correctness and complete formal verification remain unconfirmed. OpenAI Codex developed the draft and code for Zachary J. Lewis.

Run [verify.sh](verify.sh) to reproduce and compare the [saved transcript](verify.txt).
