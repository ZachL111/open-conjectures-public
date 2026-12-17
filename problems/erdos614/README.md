# Subgraphs of minimum degree two on 21, 27, 33 or 39 vertices

[Preprint](erdos614.pdf) · [LaTeX source](main.tex) · [Diagnostics](checks.py) · [Expected output](checks.txt)

**17 December 2026 · Proposed upper bounds for [Erdős Problem 614](https://www.erdosproblems.com/614).** Let $f(n,k)$ be the smallest number of edges in an $n$-vertex graph for which every $k+2$ vertices induce a graph with a vertex of degree at least $k$. Write $M_m(n)=\binom n2-f(n,m-2)$. By complementation this counts the maximum number of edges when no set of exactly $m$ vertices induces minimum degree at least two.

| $m$ | $k$ | Upper bound on $M_m(n)$ |
|---:|---:|---:|
| 21 | 19 | $(n/2)^{8/7}+O(n)$ |
| 27 | 25 | $(n/2)^{10/9}+O(n)$ |
| 33 | 31 | $(n/2)^{12/11}+O(n)$ |
| 39 | 37 | $(n/2)^{14/13}+O(n)$ |

It suffices to exclude connected subgraphs on $m$ vertices having minimum degree two or greater and at most $m+1$ edges. For $s=m/3$ write $A=(n/2)^{1+1/s}$. A graph satisfying this weaker exclusion can be made bipartite by deleting $O(n+\max(0,A-e(G)))$ edges. No matching lower bounds or general resolution of #614 are claimed.

## Method and prior work

The argument extends [Blake Stone's nine-vertex](https://github.com/blakestone-x/math/tree/3f0473f3c24c5e06d5d3b06a6f6fd30a0e87bea8/Erdos-614-nine-vertices) and [fifteen-vertex](https://github.com/blakestone-x/math/tree/3f0473f3c24c5e06d5d3b06a6f6fd30a0e87bea8/Erdos-614-fifteen-vertices) arguments. For the four orders here, vertex marks alone leave additional cycle lengths. We attach sets of forbidden labels to paths and control the overlap of arcs of up to three lengths. One obstruction uses two overlapping cycles. A second removes a gap of prescribed length from a cycle and adds two paths. Their combination forces a parity contradiction among cyclic runs.

[Ma and Tang](https://github.com/QuanyuTang/erdos-614-turan-reduction) give the complementary formulation. [Shmalo](https://github.com/yspennstate/erdos614) studies the orders of growth for fixed parameters. The [aiXiv summary](https://aixiv.online/problems/erdos-614) of [Koch's version 4](https://doi.org/10.5281/zenodo.25134963) reports a general estimate giving $(n/2)(2n)^{1/s}+O(n)$ in these cases. The ratio of that leading term to the one above is $4^{1/s}$. The full PDF of version 4 was unavailable in this search and its estimate is used only for comparison. GitHub repositories, code and commits, arXiv, problem discussions and other public research records were searched on 17 December 2026. Priority remains uncertain.

## Reproduction

Use Python 3.10 or later with assertions enabled. Run the following commands in this directory.

~~~sh
python3 -IB checks.py | diff -u checks.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos614 main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos614 main.tex
~~~

The script constructs forbidden graphs and checks connectivity, order, edge counts and minimum degree. It checks the arc-length inequalities and enumerates the remaining cases of the rotation lemma after the first two choices fail. The two halves of a cycle can have different covering arcs, even when the bad positions repeat. The enumeration keeps those choices separate.

The proof is self-contained and uses no computational theorem. These finite checks supplement the written proof. The manuscript is AI-assisted, unrefereed and has not been formally verified.
