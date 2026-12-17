# Negative dependence in random forests with vertex weights

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Partial solution for vertex-product weights · Unrefereed preprint · Version 1**  
Published 2026-12-17T11:35:22Z · Original manuscript completed 2026-12-17T11:06:46Z

[Paper (PDF)](vertex-forests.pdf) · [LaTeX](main.tex) · [Exact checker](verify.py) · [Output](verify.txt)

## Result and scope

Choose a spanning forest, including isolated vertices, with probability proportional to the product of its edge weights. The conjecture associated with Kahn, Pemantle, Grimmett and Winkler, and Semple and Welsh concerns negative correlation between individual edges on arbitrary finite graphs.

This draft gives a candidate proof of a stronger containment inequality for a restricted family. On a complete graph assign a nonnegative mass $x_i$ to each vertex and weight $x_ix_j$ to edge $ij$. For **any two disjoint sets of edges** $A,B$,

$$
\Pr(A\cup B\subseteq F)\le \Pr(A\subseteq F)\Pr(B\subseteq F).
$$

The sets may share vertices. The conclusion survives conditioning on any feasible list of further inclusions. A graph with an arbitrary weighted background and a set of vertices with proportional external attachments and product internal weights is also allowed, with the tested sets internal. In that setting any matching among those vertices has a Rayleigh marginal. Changing all its edge weights to arbitrary nonnegative values preserves pairwise negative correlation within the matching.

The corollary on page 5 gives full negative association **on a matching** when the matched endpoint masses agree as unordered pairs, with up to one exceptional edge. This includes any matching in the uniform complete graph. The deduction from the matching Rayleigh statement is an application of [Borcea, Brändén and Liggett, Corollary 6.6](https://arxiv.org/pdf/0707.2340#page=41) on almost symmetric measures. It allows conditioning on any feasible presence or absence pattern within that matching and changing the matching weights by arbitrary positive factors.

These results leave open the arbitrary-graph edge conjecture and general negative association for all increasing events. The six-vertex example on page 5 shows that even the three-edge matching marginal can fail the stronger property of real stability.

## What changes from earlier work

- [Grimmett and Winkler (2004)](https://doi.org/10.1002/rsa.20012) discuss the uniform conjecture. [Purbhoo, Conjecture 1.1](https://arxiv.org/pdf/2612.21051#page=1) gives the weighted question and attribution. [Purbhoo, Theorem 4.2 and Lemma 5.1](https://arxiv.org/pdf/2612.21051#page=12) supply the stable polynomial used here. His Theorem 1.2 proves the adjacent case. Section 2 of the draft specializes the marked-root argument to a diagonal matrix, including a direct proof of the imaginary averaging step. Purbhoo's preprint is dated December 2026.
- [Anish Gupta](https://github.com/agupta/math/tree/main/uniform-forests-complete-graphs) handles pairs in the uniform complete graph. [Yitzchak Shmalo](https://github.com/yspennstate/kn-forest-negative-correlation) gives a result at every common positive fugacity. In those cases all edge weights coincide. Contracting one forced edge doubles the weights from the merged vertex to its neighbors, so iteration of a single-fugacity pair result alone does not prove the containment inequality.
- [Çiçeksiz and Ravichandran](https://arxiv.org/abs/2610.00549) study general high-fugacity expansions. Their other results on the random-cluster model concern a different range and scaling of weights. The [connected-spanning-subgraph counterexamples](https://hexagonmath.org/pdf/2611.01368v1#page=19) explicitly distinguish the unrooted forest question.
- GitHub issue [OpenRSI #782](https://github.com/OpenRSI-Foundation/physics-commons/issues/782) concerns four marked endpoints forming a vertex cover. That allows more general weights on those attachments, while requiring that every edge touch a marked endpoint. Here the background can itself contain arbitrary edges.

The proposed new step is to split a single added vertex into two, then four, while keeping the total mass fixed. This represents the two-edge difference by two expressions in a single degree polynomial. Logarithmic differentiation gives one sign, and cancellation of diagonal terms in a double sum gives the other. The extension to containment events uses closure under contractions. The paper's proof assumes no computer calculation for these inequalities.

## Search record

On 17 December 2026, web and arXiv searches combined spanning forests, arboreal gas, Kahn, Rayleigh, complete graphs, rank-one weights, vertex weights, product weights, negative cylinders, matchings and negative association. The search included complete graphs and restricted neighborhoods, the preceding preprints and recent counterexamples.

GitHub code searches included `"negative correlation" "arboreal gas" "complete graph"`, `"rank-one" "spanning forests" "Rayleigh"`, `"Kahn" "forests" "negative correlation" "rank-one"` and Purbhoo's name or arXiv identifier. The results included Gupta's paper and bibliographic feeds. The Shmalo repository was also inspected directly. Commit and issue searches included the arboreal gas and rank-one queries. Relevant issue titles concerned complete bipartite, wheel, vertex-cover and other special cases. I found no matching general statement or immediate implication of the same scope. Recent, unindexed, private or differently worded results can escape this search. Priority remains unconfirmed.

## Reproduce and review

Use the standard library of Python 3.9 or newer. From this directory run

```sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
```

The program exhausts forests by the include-or-skip recursion for 216 weighted seven-vertex examples. It separately builds the star polynomial from the background partitions and checks the four contractions and the two signs using exact arithmetic. The six-vertex example uses rational weights and an integer cubic discriminant. To rebuild the paper, run the following command twice with TeX Live including Latin Modern.

```sh
pdflatex -halt-on-error -jobname=vertex-forests main.tex
```

OpenAI Codex produced the draft and script. External review and formal verification remain outstanding. Readers should check especially the shift of the attachment sum under a split, the two terms in equation (1), and the interpretation of parallel labels after conditioning.
