# Three conjectures on the triplet Sombor index

**[Lean-verified solution of Conjecture 2](lean/) and candidate proofs for Conjectures 1 and 3, 2026-12-15.** The [paper](triplet-sombor.pdf) and [source](main.tex) give proofs of all three conjectures on pp. 475–476 of [Ding, Zuo and Jahanbani](https://doi.org/10.46793/match.98-1.46726). The paper is assigned to MATCH 98 (2027). Its [publisher PDF](https://match.pmf.kg.ac.rs/electronic_versions/Match98/n1/match98n1_457-476.pdf) was already available when consulted on December 15, 2026.

For a finite simple graph, the triplet Sombor index sums the Euclidean norm of the three full vertex degrees over each unordered triple inducing a connected graph.

1. At order $n\ge5$, among connected unicyclic graphs, the first minimum is a triangle with a path of length $n-3$ attached at one vertex. The second minimum is the cycle. The maximum is the star with one extra edge.
2. At order $n\ge4$ the balanced complete bipartite graph maximizes among all triangle-free graphs, including disconnected ones.
3. At order $n\ge6$ the minimum among nonpath trees is the tree with three legs of lengths $1,1,n-3$. At fixed maximum degree $3\le D\le n-3$ the minimizing tree is a star with every subdivision on one edge. The same tree minimizes among connected graphs with that prescribed maximum degree.

The proofs give uniqueness up to isomorphism throughout.

## Research record

[Sultan, Shaveisi and Edalatzadeh](https://doi.org/10.46793/match.97-3.18026) introduced the index. Ding et al. supply the wedge counting identity, the spider formulas, strict monotonicity under connected extensions, and the problem statements. They report computational checks for connected unicyclic graphs through order 12, triangle-free graphs through order 10 and trees through order 14.

I first bounded wedges centered at a vertex by replacing both outer degrees with the largest allowed by triangle-freeness. An edge sum normalized by the reciprocal degrees then reduces the problem to two part sizes. Expressing its square through their product proves strict balancing, including odd orders. For trees, I subtracted the contribution of an all-degree-two triple at each step down an attached subtree. This produces a positive lower bound for every nontrivial attachment at a high degree, with a larger penalty for any further branching. A triangle is the only unicyclic shape where counting triples by centers overcounts, which isolates the minimum exception. The maximum follows by prefix degree bounds with separate cases for three or more nonleaves.

I searched before and after deriving the arguments for the authors, title, conjecture numbers, triplet Sombor and TSO, connected triples, triangle-free and unicyclic graphs, balanced complete bipartite extremizers, spiders, fixed maximum degree, solutions, corrections, 2026, 2027, arXiv, Zenodo and GitHub. I found no indexed resolution or stronger result implying the conjectures. The recent publication date limits what this search can establish about priority.

## Reproduction

Run the following from this directory with Python 3.9 or later.

~~~sh
python3 -B check.py
~~~

The [saved output](check.txt) covers all nonpath unordered rooted trees on 6 through 14 vertices, unicyclic graphs up to isomorphism on 5 through 14 vertices, and all labeled triangle-free graphs on 4 through 7 vertices. The tree and cycle generators adapt my [earlier enumeration](../euler-ranks/check.py). The other routines were written for this investigation. Direct enumeration of connected triples checks the inequalities and the predicted equality cases using exact square-root intervals. The finite tests are self-checks.

A second pass checked the rooted induction, the two small orders for the unicyclic maximum, both polynomials in the balancing calculation and the equality argument. Reproduced the complete saved output. The [Lean build](lean/lean-check.txt) then checked the full triangle-free claim and all equality cases. An exact three-point polynomial identity replaced the derivatives for the monotonicity steps. The next step is to formalize the rooted estimate or seek an independent review of the remaining two results.
