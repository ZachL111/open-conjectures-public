# Elliptic Sombor extrema for trees with matching and degree constraints

**Candidate proofs, 2026-12-15.** The [combined paper (PDF)](elliptic-trees.pdf) and [source](main.tex) addresses [Ali et al., Problems 2.1.1 and 2.1.2, pp. 103–104](https://doi.org/10.47443/dml.2026.056). See the original research records for [matching number](../elliptic-matching/README.md), [maximum-degree multiplicity](../elliptic-count/README.md) and [literature searches](../elliptic-count/LOG.md). The manuscript includes stronger fixed-degree results than the [original reduction](../elliptic-count/FIXED.md).

## New argument, 2026-12-15

At a fixed count $r$ and prescribed maximum degree $D$ the previous reduction still enumerated marked trees on up to $2r-2$ vertices. I considered deleting an unmarked branch vertex adjacent to a marked vertex. Joining components solely through marked leaves would lower the surviving unmarked neighbors' degrees. A path through components using one original neighbor in each component and an additional marked leaf at each internal component preserves all remaining unmarked labels. A bound on the mixed derivative deficit proves the move strictly improves any direct mixed edge. Consequently the only direct edges needed when extra branches occur are among those branches. They form an arbitrary forest subject to two additive constraints. This gives a dynamic program with polynomially many arithmetic operations and radical comparisons in $r$, plus a direct rule through degree 40. The examples at degrees 19 and 41 show both transitions occur.

I checked the publication metadata, hypotheses and problem context in the sources cited in the manuscript. Additional December 15 searches included elliptic Sombor, matching minimum, prescribed degree, multiplicity, vertex cover, subdivisions, weighted forest, degree 19, branching vertices, chemical trees and 2026. No prior general solution of either numbered problem was identified. Priority remains uncertain. A nearby segment-count problem is already answered by [Sekar et al.](https://doi.org/10.1007/s10878-026-01456-x), so it is excluded. No external code was used.

## Reproduction

Run these commands from this directory using Python 3.9 or later.

~~~sh
python3 ../elliptic-matching/check.py
python3 ../elliptic-count/check.py
python3 ../elliptic-count/branching.py
python3 check.py
~~~

Compare the three original scripts with their adjacent `check.txt` files, and the branching test with [branching.txt](../elliptic-count/branching.txt). The first three commands test actual trees. The new script uses the [Prüfer correspondence](https://en.wikipedia.org/wiki/Pr%C3%BCfer_sequence) to generate all 596 marked skeletons for $2\le r\le5$ with the first $r$ vertices marked, all remaining vertices of degree at least three, and at most $r-2$ remaining vertices. The script tests 480 parameter triples, comparing the forest recurrence against a separate enumeration of all optimal subdivision choices by edge type. It checks the direct rule for all listed degrees up to 40 and tests the threshold inequalities by integer square-root bounds. These finite tests leave the proof at arbitrary parameters for independent review.

A second internal pass checked the cover charges, the root changes in the degree transfer, the reconnection using marked leaves, and the reconstruction of the forest completions. External review is pending.


## Further consequences · 2026-12-15

A strict majorization comparison also identifies all maximizing lists for a given number of branching vertices under an arbitrary degree cap, including cap four. The [survey, p. 104](https://www.dmlett.com/archive/v17/DML26_v17_pp101-112.pdf#page=4) mentions this maximum near Problem 2.1.2. For fixed maximum degree alone, [Zhang et al., Corollary 3.2](https://match.pmf.kg.ac.rs/electronic_versions/Match78/n2/match78n2_307-322.pdf#page=10) already give the maximizing value and a greedy maximizer. The paper credits their theorem. These are consequences of the comparison and receive no separate originality claim. A fresh search checked branching-count, degree-cap and majorization variants. The new [program](../elliptic-count/branching.py) performed 1,592,275 comparisons across 68 classes and checked attainment and all equality tests.
