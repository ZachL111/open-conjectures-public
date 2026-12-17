# Minimum degrees and the edge deck

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Partial result · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:12:16Z · Original manuscript completed 2026-12-17T12:20:33Z

[Paper (PDF)](edge-core.pdf) · [LaTeX source](main.tex) · [Python checks](verify.py) · [Expected output](verify.txt)

[Harary’s edge reconstruction conjecture](https://en.wikipedia.org/wiki/Reconstruction_conjecture) asks if every finite simple graph with at least four edges is determined by the multiset of its single-edge deletions. The cards keep all vertices.

## Reconstruction criteria

Strip the original isolated vertices. Let $d$ be the new minimum degree and $L$ the vertices of degree $d$. Delete all of $L$ simultaneously to obtain $K$. The paper proposes reconstruction if **any** of the following conditions holds.

- Every neighbor of a low vertex that remains in $K$ has at most $d$ neighbors in $K$.
- Every connected component of $K$ is regular. Different components may have different degrees.
- $d\ge2$, all degrees in $K$ belong to $\{d+1,r\}$ for some $r\ge d+2$, and every vertex of $K$ adjacent in the original graph to a low vertex has degree $r$ in $K$.

These tests have no lower bound on average degree. For example, replacing every edge of a connected graph of minimum degree at least three by a two-edge path leaves an edgeless $K$ on the original vertices. The criteria are sufficient only. The unrestricted conjecture remains open here.

## Why the first test matters

The [minimum-degree notes](https://github.com/1337isnot1337/solved-conjectures/tree/66011b0f6f3f049f730395861fbfef963a824fca/results/edge-reconstruction) introduced a marked graph and proved symmetry constraints whenever at least one edge joins $L$ to a vertex with more than $d$ remaining neighbors. Their [scope correction](https://github.com/1337isnot1337/solved-conjectures/blob/66011b0f6f3f049f730395861fbfef963a824fca/results/edge-reconstruction/AUDIT.md) explains why this condition was needed. Our first proposed criterion excludes the entire case in which that number of edges is zero. Thus those symmetry constraints would apply to every counterexample.

The proof moves the lowest degree class along paths using a sequence of card completions. The main point to check is Lemma 5, which separates a vertex with several low neighbors from other boundary vertices through the high-degree region. The second criterion then uses a different argument with changes in the set of low vertices. An additional restriction concerns possible degrees on the boundary of that set.

## Prior work and status

The reduction to connected graphs without isolates, degree sequence reconstruction, and the passage from edge decks to vertex decks are classical. [Cogentic’s manuscript](https://github.com/google-research/google-research/blob/4a7bc8ab0bc770e71a259b7966c500496b99010a/cogentic_research_papers/edge_reconstruction/paper.pdf) collects those proofs. The GitHub notes above supply the first-layer constraints, movement of low attachments, the four-position signed identity and five-position cancellation. Section 2 reproduces the arguments needed here with attribution. The concluding steps invoke [Bondy on separable graphs](https://msp.org/pjm/1969/31-2/pjm-v31-n2-p02-s.pdf), [Myrvold, Ellingham and Hoffman on bidegreed graphs](https://doi.org/10.1002/jgt.3190110304), and [Arjomandi and Corneil on unicyclic graphs](https://doi.org/10.4153/CMB-1974-106-9).

Searches on 17 December 2026 covered the web, academic publications and GitHub files. Queries combined edge reconstruction with minimum degree, low neighbors, second layer, regular core, regular components, vertex deletion, separation and Harary. No matching unrestricted statement of the criteria was identified. The criteria overlap with previously settled families. No claim of priority for any example is intended.

## Verification

Run using Python 3.10 or newer and TeX Live with Latin Modern.

```sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=edge-core main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=edge-core main.tex
```

The verifier independently checks the two finite systems of equations modulo 101, then tests the exterior degree possibilities in a finite range and the core-neighborhood replacement patterns through $d=5$. The bounds on ranks are exact over the rationals by the nonzero minors and, for the four-path case, the explicit null vector. The rest of the proof does not rely on computation.

OpenAI Codex developed the arguments and prepared the checks, with a second AI review of the mathematical deductions. Human peer review, complete formal verification and definitive priority checks remain open.

## Lean 4.33.1

Alternation and vanishing of signed path weights from the four- and five-label card equations. [Theorems, hypotheses and commands](lean/).

Run [verify.sh](verify.sh) to reproduce and compare the [saved transcript](verify.txt).
