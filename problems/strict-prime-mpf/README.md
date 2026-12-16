# Strict primeness under matrix product factorization

[Manuscript (PDF)](strict-prime-mpf.pdf) · [Proof](proof.md) · [LaTeX](main.tex) · [Proof source](proof.tex) · [Audit](audit.md) · [Python checks](verify.py) · [Output](verification.txt)

**Verdict — Proved in the accompanying argument.** Strict-Prime-MPF is $\mathsf{DP}$-complete under polynomial-time many-one reductions, even on connected bipartite graphs. This is a complete candidate proof under review. Independent expert review, formal verification and confirmation of priority remain outstanding.

## Problem and source

Prosenjit Bose, Anil Maheshwari, Bobby Miraftab and Fatemeh Mohammadi Mohammadi, [*Matrix Product Factorizations: Complexity and Randomness*](https://arxiv.org/abs/2612.22408v1), [§6, Open Problem 1](https://arxiv.org/html/2612.22408v1#S6) ([PDF, p. 24](https://arxiv.org/pdf/2612.22408#page=24)).

> Is Strict-Prime-MPF $\mathsf{DP}$-complete? The $\mathsf{NP}$-hardness and $\mathsf{coNP}$-hardness established in Corollary 4.6 do not imply $\mathsf{DP}$-hardness.

**Open status checked 2026-12-15.** Version 1 was submitted on December 14. The authors list the question as open. Searches of arXiv, MathOverflow, GitHub and the wider literature on December 15 located no earlier solution or equivalent classification. See the [search and referee record](audit.md) for coverage and limits.

A factorization is an ordinary matrix product $A_G=HK$ of adjacency matrices of finite simple graphs on the same labelled vertices. Strict primeness requires at least one factorization and a perfect-matching factor in every factorization. Here $\mathsf{DP}$ denotes the class of differences of two $\mathsf{NP}$ languages.

## Main idea

After attaching one leaf per vertex of a connected bipartite graph, duplicate just one side. The private leaves give an invertible adjacency block, which forces every factorization to compress to the graph before duplication. A four-cycle argument then forces a permutation in the compressed product. Which factor is the permutation determines which type of witness existed before compression.

The table gives the result for the graph constructed from two nonempty input graphs $X,Y$. A free involution is an automorphism of order two fixing no vertex.

| Free involution on $X$ | Free involution on $Y$ | Factorization with a matching | Factorization without a matching | Strictly prime |
|---|---|---|---|---|
| No | No | No | No | No |
| No | Yes | No | Yes | No |
| Yes | No | Yes | No | Yes |
| Yes | Yes | Yes | Yes | No |

Paths of lengths three, four and five enforce these two tests independently. A unique odd path forces a fixed middle edge if its endpoints are exchanged. Two parallel paths can instead be exchanged, avoiding fixed internal vertices or edges.

## Why the result does not follow directly from the cited work

The two reductions in Corollary 4.6 of the source paper apply to different graph families. The construction in its Lemma 4.4 doubles every vertex, so swapping each pair always provides a matching factor. It cannot realize the first two rows of this table. The proof here classifies the one-sided duplication, including potential diagonal entries after compression, and controls the two kinds of involution simultaneously in a single connected graph. The matching criterion alone does not exclude a competing factorization without a matching.

## Reproduction

From this directory run the following commands with Python 3.10 or newer and pdfLaTeX. The Python checks use only the standard library. The TeX document uses the layout of the [Euler–Sombor leaves manuscript](../graph-hunt-2/euler-leaves/main.tex).

```sh
python3 -I verify.py | diff -u verification.txt -
pdflatex -halt-on-error -jobname=strict-prime-mpf main.tex
pdflatex -halt-on-error -jobname=strict-prime-mpf main.tex
```

The finite tests are supplementary. The universal proof, including the reduction from a polynomial-time verifier, is in [proof.md](proof.md). OpenAI Codex and parallel AI agents developed and checked the argument. No human peer review or proof assistant is claimed.
