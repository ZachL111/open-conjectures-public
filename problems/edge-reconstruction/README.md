# Edge reconstruction at average degree fifty-eight

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Partial result · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:56:12Z · Original manuscript completed 2026-12-17T11:53:15Z

[Paper (PDF)](edge-reconstruction.pdf) · [LaTeX](main.tex) · [Verification program](verify.py) · [Transcript](verify.txt)

[Harary’s edge reconstruction conjecture](https://en.wikipedia.org/wiki/Reconstruction_conjecture) asks whether a graph with at least four edges can be recovered from all its single-edge deletions. Each card retains every vertex. The cards have no labels, and repetitions count.

The proposed theorem proves reconstruction for every finite simple graph on $n\ge4$ vertices with at least **$29n$ edges**, equivalently average degree at least 58. Maximum degree, minimum degree, regularity and connectivity are unrestricted. Both Harary’s remaining range and the related vertex reconstruction conjecture stay open here.

## What changes in the proof

1. A degree-ordered spanning tree groups the children of high-degree vertices into components. Each component can pay for part of the count with its highest vertex degree. Combining all thresholds works because two nested components that enter the count have strictly different maxima.
2. A Vandermonde matrix on nested roots of unity gives a coefficient estimate for multiplicities. It works even when each coordinate has a different minimum permitted value. That situation arises when only part of a group of identical vertices is removed.
3. At each threshold, the argument removes half of many repeated neighborhoods at once. The retained vertices preserve the relevant degree cutoff. Counting induced embeddings with their exact binomial weights yields a simultaneous bound across all neighborhood sizes.

The first points to scrutinize are the cancellation of permutations after pruning in Lemma 2, the triangular factors acting on the permitted final segments in Lemma 3, and the rescaling of embedding counts in Lemma 6. In particular, after rescaling, equality of the two total masses follows from summing all color changes. It does not follow directly from equality before rescaling.

## Prior work and scope

- [Cogentic, 25 November 2026](https://github.com/google-research/google-research/blob/4a7bc8ab0bc770e71a259b7966c500496b99010a/cogentic_research_papers/edge_reconstruction/paper.pdf) gives a $1000n$ theorem. This argument uses its degree-ordered tree, contracted components, low-edge deck, bridge stabilizers, open twin observation and induced-embedding polynomial. The paper gives the proofs needed for these nonclassical steps. It does not invoke the density theorem. Classical graph-deck reductions are cited through the same manuscript.
- A GitHub search after the initial calculation identified [Dugongue’s proposed $40n$ bound](https://github.com/Dugongue/MathProofs/blob/6273b5a54f9de518d21485f56debcad3a9251686/AtlasDiscrete/edge/Proof.md), conditional on structural inputs from Cogentic. The same per-child allowance idea appears there. The component estimate and recurrence here differ.
- [Repeated neighborhoods in an edge deck](https://github.com/Dugongue/MathProofs/blob/6273b5a54f9de518d21485f56debcad3a9251686/AtlasExtensions/Decks.md) already uses color changes, commutators and decreasing multiplicity histograms. The triangular estimate with coordinate floors and its application to simultaneous partial removals are the proposed contribution.
- [Minimum degrees and four-vertex paths](https://github.com/1337isnot1337/solved-conjectures/tree/66011b0f6f3f049f730395861fbfef963a824fca/results/edge-reconstruction) and [a vertex-cover condition](https://github.com/graph-theory-AI/Graph-Theory-LLM-Proofs/blob/346c3b2a7166fac13e12bda4bea4f7588f4ec9f7/attacks_landmark/edge_reconstruction_conjecture/output.md) give separate partial approaches.

The 17 December search covered web results, arXiv full text, GitHub code and commit messages. Terms included edge reconstruction, Harary, Cogentic, linear density, Vandermonde, threshold, 40n, 35n, 33n and 29n. Direct inspection of the MathProofs repository turned up results missing from the initial web searches. No equally strong unrestricted density threshold was identified. Differently indexed or unpublished work could have priority.

## Reproduction

Run with Python 3.10 or later and the standard library. Assertions must be enabled.

```sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=edge-reconstruction main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=edge-reconstruction main.tex
```

The program checks rational margins, 128 diagonal norms exactly modulo $x^{64}+1$, all offset averages for $2\le u<16384$, and tree properties of all 771 connected labeled graphs on two to five vertices. It starts the small graph thresholds at one to exercise the tree logic. The 62 cases with $2\le u<64$ are used directly in the proof. The remaining finite checks do not certify the universal argument.

OpenAI Codex developed and checked this preprint with parallel AI review. The manuscript awaits independent expert review and has no formal verification.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
