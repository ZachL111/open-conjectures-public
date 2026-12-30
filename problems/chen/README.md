# Superpolynomial chromatic numbers for congruent ball packings

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Manuscript](chen.pdf) · [LaTeX](main.tex) · [Exact statement](Statement.md) · [Prior work](PRIOR-WORK.md) · [Finite checks](check.py) · [Transcript](check.txt)

## Result

No polynomial in $d$ bounds the number of colors needed to color congruent balls with disjoint interiors in $\mathbb R^d$ so that touching balls receive distinct colors. This answers the polynomial upper bound part of [Hao Chen's question](https://mathoverflow.net/q/184908).

For every sufficiently large dimension, Theorem 1 gives a packing requiring at least

$$
\exp\!\left(\left(\frac14-o(1)\right)\frac{(\log d)^2}{\log\log d}\right)
$$

colors, even for fractional colorings. Every ball in the packing can touch the same additional ball. The contact graph also occurs as the graph on a constant-weight binary code joining pairs at minimum Hamming distance.

The proof represents a polynomial by the positions of its graph over a finite field. Nearest pairs belong to unique affine lines in the space of coefficients. On products of these lines a polynomial argument bounds the size of any set of words avoiding a prescribed Hamming distance. The line incidences then imply that every large family of words induces many edges. A greedy description of independent sets lets us retain the chromatic bound after sparse random sampling and deletion of short pairs.

The bound grows faster than every polynomial. The optimum growth rate is unknown. The result does not establish a bound $\exp(d^\delta)$ for fixed $\delta>0$. It does not resolve the planar [Erdős problem 1066](https://www.erdosproblems.com/1066).

## Reproduction

Run **sh verify.sh** in this directory with standard Python 3.8 or newer. The script checks polynomial incidence and distance identities in fields of orders two, four and eight. It enumerates all products of three chosen lines over the binary field, computes four local matrix ranks, and reproduces the greedy deletion process on all 766 independent sets in a small Hamming graph. It also checks parameter inequalities with integer arithmetic. Tiny examples test individual identities outside the asymptotic parameter range. The theorem uses a mathematical proof and no computational assumptions.

Compile with **pdflatex -jobname=chen main.tex** three times for cross-references.

OpenAI Codex developed the arguments, searched for prior work, conducted internal proof reviews and prepared the manuscript and software in response to a research request from Zachary J. Lewis. Independent human review of correctness and priority is outstanding.
