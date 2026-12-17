# Illumination of symmetrized matroid bodies

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed proof for a class of convex bodies · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:49:16Z · Original manuscript completed 2026-12-17T15:27:46Z

[Paper (PDF)](hadwiger-matroids.pdf) · [LaTeX](main.tex) · [Lean](lean/MatroidWeights.lean) · [Lean output](lean.txt) · [Exact checks](verify.py) · [Transcript](verify.txt) · [Prior work](sources.md)

## Result

Let $M$ be any loopless matroid on $d$ elements. Form the convex hull of all vectors obtained by placing signs on a basis and zeros elsewhere. Equivalently, with $r_M$ denoting rank, the body is

$$
K_M=\{x\in\mathbb R^d : \sum_{i\in A}|x_i|\le r_M(A) \text{ for every }A\subseteq [d]\}.
$$

The proposed theorem gives at most $2^{d-1}$ pairs of opposite illuminating directions. It saves at least one pair unless $M$ is a direct sum of rank-one matroids on one or two elements. These exceptions give precisely the parallelotopes in the family. The same pair counts bound the X-ray number.

Two extensions allow real coefficients.

- In Section 6 the bound holds for every nonnegative sum of matroid rank functions with positive singleton values. The matroids may have different and overlapping supports. The same bound holds after adding an arbitrary nonempty compact centrally symmetric convex set by Minkowski addition. In dimensions at least three the proof saves a pair except for parallelotopes.
- Section 7 gives the bound in opposite pairs for every body determined by finitely many inequalities $\sum_{i\in A} c_i |x_i|\le1$ with positive coefficients if any two supports are disjoint or nested. The coefficients may vary across inequalities. This includes a coordinate box cut by positively weighted $\ell_1$ balls.

The manuscript addresses every matroid in the unresolved cases of the [December 16 GitHub note by SauersML](https://github.com/SauersML/group-approximation/blob/dc7238667661d3ec738636a346e147265ab33d1c/research/op-hadwiger-matroid-bodies.md). The argument uses weighted directions and leaves the separate question on linear orders from that note open. The unrestricted geometric [Hadwiger conjecture](https://en.wikipedia.org/wiki/Hadwiger_conjecture_%28combinatorial_geometry%29) also remains open in this work.

## Argument

1. Find a minimal nonempty subset with size at least twice its dual rank. Give each of its coordinates weight two. The parity of signs changes a single weight by one and resolves every possible equality at once. The remaining coordinates are handled by induction.
2. In the absence of such a set, the rank is below the corank. Drop a pair of sign vectors and choose random orders for the remaining pairs. Conditioning on the highest element gives a convex recurrence for the probability of success.
3. Two sizes require extra care. Count how often an exchange from a basis leads to a dependent set. When rank is four and corank five, a second count shows the most expensive bases have ten neighbors with enough slack.

## Reproduction and scope

Python 3.10 or later and its standard library suffice. Keep assertions enabled.

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

The script verifies the numerical bounds by rational arithmetic. It checks all 252 four-vertex multigraphs with five edges and no loops. It also tests the weighted argument on all 221 labelled loopless matroids of sizes one through five, and the last counting step on two graphic examples. The laminar construction is checked on 57,112 signed supports across all 236 hierarchies on five labelled leaves. The examples and enumerations are diagnostic. The proof needs only the small table of rational inequalities.

With Lean and Mathlib v4.33.1, run the following from this directory.

~~~sh
cd lean
lake exe cache get
lake env lean MatroidWeights.lean
~~~

The Lean file proves the dual rank estimate and simultaneous strict inequality for all active sets meeting a minimal dense block under the stated rank hypotheses. It also checks weight symmetry and the finite arithmetic thresholds after clearing denominators. It leaves the reduction from convex geometry, induction, probabilistic recurrence and exchange counts to the manuscript. The file contains no proof placeholders.

Compile the paper twice.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=hadwiger-matroids main.tex
~~~

OpenAI Codex generated the manuscript and checks. The theorem awaits independent review, full formal verification and assessment of priority.

## Formal scope

The simultaneous weight inequality under rank hypotheses, symmetry and numerical thresholds. The geometric reductions and induction remain on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
