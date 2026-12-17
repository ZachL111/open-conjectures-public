# Three consecutive degrees in edge reconstruction

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Partial result on edge reconstruction · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:49:16Z · Original manuscript completed 2026-12-17T15:27:46Z

[Paper (PDF)](edge-degrees.pdf) · [LaTeX](main.tex) · [Lean](lean/EdgePaths.lean) · [Verification program](verify.py) · [Transcript](verify.txt)

[Harary's edge reconstruction conjecture](https://en.wikipedia.org/wiki/Reconstruction_conjecture) asks whether every finite simple graph with at least four edges is determined by the multiset of its single-edge deletions. All vertices remain in each card.

## Result

Suppose a graph with at least four edges has a nonisomorphic mate with the same edge deck. Discard isolates. Choose a nonempty set of positive degree values, each having neither neighboring value among the positive degrees. Remove all vertices of those degrees at once. The proposed theorem gives the following necessary conditions on the remaining graph.

- It is nonempty and has no isolates.
- Each smallest component, minimizing vertex count and then edge count, contains three consecutive degrees of its own.
- Every component contains a vertex whose degree and two preceding degrees all occur in the remaining graph.
- Each smallest component is 1-swappable. Every edge can be replaced with a nonedge to get an isomorphic component. The degree test can be repeated on such a component if it contains a separated degree value.

For example, if 2 is the smallest degree, 3 is absent, and removing the degree-2 vertices leaves only degrees 4 and 5, the graph is edge reconstructible. The initial degree set could contain 4, 5 and 6. Theorem 3 gives a local condition that can also apply when the next degree after the minimum is present.

This is a partial result. It leaves the unrestricted conjecture open.

## Proof and formal scope

Write the degree of a remaining vertex as its degree within the remaining graph plus its count of neighbors in the deleted classes. Moving attachments one at a time preserves the remaining graph. For an internal edge replacement the counts at the labels stay fixed. The proof confines such replacements to a component and shows that two vertices exchanging remaining degrees have equal counts.

If the component has no three consecutive degrees, call a vertex a base vertex when its remaining degree has no predecessor in the component. A shortest path argument brings a base vertex to a vertex with positive count. For the second path argument, first clear the neighbor's count. This prevents the positive endpoint from being the recipient of the replacement edge.

Lean 4.33.1 with Std checks the abstract operations in [EdgePaths.lean](lean/EdgePaths.lean). The theorem `EdgePaths.System.impossible` proves that the stated local assumptions cannot hold on a nonempty system of realizations. It includes both path arguments and repeated clearing from single transfers. The graph-theoretic derivation of the assumptions, the degree and component counts, and the application to edge decks remain in the paper. The printed axiom dependencies of the final theorem are `propext` and `Quot.sound`.

## Context and priority

- [Myrvold, Ellingham and Hoffman (1987)](https://doi.org/10.1002/jgt.3190110304) prove the classical three-consecutive-degrees condition for the original degree sequence. Our proposed condition concerns the remaining degrees after removal of selected classes and individual components.
- [Minimum degrees and four-vertex paths in edge reconstruction](https://github.com/1337isnot1337/solved-conjectures/tree/66011b0f6f3f049f730395861fbfef963a824fca/results/edge-reconstruction) gives the minimum-layer transfer preserving the remaining degree. We use that argument with a union of classes. This collection’s companion draft *Minimum degrees and the edge deck* considers related restrictions on minimum-layer deletion. The present proof is self-contained.
- [Froncek, Hlavacek and Rosenberg (2014)](https://ajc.maths.uq.edu.au/pdf/58/ajc_v58_p001.pdf) introduce the swapping number and classify 1-swappable trees and unicyclic graphs.

The 17 December search included web sources and GitHub code and commits. Queries paired edge reconstruction with three consecutive degrees, degree gaps, tridegreed graphs, minimum degree, Myrvold, degree layers and 1-swappability. I found the classical original-degree result and the earlier transfer argument. I did not find the stated component condition or the iterated test. Search coverage cannot establish priority. Independent review remains pending.

## Reproduction

Run the following with Python 3.10 or later, Lean 4.33.1 and pdfLaTeX.

```sh
python3 -I verify.py | diff -u verify.txt -
lean lean/EdgePaths.lean
pdflatex -no-shell-escape -halt-on-error -jobname=edge-degrees main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=edge-degrees main.tex
```

The verifier tests necessary conditions on one-edge replacements of connected graphs of orders 4 through 7 with at least four edges, retaining all labelings with sorted degrees. It also tries to form a nonempty system closed under the two path rules on up to five vertices with counts 0 through 2, and checks the example family through 40 copies. These are finite consistency checks. The proof uses no finite enumeration.

OpenAI Codex developed this preprint and its checks.

## Formal scope

Path reductions and iteration of attachment removal from the local move rules. Derivation from the edge deck and the component arguments remain on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
