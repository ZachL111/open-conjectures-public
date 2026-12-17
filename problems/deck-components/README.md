# Multisets and components in graph reconstruction

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Partial results on vertex and edge reconstruction · Unrefereed preprint · Version 1**  
Published 2026-12-17T16:55:56Z · Original manuscript completed 2026-12-17T16:08:53Z

[Paper (PDF)](deck-components.pdf) · [LaTeX](main.tex) · [Verifier](verify.py) · [Transcript](verify.txt)

## Results

The [vertex and edge reconstruction conjectures](https://en.wikipedia.org/wiki/Reconstruction_conjecture) ask whether the respective decks of unlabelled single deletions determine a finite simple graph. Multiplicities count, and an edge deletion keeps all vertices. The following are proposed partial results.

- A 2-connected bipartite graph with part sizes $3\le a\le b$ is vertex reconstructible if $b\ge\binom a2$. For example, part sizes 15 and 105 suffice. For any fixed $\epsilon>0$ and sufficiently large $a$, the bound improves to $b\ge(5/16+\epsilon)a^2$. No explicit onset is claimed.
- For $b\ge a+2$ it also suffices that the distinct neighborhoods of vertices on the larger side have pairwise distinct multiplicities. For example, multiplicities 1, 2, 3 and 4 satisfy this test. Four different neighborhoods each occurring once do not.
- If a set of $a\ge2$ vertices has all its degrees at distance at least two from the degrees outside it, more than $\binom a2+1$ remaining components imply vertex reconstruction.
- Removing all $a\ge2$ vertices of degree at least a given cutoff does not need a degree gap for the edge version. More than $\binom a2+1$ remaining components containing edges imply edge reconstruction for graphs with at least four edges.

The asymptotic improvement uses the classical [simplicity of the alternating group](https://kconrad.math.uconn.edu/blurbs/grouptheory/transitive.pdf). On a set of $q\ge5$ uniquely occurring multiplicities, cancellation forces every even permutation to act while excluding every odd permutation. If $q>a/2$, the incidences with the smaller side force the odd permutations to act as well. This caps the gap between the two longest blocks in the factorial product.

These conditions give ordinary reconstruction, with no prior knowledge of a competing graph's class or partition. The paper includes stronger tests using the automorphisms of the removed subgraph and the component multiplicities with exact attachments. For instance, when all $t\ge3$ counted types are distinct, the numerical test reduces to $2^{t-1}>|\operatorname{Aut}(G[A])|$, where $A$ is the removed set. Both general graph conjectures remain open.

## A sharp multiset result

Let a finite group of order at most $a!$ act on a finite set, where $a\ge2$. The deck of a multiset records, once per occurrence, the orbit after that occurrence is deleted. The proposed theorem reconstructs every multiset of size greater than $\binom a2+1$ up to the action. When $a\ge3$ the boundary size also suffices if the action has no two-element orbit.

The example at equality uses the natural action on $a$ positions with multiplicities $0,1,\ldots,a-1$, plus one occurrence on either of two positions exchanged by odd permutations. It proves sharpness across group actions. This example gives no graph counterexample.

For a collision of two orbits at size at least three, form the difference of their orbit sums of monomials. Exponent vectors have a common histogram, and decreasing a multiplicity cancels. Restrict the operations that decrease the highest multiplicity to the positions where that multiplicity ever occurs. A commutator counts how many positions are needed. Induction on slices at those positions gives at least $\prod_i(1+\mu_i)$ nonzero terms for multiplicity vector $\mu$. This product bound gives the threshold. Graph components enter because a signed identity for removing one vertex or edge within a component implies the identity for removing a whole component.

## Context and priority

- [Radcliffe and Scott, Reconstructing under group actions (2006)](https://doi.org/10.1007/s00373-006-0675-y) develop the group action framework for sets and multisets. Their general reconstruction numbers concern decks of a specified subobject size. Here we study single deletions at a specified original size.
- [Cogentic, Unconditional Edge Reconstruction of Simple Graphs of Linear Density (2026)](https://github.com/google-research/google-research/blob/4a7bc8ab0bc770e71a259b7966c500496b99010a/cogentic_research_papers/edge_reconstruction/paper.pdf) introduces the degree threshold and signed polynomial used in the edge argument. Lemma 6.1 is the closest precursor to our component lemma. The paper includes the steps needed for both deletion models.
- [Dugongue, Repeated neighborhoods in an edge deck](https://github.com/Dugongue/MathProofs/blob/192307d9a80fbdb705dfec7c7cfdc3a71d76225b/AtlasExtensions/Decks.md) uses multiplicity changes, commutators and decreasing histograms. For one color and two occurrences each of multiplicities zero, one and two, that support estimate gives 28. The product bound here gives 36.
- [Farhadian, A Simple Explanation for the Reconstruction of Graphs](https://arxiv.org/abs/1704.01454) studies related reconstruction criteria involving distinguishable induced subgraphs and orbits. The bipartite argument here uses only connected cards and the neighborhood multiset under the symmetric group.

The 17 December search included web results, papers, GitHub code and commits. The terms included graph reconstruction, unbalanced bipartite parts, separator components, group action, multiset reconstruction, factorial support, multiplicity histograms and minimum support in Specht modules. I did not locate the stated sharp group threshold or the graph criteria in that search. The search is incomplete. Related bounds under other names could have priority. No claim of priority or external validation is made.

## Reproduction

Use Python 3.10 or later and pdfLaTeX.

```sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=deck-components main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=deck-components main.tex
```

The proof uses the integer comparisons for small factorials, three short recurrences and the four-by-six neighborhood enumeration. For the last step, the checker tests all 3,250 orbits of six-element multisets of subsets of a four-set, with the smaller side distinguished. The graph proof recovers the side from the ordinary deck. The other finite tests are consistency checks, including 39 permutation groups on at most four points, 11,978 multiset orbits of sizes 3 through 10, and the sharp examples for $2\le a\le7$. No formal verification of the general argument is claimed.

OpenAI Codex developed the manuscript and verification program with parallel internal review. Independent expert review remains pending.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
