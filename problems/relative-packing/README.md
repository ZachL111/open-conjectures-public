# A sharp threshold for graph expansion under relative fractional packing

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Classification for a fixed target · Unrefereed preprint · Version 1**  
Published 2026-12-17T19:07:04Z · Original manuscript completed 2026-12-17T19:06:55Z

[Paper (PDF)](relative-packing.pdf) · [Source](main.tex) · [Proof file](lean/Expansion.lean)

For which fixed graphs H does the universal product inequality force a map of complements for every G? Exactly those with independence number at most two. For larger independence number a the infimum among failures is 2/a, strictly unattained. The paper gives a bound for every edge weighting.

The unrestricted converse was already refuted by [Alipour, Gohari and Taziki, §4.2.2](https://arxiv.org/abs/2307.06155). The new claims concern the fixed-target classification, sharp threshold and quantitative estimate. The concrete pair of graphs illustrates the known failure.

The [finite check](verify.py) enumerates local rounding cases and the two-pentagon obstruction. The formal proof uses equality-or-adjacency relations and describes expansion by homomorphisms of complements.

OpenAI Codex assisted in developing the proof, writing the code and preparing the paper. Independent review and priority checks remain open.

## Formal scope

The universal product comparison and failure of a complement map for the two-pentagon example, and the simultaneous rounding lemma for saturated edges. The threshold argument is on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
