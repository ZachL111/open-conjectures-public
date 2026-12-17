# Multiple illumination of Schejter’s body

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed solution for a specific body · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:12:16Z · Original manuscript completed 2026-12-17T12:19:08Z

[Paper (PDF)](schejter.pdf) · [LaTeX](main.tex) · [Exact verifier](verify.py) · [Expected output](verify.txt) · [Source and priority record](sources.md)

## What is resolved here

[Schejter’s December preprint](https://arxiv.org/abs/2612.09159v2) gave a complex convex body $K$ whose fractional illumination number exceeds that of the bidisc. The remark after Lemma 2 gives $5\le I(K)\le6$. Its product bound gives $I(K\times D)\ge14$ for $D$ the closed complex unit disc.

The proposed result determines all of the following numbers.

| Problem | Proposed exact count |
|---|---:|
| Ordinary illumination of $K$ | $6$ |
| Cover every boundary point of $K$ at least $m$ times, $m\ge2$ | $\lfloor9m/2\rfloor+1$ |
| Ordinary illumination of $K\times D$ | $14$ |

This is an exact calculation for a particular body in the complex analogue of [Hadwiger’s covering problem](https://en.wikipedia.org/wiki/Hadwiger_conjecture_%28combinatorial_geometry%29). The unrestricted real problem remains open here. The three-dimensional complex product needs fewer directions than the tridisc and gives no counterexample to the conjectured upper bound in that dimension.

## Method

- A single direction can hit at most two of the three generating circles. The enclosing arcs on those circles have opposite centers and a fixed total length. Linking their endpoints gives a permutation whose winding numbers exclude every proposed five-direction cover.
- A support computation on the intersection of two discs gives arcs that are actually illuminated. Upper estimates on the arcs alone would be insufficient for this step.
- Perturbing three pairs of touching arcs creates a covering with one small gap placed where needed. Nine new directions then increase the multiplicity by two. The starting constructions use ten and fourteen directions.
- The fourteen-direction table also covers the product with a disc. Its arc endpoints are rational multiples of a turn, so an exact finite test suffices.

## Reproduction

Run from this directory with Python 3.10 or later and assertions enabled.

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

The test checks all fourteen cyclic permutations in the obstruction, three rigorous trigonometric estimates and 70,560 grid pairs in the continuous product covering. The proof of the finite reduction and the perturbation construction are analytic.

To build the PDF, use TeX Live with Latin Modern and run the following command twice.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=schejter main.tex
~~~

OpenAI Codex generated the argument, search and verification program. The result awaits independent human review and confirmation of priority.

Run [verify.sh](verify.sh) to reproduce and compare the [saved transcript](verify.txt).
