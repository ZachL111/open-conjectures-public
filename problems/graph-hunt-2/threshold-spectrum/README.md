# Nearest threshold graphs for degrees, spectra and transmissions

[Paper](threshold-spectrum.pdf) · [LaTeX](main.tex) · [Companion on tree degree extremizers](../threshold-distance/)

**Candidate follow-up results, 2026-12-15.** Paul M. King proposes distances between Laplacian spectra and between vectors of vertex transmissions in [§6.3, pp. 172–173](https://match.pmf.kg.ac.rs/electronic_versions/Match98/n1/match98n1_149-175.pdf#page=24). We use all threshold graphs of the same order for degrees and Laplacian eigenvalues. We require connected graphs on both sides of a transmission comparison, since graph distances must be finite. These are extensions of the author's research directions. The [original named conjecture](../threshold-distance/) is treated separately.

## Results

* A single score test gives every nearest threshold graph in each problem for a strictly convex even coordinate loss. The same solutions minimize every even convex coordinate loss and every sum of the largest absolute errors. Computation takes a linear number of arithmetic steps on sorted input, excluding computation of the input values. The output is a list of cutoffs and optional ties.
* Neither the spectral distance nor the degree distance determines the other. Two cubic graphs on six vertices have different spectral distances. A Laplacian cospectral pair on seven vertices has squared degree distances 4 and 8. The paper gives the edge lists and the common characteristic polynomial.
* For connected graphs of girth at least seven, including trees, the star is the unique nearest connected threshold graph in Euclidean transmission distance. A family of girth six fails this test. Subdividing one edge of a star gives the minimum positive squared distance among trees.
* Among all connected graphs of order at least four, the path uniquely maximizes the transmission distance for every finite $p$-norm with $p\ge1$. Orders four through nine use an integer enumeration included in the proof. The proof for larger orders is analytic.

## Sources, status and derivation, 2026-12-15

King supplies the questions and earlier metric. The threshold gap in [Hammer, Ibaraki and Simeone](https://doi.org/10.1137/0602006) uses half the absolute degree differences. We use [Bhattacharya, Sivasubramanian and Srinivasan, Theorem 2.1](https://www.math.iitb.ac.in/~krishnan/final-polytope-degree-partitions.pdf) on the order ideals of pairs, the [companion's additive degree calculation](../threshold-distance/main.tex), and the conjugate-spectrum result of [Merris](https://doi.org/10.1016/0024-3795(94)90361-1) and [Hammer and Kelmans](https://www.sciencedirect.com/science/article/pii/0166218X9400049J). The distinction between degrees and Laplacian spectra has prior literature, including [Laplacian cospectral examples](https://www.gerad.ca/en/papers/G-2016-127.pdf#page=7). We claim no priority for the underlying graphs. We located our seven-vertex witness by appending a vertex with each possible nonempty neighborhood to representatives of six-vertex connected graphs. The test saves the actual witness and recomputes its polynomial and distances.

Searches included King's title and variants, Euclidean and convex projection to threshold partitions, order ideals, nearest Laplacian spectra, threshold gap, majorization, cospectral degree lists, transmission sequences and weighted sums of distances on trees. I did not locate a prior common score rule or the stated transmission extrema. Priority is uncertain.

The spectral formula came from tracking the rank of each endpoint's degree increment in the conjugate partition. The adjacent pair contributes two consecutive increments in the same position. For even convex losses the first differences have opposite signs at reflected arguments, so the same score test works. This gives a partial-sum comparison by applying the rule to positive parts.

The transmission problem becomes a degree projection with a compulsory first row. I initially sought a girth-six guarantee for the star. A graph joining three hubs through repeated small trees exposed the obstruction. For the path maximum I first compared sums of squares by factoring the difference. Using all largest partial sums gave a stronger simultaneous inequality. The initial spanning-tree bound missed order seven by one unit. Separating graphs with a universal vertex lowers the negative error bound enough to cover it.

## Reproduction

Python 3.9 or later suffices. Run from this folder with assertions enabled.

~~~sh
for test in norms transmission projections laplacian
do
    python3 -B "$test.py" | diff -u "$test.txt" -
done
~~~

The essential finite proof is [norms.py](norms.py). It uses exact comparisons of integer vectors and records [all six rows of the table](norms.txt). The other scripts test the projection formulas, ties, transmission extrema, polynomial identities and examples. The multiset tree generator in [graphs.py](graphs.py) adapts our [triplet Sombor code](../triplet-sombor/check.py). The polynomial routine uses the standard Newton identities. No external source code was copied.

Next action is to investigate extremizers for the spectral distance itself and to seek a proof of the small transmission orders without enumeration.
