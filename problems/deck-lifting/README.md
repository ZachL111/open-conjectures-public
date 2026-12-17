# Alternating sections and reconstruction

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Reconstruction with an unbalanced bipartition · Unrefereed preprint · Version 1**  
Published 2026-12-17T19:07:04Z · Original manuscript completed 2026-12-17T19:06:55Z

[Paper (PDF)](deck-lifting.pdf) · [LaTeX](main.tex) · [Lean induction](lean/Relations.lean) · [Axioms](lean.txt) · [Finite checks](verify.py) · [Transcript](verify.txt)

## Results

For $a\ge2$ let $L=\lceil\log_2(16a^3)\rceil$ and put

$$
 B(a)=\frac{128aL^3}{(\log_2 L)^2}.
$$

- A multiset of more than $B(a)$ subsets of an $a$-set is determined up to ground-set permutation by its independently relabelled single-occurrence deletions.
- Every bipartite graph with parts of sizes $a$ and $b>B(a)$ is vertex reconstructible. Among connected bipartite graphs with those part sizes even the connected cards obtained by deleting from the larger part suffice.
- Theorem 2 gives vertex and edge reconstruction criteria after removing $a$ vertices, using the same bound for the number of remaining components. The degree, isolate and component symmetry hypotheses are specified there.

The bound is $O(a(\log a)^3/(\log\log a)^2)$. It improves the exponent in [Pairs and graph reconstruction](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/deck-pairs) asymptotically. That earlier threshold is numerically smaller for many values of $a$. The unrestricted graph conjectures and a linear-size sufficient condition for the one-sided multiset problem remain open here.

## A permutation group result

Suppose a permutation group on $N$ points maps onto the alternating group of degree $d$. Use an integer $L\ge\max(7,\lceil\log_2(2N)\rceil)$. If $d\ge16L^2/\log_2 L$, then on the union of the two domains the group preserving each orbit of ordered $L$-tuples induces every permutation on the second domain.

In particular, a colored graph whose automorphisms induce exactly the alternating group on an invariant $d$-set requires at least $2^{\Omega(\sqrt{d\log d})}$ vertices. This allows an arbitrary kernel. [Ivanov](https://arxiv.org/abs/2608.11930) uses alternating actions to produce large overlaps between decks.

## Points to check

1. For local equations on finite abelian groups, projecting onto summands containing one index reduces the size of the indexing sets. Lifting each resulting small relation and moving that index using four fresh points gives a bound for generating the original relations.
2. An inclusion-minimal subgroup surjecting onto the alternating group has nilpotent kernel. [Babai's unaffected stabilizer theorem](https://arxiv.org/abs/1512.03547) supplies simultaneous fixation. The perfect subgroup over any five points then acts trivially on every fiber whose indices avoid those points. This permits the use of the local equations on successive derived quotients.
3. At the first large step of a chain of block systems, large group order forces a diagonal action on bundles. A commutator calculation isolates the internal changes available in two bundles. A short chain of stabilizers suffices to detect possible internal swaps by their effect on bundle counts.
4. Applying the group bounds to the signed arrays in the previous paper controls the number of positions at or above each multiplicity. Summing these bounds proves the stated threshold.

The proof uses classification-dependent results. The local equations are related to [Church and Ellenberg](https://arxiv.org/abs/1506.01022), with lifts that can act differently on coefficients. The deck reductions build on [Cogentic](https://github.com/google-research/google-research/blob/4a7bc8ab0bc770e71a259b7966c500496b99010a/cogentic_research_papers/edge_reconstruction/paper.pdf), [Dugongue](https://github.com/Dugongue/MathProofs/blob/192307d9a80fbdb705dfec7c7cfdc3a71d76225b/AtlasExtensions/Decks.md) and the [component paper](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/deck-components). Searches on 17 December 2026 covered web results, arXiv full text and GitHub code and commits for bipartite reconstruction, multiset decks, alternating actions, unaffected stabilizers and closure. No matching result was identified. Coverage is incomplete and priority remains uncertain. OpenAI Codex prepared this preprint and its checks for independent expert review.

## Reproduction

With Python 3.10 or later, pdfLaTeX, Lean and Mathlib 4.33.1, in an environment with Mathlib on the Lean search path, run

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=deck-lifting main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=deck-lifting main.tex
~~~

Lean verifies the subgroup induction in Lemma 3. It assumes the splitting, projection, terminal generation and transport properties of the formal combinations. Their realization, finite abelian duality, the permutation group theory and the reconstruction theorems are written proofs.

The Python checks test the numerical inequalities for $7\le L\le2048$, the relation bound on three binary systems of 4,080 generators each and the internal swap argument on three bundles of size three for four coordinate groups. The checks reused from the preceding paper cover the centered coefficient estimate, swaps between parts and 1,806 connected incidence multisets with at least three retained cards. The five repeated restricted decks in that small range are below the proposed threshold.

## Formal scope

The subgroup elimination induction assuming the stated support and transport properties. The permutation group and reconstruction arguments are on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
