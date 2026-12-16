# Separated peaks of Garsia–Remmel rook polynomials

[Manuscript (PDF)](rook-peaks.pdf) · [Complete proof](proof.md) · [Problem screen and referee audit](audit.md) · [Recorded checks](verification.txt)

**Verdict — Proved.** Checked internally on 15 December 2026 by adversarial proof review and exact Python calculations. External review is pending.

## Conjecture

Joel Brewster Lewis and Alejandro H. Morales, *Garsia–Remmel q-rook numbers are not always unimodal*, [Remark 6, 25 October 2024](https://arxiv.org/html/2410.19714v1). The same assertion appears as a complete sentence in [Remark 6 of the revised preprint, p. 5](https://arxiv.org/pdf/2410.19714#page=5).

> It seems reasonable to conjecture that for each integer $k>1$, there is some partition $\lambda$ for which $R_{k}(\lambda;q)$ is not unimodal.

**Open-status check, 15 December 2026.** The [February 2026 revision](https://arxiv.org/html/2410.19714v3) retains the conjecture after giving examples through rank 10. Searches of the literature, arXiv, MathOverflow, public repositories and solution catalogues found no prior proof for every rank. The [audit](audit.md) records the search limits and the distinction from the near-full-rank question in the same remark.

## Construction

Take any integer $K\ge2$. Form a square of side $m=16K^2$ and add two rows of length $2K(m+2)+K$ above it. This **one partition** works for every $2\le k\le K$.

Read the coefficients in order of increasing numbers of deleted cells. The square contributes many placements early and disappears before a chosen index $D$. Around $D$, placements with exactly one rook in the long rows give a constant contribution. Using both long rows gives a strict rise. Counting the size of each contribution shows that this rise comes after a fall.

In fact, for each fixed rank $k\ge2$ and factor $A>1$, the largest number of peaks separated by drops of a factor greater than $A$ on boards of area at most $n$ grows as $\Theta_{k,A}(\log n)$. The proof defines separation precisely and gives explicit bounds.

## Relation to prior work

Lewis and Morales already refuted universal unimodality at rank two. Their examples also include repeated row lengths. The known row expansion counts placements for a chosen board. It gives no comparison between the three classes of placements at the transition above. The proof supplies that comparison uniformly in the rank. The growth result also needs a construction at several scales and a weighted count between consecutive coefficients on arbitrary boards.

## Reproduction

With Python 3.10 or later, run the following in this directory.

~~~sh
python3 -I verify.py > actual.txt
diff -u verification.txt actual.txt
~~~

The scripts need only the standard library. [verify.py](verify.py) calls [small.py](small.py), [flow.py](flow.py) and [corners.py](corners.py). The [verification scope](proof.md#verification-scope) distinguishes the exhaustive checks, selected coefficient calculations and the general mathematical proof.

Run the following twice to build the PDF from [main.tex](main.tex), [proof.tex](proof.tex) and the checked plot data in [profile.dat](profile.dat). The plot uses PGFPlots.

~~~sh
pdflatex -jobname=rook-peaks main.tex
~~~

OpenAI Codex and parallel AI agents produced and checked this work. There has been no formal proof-assistant verification or independent human peer review. Historical priority remains subject to further checking.
