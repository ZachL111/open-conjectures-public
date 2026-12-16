# Ranked Euler–Sombor values at fixed diameter

**Candidate solution, 2026-12-15.** See the [paper](euler-ranks.pdf) and [source](main.tex) for definitions, statements, proofs and references. The source questions are [Sekar, Balachandran, Elumalai and Liu, Open Problems 1 and 2](https://doi.org/10.46793/match.95-3.12225), restated by [Ali et al., Problems 3.1.2 and 3.1.3](https://doi.org/10.47443/dml.2026.056).

For a finite simple connected graph of order $n$ and diameter $d$, the index is the sum of $\sqrt{x^2+xy+y^2}$ over edges with endpoint degrees $x,y$. The questions concern trees and unicyclic graphs at fixed $n,d$. We rank distinct values and include all ties.

* All unicyclic maxima through rank four have an explicit answer for every order and diameter. The fourth value at $(n,d)=(8,4)$ comes from a four-cycle with two leaves at each of two opposite vertices, outside the usual maximum-degree family.
* All tree and unicyclic minima through rank four have explicit answers when $n\ge17$ and $d\ge\lfloor n/2\rfloor$.
* In all ranges the recurrence characterizes every requested value and its graphs. For the other minimum ranges this is a recursive answer. It uses polynomially many additions and comparisons in the order and rank, with no polynomial bit bound claimed for comparing arbitrary radical sums. The demonstration code computes values. The proof specifies the tied predecessor choices needed to recover all attaining graphs.

## Prior results and status, 2026-12-15

[Das and Bera](https://doi.org/10.1007/s12190-026-02879-9) report through the ninth maximum for trees, so the upper tree ranks receive no new credit. Prior fixed-diameter work includes the unicyclic maximum by [Sekar et al.](https://doi.org/10.46793/match.95-3.12225) and [Raza et al.](https://doi.org/10.1080/09728600.2025.2517077), and the unicyclic minimum by [Kızılırmak](https://doi.org/10.46793/match.94-3.09025). The methods for computing the diameter of a given unicyclic graph in [Wang and Zhao](https://doi.org/10.1016/j.tcs.2021.09.014) use the standard decomposition into rooted trees along a cycle. [Allikvere](https://doi.org/10.46793/match.97-3.28526) finds the first thirteen minimum tree values with no prescribed diameter and includes an equivalent accounting by paths through degree-two vertices. The cost decomposition here was derived from the adjacent [elliptic-tree investigation](../elliptic-trees/README.md).

Searches included the authors, named survey problems, Euler Sombor and Euler–Sombor variants, diameter constrained trees, unicyclic graphs, second through fourth minima and maxima, ranked degree indices, dynamic programming with cycle distances, two rows, 2026, 2027, correction, arXiv and Zenodo. I found no indexed answer covering the additional ranks claimed here. Priority is uncertain. No outside code was used.

## Development and checks

The initial objective was an exact ranked recurrence. Pairing the two halves of a cycle makes all distances to earlier positions affine within each half, so four running height maxima suffice. A degree bound then showed that all high unicyclic ranks for diameter at least four come from one path construction, except the fourth value at order eight and diameter four. Counting branch adjacencies and leaf incidences reduced the low ranks to feasibility of arm lengths.

Early low-rank constructions overlooked paths between arms on the same side of a pair of branch vertices. The order-13 diameter-7 enumeration exposed this defect. The corrected rule uses the within-side distances explicitly. A separate script checks the final witnesses.

From this directory, run with Python 3.9 or later.

~~~sh
python3 -B ranks.py U 12 7
python3 -B ranks.py T 13 7
python3 -B check.py 17
python3 -B witnesses.py 500
~~~

The [saved enumeration](check.txt) covers all 228 nonempty classes through seventeen vertices. It compares the recurrence against breadth-first distances and direct edge sums on 1,011,311 rooted trees and 1,363,817 unicyclic graphs. The generator lists multisets of child trees and cycles of rooted trees modulo rotation and reversal. It shares radical arithmetic with the recurrence. Reducing the argument to 12 shortens the test. The [witness checks](witnesses.txt) verify arm lengths, order, diameter and incidences in the two- and three-branch constructions across 124,872 order, diameter and type combinations. These are finite self-tests, and the general candidate proofs await independent review.

A second pass checked the odd-cycle split, the exclusions by maximum degree and the low-rank cases. It caught a reversed inequality in the two-branch proof. From $d\ge u+b+w$ we obtain $p=n-1-d\le v+z$, which gives the stated $z\ge p-1$ when $v=1$. Both scripts reproduced their saved results. This is an internal check.

Next action is to extend the lower ranks below the current diameter range and compare them to minima over all connected graphs.
