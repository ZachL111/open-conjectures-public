# Euler–Sombor minima at large diameter

[Paper](euler-minimum.pdf) · [LaTeX](main.tex) · [Integer bounds](bounds.py) · [Construct an extremizer](witness.py)

**Candidate partial solution, 2026-12-15.** Among finite simple connected graphs of order $n$ and diameter $d$, minimize the sum over edges of $\sqrt{x^2+xy+y^2}$, where $x,y$ are the endpoint degrees. Theorem 1 gives all minimizers in its stated range. For each fixed $c<1/2$ this includes every $d+1\le n\le cd^2$ for sufficiently large $d$. The full problem at small diameter remains open here.

Except at $n=2d+1$ the minimizers in this range are trees. The exception is the odd cycle. If $c<3/8$ then for sufficiently large $d$ every minimizer has degree at most three. At $c=3/8$ infinitely many pairs force two adjacent vertices of degree four. The paper gives an exact test and all equality conditions, with a gain between 0.029385 and 0.029386 for the second family.

## Sources and priority check, 2026-12-15

* [Khanra and Das, p. 546, problem (1)](https://match.pmf.kg.ac.rs/electronic_versions/Match94/n2/match94n2_525-548.pdf#page=22) ask for extrema by diameter. [Ali et al., p. 109, Problem 3.1.6(i)](https://www.dmlett.com/archive/v17/DML26_v17_pp101-112.pdf#page=9) specify fixed order as well. These are the source questions. The [maximum](../euler-diameter/) has a separate formal proof in this repository.
* [Kızılırmak](https://doi.org/10.46793/match.94-3.09025) handles the fixed-diameter unicyclic minimum. [Ali et al.](https://pure.skku.edu/en/publications/on-diameter-constrained-trees-and-bid-indices/) discuss diameter-constrained trees, including the Euler–Sombor maximum. [Feng and Huang](https://doi.org/10.1016/j.dam.2025.06.005) study extremal leaf numbers for diameter and maximum degree. We used the problem description and derived the layer bounds directly.
* [Allikvere, Lemma 1](https://doi.org/10.46793/match.97-3.28526) collects the tree costs by degree-two paths. Our [companion paper, §3](../euler-ranks/main.tex) gives the equivalent adjacency accounting. Here the baseline is the path even when the cycle rank is positive.
* Searches for Euler–Sombor and Euler Sombor, minimum, diameter, order, connected graphs, trees, maximum degree, degree-based indices, cyclomatic number, Zagreb indices, volume and leaf counts included recent preprints, errata and the stronger variable-index formulation. I found no prior result giving these two competing families or the asymptotic transition. Priority remains uncertain. No external code was used.

## Derivation, 2026-12-15

A first attempt charged only the sum of the degree squares. This lost a fixed amount per branch vertex and could handle only a bounded number of branches. Charging half the diagonal interaction to each incident branch produced the exact linear cost plus a convex penalty. For a single degree-four vertex the bound missed the deciding margin. Counting its four incidences more carefully gave a positive cost. Two adjacent degree-four vertices share an extra discount large enough to reverse the comparison.

A second attempt counted bridges after contracting components without bridges. The loss in the shallow layers restricted this argument to orders of size roughly $d^2/\log d$. In the current proof a deepest tree attached to the 2-core either yields a spanning tree within the diameter bound or constrains every other attached height. Shifting the root levels by this constraint restores a doubling estimate with a controlled initial size. Telescoping the early layer excess rules out all cyclic competitors except the single cycle. A separate check of the case of one degree-four vertex and a two-unit deficit required a sharper bound on the last unsaturated level and is in §5.

## Reproduction and next step

Run with Python 3.9 or later and assertions enabled.

~~~sh
python3 -B bounds.py | diff -u bounds.txt -
python3 -B witness.py | diff -u witness.txt -
python3 -B witness.py 11179 176
python3 -B witness.py 11180 176
~~~

The first check certifies all rounded constants with integer square roots and reproduces the ten table minima. The second constructs and checks 8,039 graphs. It checks actual edge sums against the predicted expressions using overlapping intervals. In the degree-four examples it also verifies a strict gap against an explicit optimal subcubic competitor. The general claim still depends on the written proof.

Next investigate fixed $n/d^2$ beyond the current sufficient condition by retaining the exact truncated growth of higher-degree layers, and check whether any other degree profiles intervene before the first cyclic competitor.
