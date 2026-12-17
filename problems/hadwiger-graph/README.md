# Illuminating convex bodies with graph constraints

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Partial result on illumination · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:56:12Z · Original manuscript completed 2026-12-17T11:51:52Z

[Paper (PDF)](hadwiger-graph.pdf) · [LaTeX](main.tex) · [Integer checks](verify.py) · [Transcript](verify.txt) · [Prior work](sources.md)

## The result

[Hadwiger's covering conjecture](https://en.wikipedia.org/wiki/Hadwiger_conjecture_%28combinatorial_geometry%29) asks whether at most $2^n$ translated, shrunken copies of a convex body in dimension $n$ suffice to cover it.

The paper proposes that bound in every dimension for a class that includes bodies without any reflection symmetry. Write $Q=[-1,1]^n$. Take a graph $G$ whose vertices index the coordinates and let

$$
P_G=\{x\in Q:|x_i|+|x_j|\le1\text{ whenever }ij\in E(G)\}.
$$

Suppose $\tfrac12 Q\subseteq K\subseteq P_G$. For each supporting hyperplane of $K$ that touches the inner cube, keep the indices of the nonzero entries in its normal. The main hypothesis is that each kept index has at least one graph neighbor among the others. This holds for $P_G$ itself and persists after any finite collection of convex cuts that keep the inner cube strictly inside each cutting body.

With maximum graph degree $\Delta\ge2$, the proposed count is at most

$$
2^{n-1}+2^{n-\Delta}.
$$

This estimate is sharp for a star times intervals. For example, in dimension five a four-leaf star needs exactly 18 copies. An independent set gives a more general bound that is sharp on products of stars. Section 4 allows further contact normals subject to a condition on sums of their coefficients. Arbitrary convex bodies and the full equality question remain open in this work.

## How to read the proof

1. Each sign vector specifies a translation via a recursive parity rule. The proof assigns signs only when needed so that a coordinate near an endpoint of its interval wins each comparison with a neighboring coordinate near zero.
2. First choose an independent set of coordinates and partition the possible input points by which of these coordinates exceed one half in absolute value. This saves directions. The sign rule then applies to the remaining induced graph.
3. Each point $x$ gets a vector $d$ such that $y=x-d/2$ belongs to the inner cube. The proof checks that $x$ and $y$ have no common supporting hyperplane. Thus $x-d/4$ lies in the interior of $K$. The midpoint matters because $y$ can lie on the boundary.
4. The last proposition takes a limit in the parity rule, using compactness to avoid assuming a uniform gap between contact normals and other supports.

## Checks

Python 3.10 or later with the standard library suffices. Keep assertions enabled.

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

The sign test covers 2,289,346 signed cases on all 1,099 labelled simple graphs of orders one to five. The grid test checks 1,088,999 triples consisting of a graph on at most four vertices, an independent set, and a point of $P_G$ whose coordinates are multiples of $1/4$. It checks existence of a translation satisfying the proof's conditions on the indices at equality. The computations do not enter the proof, and the limit in Section 4 is analytic.

With TeX Live and Latin Modern, run this twice.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=hadwiger-graph main.tex
~~~

OpenAI Codex generated the argument, paper and test program. The result awaits independent human review, formal verification and assessment of priority.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
