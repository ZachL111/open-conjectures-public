# Pairs and graph reconstruction

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Reconstruction under size and component hypotheses · Unrefereed preprint · Version 1**  
Published 2026-12-17T18:27:12Z · Original manuscript completed 2026-12-17T18:27:09Z

[Paper (PDF)](deck-pairs.pdf) · [LaTeX](main.tex) · [Lean proof](lean/Gluing.lean) · [Axioms](lean.txt) · [Finite checks](verify.py) · [Transcript](verify.txt)

## Results

Let $a\ge2$ and $b\ge a$.

- Every bipartite graph with parts of sizes $a,b$ is vertex reconstructible for $b>48a^{4/3}$. In the connected case, given the part sizes, even the connected cards from deletions in the larger part suffice among connected bipartite graphs of those sizes. A path construction gives collisions for this restricted deck at $b=a+1$ for all $a\ge3$.
- For a 2-connected bipartite graph $b>39a^{4/3}$ suffices. This threshold also works for a multiset of $b$ subsets of an $a$-set under independently relabelled single-occurrence deletions.
- For both graph decks we give component criteria at $39a^{4/3}$ after removing $a$ vertices. The vertex result assumes a degree gap of two across the partition. For the edge result the removed vertices form the set at or above a degree threshold. Only components containing edges are counted there, and the remaining isolates must have at most $a^3$ distinct neighborhoods. In both versions each counted component must have automorphism group with no alternating section of degree $\max(5,\lceil8a^{1/3}\rceil-12)$.

The [preceding result](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/deck-symmetry) used $10a^{3/2}$ for multisets and 2-connected bipartite graphs, which gives a smaller numerical threshold at small $a$. Both unrestricted reconstruction conjectures remain open here.

## Proof and review

1. The transposition lifting lemma allows supports of size two on the ground set. After fixing the action on a core, the possible restrictions to small lists of remaining indices are cosets. A bound on subgroup chains forces a run of equal extension counts. This permits a global choice matching an allowed restriction on every thirteen indices.
2. A transitive permutation group with a sufficiently large order and this lifting property has a partition into parts with symmetric actions, possibly on pairs. The proof treats diagonal actions on two blocks and orientation changes within pairs separately.
3. In the signed array, every specified lowering requires an opposite-sign swap. Except for at most two smaller letters per occurrence, the swap must cross between parts whose histograms differ by one substitution. Iterating on three large letters forces more distinct histograms than there are parts.
4. The connected-card argument differentiates the signed polynomial on a spanning collection of neighborhoods. This removes the disconnected terms. A centered coefficient bound controls the number of distinct neighborhoods. The positive multiplicities already satisfy all lowering equations among themselves.

The proof uses the [unaffected stabilizer theorem](https://arxiv.org/abs/1512.03547), [small-index and three-cycle results](https://lemmata.iol.berlin/small-index-subgroups/), [subgroup-chain bounds](https://doi.org/10.1016/0021-8693%2889%2990256-1) and [primitive group order bounds](https://doi.org/10.1016/S0021-8693%2802%2900646-4). It builds on [Cogentic](https://github.com/google-research/google-research/blob/4a7bc8ab0bc770e71a259b7966c500496b99010a/cogentic_research_papers/edge_reconstruction/paper.pdf), [Dugongue](https://github.com/Dugongue/MathProofs/blob/192307d9a80fbdb705dfec7c7cfdc3a71d76225b/AtlasExtensions/Decks.md) and the [component reduction](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/deck-components).

On 17 December 2026 searches of the web, arXiv full text, GitHub code and commits covered unbalanced bipartite reconstruction, connected cards, multiset reconstruction, alternating groups and unaffected stabilizers. Related [bipartite work](https://arxiv.org/abs/2605.22763) imposes distinct vertex types. No matching exponent improvement was identified. Search coverage is incomplete. OpenAI Codex developed this preprint and its checks. External expert review and a definitive priority check remain outstanding.

## Reproduction

Use Python 3.10 or later, pdfLaTeX with Latin Modern, Lean 4.33.1 and Mathlib 4.33.1. In an environment with Mathlib on the Lean search path, run

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=deck-pairs main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=deck-pairs main.tex
~~~

Lean verifies the local assignment step from a plateau of extension counts, including its simultaneous validity on each set of the chosen size or smaller. The group arguments producing this plateau, the signed arrays and all graph conclusions are written proofs.

The Python tests cover finite ranges of the numerical bounds and centered estimate, 182,650 ordered-pair cases and 20,904 swaps between parts. They also test the connected deletion filter and histogram recovery on 1,806 orbit representatives of connected incidence multisets with at least three connected deletions. Five repeated restricted decks occur in this small range, below the theorem threshold.

## Formal scope

Local assignments from constant extension counts, including simultaneous consistency on small sets. The group and graph reductions are outside the formalization. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
