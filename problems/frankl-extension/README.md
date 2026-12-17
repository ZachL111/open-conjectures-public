# Extending witnesses in union-closed families

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Equivalence and quantitative witness extension · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:47:59Z · Original manuscript completed 2026-12-17T17:40:45Z

[Paper (PDF)](frankl-extension.pdf) · [LaTeX](main.tex) · [Lean proof](lean/Extension.lean) · [Axioms](lean/checked.txt) · [Finite checks](verify.py) · [Transcript](verify.txt)

## Results

For a block of points $B$ let $r(B)$ be the number of rows containing $B$ divided by the number disjoint from $B$. Use infinity when no row is disjoint. Let $\alpha$ be the infimum of the largest membership fraction over all finite union-closed families with nonempty union.

- Every proper block has a one-point extension with ratio at least $\alpha\min(1,r(B))/(1-\alpha)$. The factor is best possible even for a prescribed positive block size starting strictly below ratio one.
- The second highest membership fraction satisfies $p_2\ge\alpha\min(1,2(1-p_1))$ on at least two points. The infimum of $p_1+p_2$ is $2\alpha$.
- The proof combines the distributions on several traces with auxiliary coordinates. Theorem 5 treats all traces when row counts strictly decrease along inclusions. Theorem 6 treats a chain of traces of arbitrary sizes using the smallest count seen so far.
- A separate finite argument gives the converse of [Genç, Theorem 3.2](https://aixiv.online/abs/2611.03403). Frankl's conjecture implies [Bouchard’s Question 2.5, arXiv v2](https://arxiv.org/pdf/2310.02482v2), even with a prescribed initial witness extended one point at a time. In particular, if Frankl holds for families of at most $m$ rows, this implication holds through $m+1$ rows.

The equivalence leaves both yes-or-no questions open. The explicit numerical example uses the established [Alweiss–Huang–Sellke bound](https://arxiv.org/abs/2211.11731). Any better bound can be substituted directly.

## Review and limits

The proof includes the product argument for the limiting frequency from [Lewis](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/renaud-compact). Related work includes [Hu, Shi and Zhou on deleting a point](https://arxiv.org/abs/2507.11008) and [Peng, Section 9 on increasing weights](https://hexagonmath.org/2612.00255v1). Searches of the web, the arXiv full-text index and GitHub code and commits on 17 December 2026 covered Bouchard, Question 2.5, adjacent implications, the two largest frequencies, conditional distributions, projection and weighted union closure. A [secondary reference](https://github.com/Toolbloxindex/solved-problems/blob/74cf317bed137ad743c9f24bf7baad40ac66bac1/research/frankl-union-closed-families-at-most-66/data/stage7/VERIFICATION.md) mentions [a related Zenodo record](https://doi.org/10.5281/zenodo.23691322) that could not be inspected. Priority is unresolved. OpenAI Codex prepared the preprint and checks for independent review.

## Reproduction

With Python 3.10 or later, pdfLaTeX, Lean and Mathlib 4.33.1 run

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -halt-on-error -jobname=frankl-extension main.tex
pdflatex -halt-on-error -jobname=frankl-extension main.tex
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean/checked.txt -
~~~

The Python script enumerates all 4,642 union-closed families whose union is the full ground set in dimensions 1 through 4. It checks extension, the odd-sized reductions and the two-frequency inequality. It checks exact rational feasibility of simultaneous point weights at threshold one half on 9,529 strict trace systems and 554,010 chains satisfying the assumptions, and checks a labelled product example.

The [Lean project](lean/) checks the finite extension and iteration assuming the indicated smaller families satisfy Frankl's conclusion. The quantitative results, product argument, minimax and reverse implication are written proofs. The finite tests are independent checks.

## Formal scope

Lean proves the one-point witness extension and iteration assuming Frankl’s conclusion for smaller families. The quantitative results are on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
