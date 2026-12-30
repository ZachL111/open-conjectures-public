# Two-distance and isosceles sets in fourteen dimensions

[Read the preprint](two-distance-fourteen.pdf) · [LaTeX source](main.tex) · [Prior work and scope](PRIOR-WORK.md)

For $d=25,26,27,29,33,34,35,37,41,42,43$, the largest Euclidean two-distance set has $\binom{d+1}2$ points. The midpoints of the edges of a regular simplex attain the bound. The upper bound allows nonspherical sets.

In dimensions 28, 36 and 44, the largest set in which every triple is isosceles has 407, 667 and 991 points, respectively. These values are attained by adding the center to the midpoint construction. The two-distance maximum in each of these three dimensions is left between $\binom{d+1}2$ and $\binom{d+1}2+1$.

In each of the eleven dimensions of the first result the isosceles maximum is also $\binom{d+1}2+1$ by Yi's Corollary 1.5. This includes 379, 631 and 947 in dimensions 27, 35 and 43. Several other cases were previously known as explained in [the literature notes](PRIOR-WORK.md).

These are finite instances of [Erdős problem 502](https://www.erdosproblems.com/502) and [problem 503](https://www.erdosproblems.com/503). The paper also gives upper bounds at prescribed distance ratios for infinitely many dimensions. The general questions remain open.

The proof has no numerical certificate or software dependency. To typeset, run `pdflatex -no-shell-escape -halt-on-error -jobname=two-distance-fourteen main.tex` three times.

Unrefereed AI-assisted research. OpenAI Codex developed the proofs and carried out internal checks in response to a request from Zachary J. Lewis. Independent human verification of correctness and priority is outstanding.
