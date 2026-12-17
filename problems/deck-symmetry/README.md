# Alternating groups and graph reconstruction

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Sufficient conditions for graph reconstruction · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:29:56Z · Original manuscript completed 2026-12-17T17:05:03Z

[Paper (PDF)](deck-symmetry.pdf) · [LaTeX](main.tex) · [Finite checks](verify.py) · [Transcript](verify.txt)

## Main result

A multiset of more than $10a^{3/2}$ subsets of an $a$-set is reconstructed up to permutations of that set from its single-occurrence deletions. Each deletion may be independently relabelled. Consequently a 2-connected bipartite graph of part sizes $2\le a\le b$ is vertex reconstructible for $b>10a^{3/2}$.

The preceding [component analysis](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/deck-components/) gives a threshold quadratic in $a$, which can be numerically stronger at modest sizes. For example, at $a=10{,}000$ the new sufficient condition begins at $b=10{,}000{,}001$. The proof improves the exponent even for the deletion problem in which we only get cards from the larger part, with sides distinguished.

For both graph decks there is a component version. Let $A$ be a set of $a$ vertices. Count components of the remaining graph with their incident edges to $A$. More than $10a^{3/2}$ counted components suffice under the following hypotheses.

- For the vertex deck, degrees on $A$ differ by at least two from degrees outside $A$. Count all components.
- For the edge deck, the graph has at least four edges and $A$ consists of all vertices of degree at least $D$. Count only components containing edges. Require either that every remaining isolate has at most $\sqrt a$ neighbors in $A$, or that $D+6a\log_2 a\le 2^{\sqrt a-2}/a$.
- In both cases each counted component, disregarding attachments, must have an automorphism group with no section isomorphic to the alternating group of degree $\max(5,\lceil2\sqrt a\rceil-4)$. It suffices that each such component have order at most $\sqrt a$. For $a\ge100$, maximum degree at most $\sqrt a$ and order at most $2^{\sqrt a-4}$ also suffice.

The component criterion for the edge deck includes a separate bound on the number of distinct isolated labels that can be removed while preserving the high degree set. Both unrestricted graph conjectures remain open.

## Main proof steps to check

1. A collision yields a signed array with lowering equations. Restricting to positions above a multiplicity threshold $j$ leaves the equations intact between those letters. Its support is a union of at most two orbits on those positions.
2. If an alternating group on many of these positions acts while fixing the rest, a larger group including odd permutations acts as well. The proof uses Babai’s unaffected stabilizer theorem twice. A conjugation first permits an interchange to agree with a fixed permutation on two designated blocks. A second use moves an arbitrary exterior block into a fixed block while preserving incidences in the two types being compared.
3. A symmetric group acting on more than $r_j$ positions is impossible by the multilinear form of the lowering equations. Decomposing the remaining group using three-cycles bounds the number of occurrences of levels at least $j$ by $4\sqrt a\,r_j$. Summing the bounds yields the exponent $3/2$.

## Context and priority

- [Radcliffe and Scott (2006)](https://doi.org/10.1007/s00373-006-0675-y) develop reconstruction under group actions. The question here fixes the original multiset size and deletes one occurrence.
- The signed polynomial, component reduction and induced embeddings build on [Cogentic](https://github.com/google-research/google-research/blob/4a7bc8ab0bc770e71a259b7966c500496b99010a/cogentic_research_papers/edge_reconstruction/paper.pdf), [Dugongue](https://github.com/Dugongue/MathProofs/blob/192307d9a80fbdb705dfec7c7cfdc3a71d76225b/AtlasExtensions/Decks.md), and the companion [multiset paper](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/deck-components/). We give the required reductions in full.
- [Babai, Theorem 8.3.5](https://arxiv.org/abs/1512.03547) supplies the unaffected stabilizer theorem. [Dixon and Mortimer, §5.2](https://doi.org/10.1007/978-1-4612-0731-3) and [Pokutta's exposition](https://lemmata.iol.berlin/small-index-subgroups/) supply the small-index and three-cycle statements. The proof uses results depending on the classification of finite simple groups.
- [Ivanov](https://arxiv.org/abs/2608.11930) uses alternating groups acting on distinguished vertices to produce graphs with a large fraction of common cards. That is a different question. The lifting lemma here explains an obstruction to realizing precisely an alternating group on many positions in a small incidence structure.

The 17 December search included the web, arXiv full text, GitHub code and commit searches. Terms included graph reconstruction, multiset reconstruction, bipartite decks, unbalanced bipartitions, degree thresholds, repeated neighborhoods, alternating groups, three-cycles, and unaffected stabilizers. No earlier subquadratic threshold in this setting was identified. Search coverage was incomplete and priority remains uncertain.

## Reproduction

Use Python 3.10 or later and pdfLaTeX with Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=deck-symmetry main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=deck-symmetry main.tex
~~~

The verifier checks finite ranges of the integer inequalities, restricted signed arrays, histogram tails and the centered coefficient estimate. The proof does not rely on these computations. No formal verification is claimed. OpenAI Codex developed the manuscript and tests with parallel internal review. Independent expert review is outstanding.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
