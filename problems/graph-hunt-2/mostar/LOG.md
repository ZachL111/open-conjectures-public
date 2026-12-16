# Research record · 2026-12-15

## Selection and status

1. [Henning, Pardey, Rautenbach and Werner](https://doi.org/10.1016/j.disopt.2024.100861), [preprint p. 2 and Lemmas 3–4](https://arxiv.org/pdf/2306.09089#page=2), gave the original asymptotic bounded-degree question, a family of regular tree-based examples and an oriented defect bound. Initial approach here was to charge a shortest path between each pair to its minority endpoints, then combine the authors' geometrically spaced examples after subdividing one edge at each root. The first idea only gives a single logarithmic factor with leading constant one.
2. [Nathan Orlando Gowda, v1.0, 2026-12-11](https://doi.org/10.5281/zenodo.25101492) already supplied the needed general upper bound. [v2.0, 2026-12-12](https://doi.org/10.5281/zenodo.25114595) also gives the all-orders construction. The earlier question was retired without any original solution claim. The [aiXiv entry](https://aixiv.online/abs/2612.03940) still summarized v1.0 when checked. Its identifier belongs to aiXiv. The same number on arXiv refers to a different paper.
3. [Gowda v2.0, §5, Conjecture 14](https://github.com/nathanorlandogowda/mostar-bounded-degree/blob/b762d69879cc07c1e4464c857c3a60f7514e358f/paper/paper.tex#L218-L227) explicitly asks for the factor two in the general bound. The exact source was checked against the tagged release. The [author's repository](https://github.com/nathanorlandogowda/mostar-bounded-degree) listed the factor two as conjectural, with exhaustive unweighted checks through order 9, and had no public issues when checked. Theorem 1 proves the factor one, Lemma 5 gives the transmission identity, Remark 13 records tree equality and §5 identifies the bounded-degree consequence. These are credited background.

## Derivation

* A first attempt at charging each pair via one geodesic failed to find the factor two. I then tried to find a single vertex that can be reached from every source along paths decreasing in transmission. A single global sink is not guaranteed.
* I split the deficit into contributions by source vertex, allowing a half charge for ties. The oriented counting idea is related to HPRW Lemma 3. The key observation here was that along **any** path between two vertices the sum of their charges dominates the distance. The difference of charges telescopes when signed according to the path. Two edge-disjoint paths then suffice. The final proof instead counts level cuts directly, avoiding a path existence theorem. Minimizing total charge at a vertex gives a center certifying all source distances in a bridgeless graph.
* A bridge may permit only a single crossing. I introduced vertex weights to collapse each side into the other and obtained an exact additive formula for the gap across a bridge. Strictness comes from an unused edge outside a shortest-path tree if equality is assumed in a nontrivial bridgeless graph.
* These arguments and the testing code were developed here. Searches after derivation included “Gowda Mostar index sharp conjecture”, “Mostar twice minimum transmission”, “minimum status”, “proximity”, “total transmission irregularity”, “bridge”, “two edge-disjoint paths”, tree, weighted and bounded-degree variants and errata. No earlier proof of the factor two was located. This search cannot establish priority, especially given the very recent posting and indexing delay.

## Verification

Run `python3 check.py` here and compare with [check.txt](check.txt). On 2026-12-15 the self-check passed on all 27,476 connected **labeled** simple graphs of orders 1 through 6 and 96 seeded connected graphs of orders 7 through 30. Each edge subset is enumerated once in the small range, including the empty order-one graph. Each graph gets three assignments of positive integer weights, including unit weights, and both tie conventions. The program computes the Mostar index directly from distances and strict comparisons, then checks the orientation identity, the two-sided cut estimate in bridgeless graphs, the bridge decompositions and the equality condition. These finite checks supplement the proof. They do not constitute independent review or formal verification.

Next action is independent review of the exact conjecture, the tie convention, the two-cut estimate and the weighted bridge reduction. The leading constant in the separate bounded-degree extremal question remains open in the source.


## Sharp coefficient investigation · 2026-12-15

The end of Gowda v2.0 §5 explicitly raises the leading coefficient. HPRW's regular rooted trees with complete bipartite leaf attachments and their Lemma 3 motivated trying to count source-specific orientation disagreements in a tree with degree-completing attachments. Their auxiliary construction and Gowda's geometric assembly are different from the graphs used in the candidate proof.

1. Pairwise charging on a geodesic alone loses a factor two. I used a midpoint edge with few minority vertices to show that most pairs in a near-extremal graph must be almost twice the usual degree-based distance scale apart. A second factor of two comes from the level-cut argument away from bridges. Counting deficient vertices and ties on disjoint odd cycles controls bridge-tree leaves and bounds the number of pairs for which bridges interfere. See [BOUNDED.md](BOUNDED.md).
2. Attempts to complete a single regular tree locally run into a degree congruence at a bridge. Mirroring the tree through its leaves created an opposite orientation for many sources. I instead considered two parallel copies of the branching tree. A periodic separator forces the same unit distance difference across either pair of ports for all sources beyond the opposite pair. Charging the small cells touching each source separately allows the spacing of separators to tend to infinity. See [CONSTRUCTION.md](CONSTRUCTION.md).
3. [sharp.py](sharp.py) was written here to check all source vertices of 13 finite examples, including every separator port and interior vertex. All passed. The output is [sharp.txt](sharp.txt). As a check independent of the recursive height formula, it computes heights using distances from the two roots. These are self-tests, not an external audit.
4. Searches for “Mostar index bounded maximum degree” with sharp coefficient, logarithmic deficit, parallel trees, two trees, Gowda, HPRW, all orders, 2026 and transmission variants located the sources above but no matching sharp result. Priority remains uncertain. The next step is independent review of the source-location cases in the separator proof and the exceptional-pair count in the upper bound.

### 2026-12-15 · Orientation and error term

The lead agent found an alternative center proof for arbitrary orientations. The level-cut inequality loses one distance unit per separating bridge, and projecting balls to the bridge tree recovers a common block. The residual there selects a single center simultaneously for all sources. An initial attempt to infer a linear correction in cycle rank from the minimizing vertex was inconclusive. The test in rank_scan.py concerns unit weights only.

The lead agent then replaced the constant separator spacing of the construction by powers of two measured from the bottom. Summing squares of exceptional cell sizes across a band instead of taking a maximum proves the smaller remainder in [DYADIC.md](DYADIC.md).

### 2026-12-15 · Source checks and supplementary experiments

Checked the [pinned PDF](https://github.com/nathanorlandogowda/mostar-bounded-degree/blob/b762d69879cc07c1e4464c857c3a60f7514e358f/paper/paper.pdf) on p. 7. It labels the assertion Conjecture 14 and explicitly describes the remaining constant question. A further search on bounded maximum degree, logarithmic correction, sharp Mostar coefficient, paired trees and Gowda found no other matching result. This remains a limited search. Recompiled Projection, Cuts and Weighted in a fresh directory using Lean 4.33.1 and the exact pinned Mathlib revision. Inspected the strict side comparisons, finite graph edge set, transmission minimum and unit-weight specialization.

Run `python3 -B dyadic.py` for the varying separator schedule. It checks the order gaps starting at the smallest constructed order through 2,000 for each cap 3 through 9, then nine graphs with padding. In setting up this test the first target was initially below the one-node construction size. The actual first size is $2+2\Delta(\Delta-1)$. The analytical result is asymptotic. See [dyadic.txt](dyadic.txt).

For supplemental experiments use [nauty](https://pallini.di.uniroma1.it/) 2.8.9's geng, with [graph6 encoding](https://users.cecs.anu.edu.au/~bdm/data/formats.txt). The short-form parser, distance checks and orientation traversal were written here. Run with the generator on PATH.

```sh
for i in 1 2 3 4 5 6; do geng -cq "$i"; done | python3 -B orientations.py
for i in 1 2 3 4 5 6 7 8 9; do geng -cq "$i"; done | python3 -B rank_scan.py
```

The first run checked all 141,359 orientations of the 143 representatives. The second used 273,193 connected graphs and found that the smallest positive-rank value of $(nm-\mathrm{Mo}-2s)/(m-n+1)$ in each order 3 through 9 was 5. The script checks a weaker inequality directly and prints the exact minima. This is experimental evidence only.

### 2026-12-15 · Formal equality and full source check

The lead agent reran the six-module check with warnings as errors in a clean compilation directory. Its output matched [lean-check.txt](lean/lean-check.txt). The formal problem in [Mostar.lean](lean/Mostar.lean) counts vertices closer to one endpoint by cardinality, adds over unordered edges and states both the inequality and the exact equality characterization. These declarations passed with standard Lean axioms. The formal proof uses a closely related two-center reduction instead of the paper's bridge tree. The coefficient in the bounded-degree problem is a separate candidate result.
