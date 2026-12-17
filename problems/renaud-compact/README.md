# Extremal union-closed families need not be compact

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Counterexamples to Renaud 2B and Bruhn–Schaudt Question 39 · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:17:15Z · Original manuscript completed 2026-12-17T17:07:02Z

[Paper (PDF)](renaud-compact.pdf) · [LaTeX](main.tex) · [Lean proof](lean/Compact.lean) · [Axiom report](lean.txt) · [Finite classification](verify.py) · [Transcript](verify.txt)

## Statements and scope

Among union-closed families of a given size, minimize the largest number of sets containing one point. Two universal assertions about the minimizers have negative answers.

- [Renaud, Conjecture 2B (1991)](https://doi.org/10.1017/S1446788700034236), with only nonempty sets. Take $1,2,12,123,1234$, writing $12$ for $\{1,2\}$. The maximum frequency is four, the known optimum for five sets. The four-term chain starts at a member incomparable with another member, so even the inclusion order cannot embed in the three-cube.
- [Bruhn and Schaudt, Question 39](https://arxiv.org/pdf/1309.3297#page=30), in the version allowing the empty set. Adjoin the empty set. The resulting family has the same maximum frequency, now optimal for six sets. Its four points have distinct membership columns. A compact family would have only three points.

These are the smallest examples after identifying duplicate membership columns. A proof in the manuscript also gives simultaneous failures for sizes of lower density at least one half, with the one-row shift between conventions. A product argument shows that the minimum maximum frequency divided by family size tends to its infimum. In particular, if Frankl's conjecture fails at one size, counterexamples exist at every sufficiently large size.

The two negative answers concern every minimizer. Renaud's Conjecture 2A and the related [Pulaj–Raymond–Theis optimization conjectures](https://arxiv.org/abs/1512.00083) ask about the existence of a minimizer on the smallest universe. They and Frankl's conjecture remain open in this work.

## Verification

With Lean and Mathlib v4.33.1, Python 3.10 or later and pdfLaTeX run in this folder

```sh
(cd lean && lake exe cache get >&2 && lake env lean Compact.lean) | diff -u lean.txt -
python3 -I verify.py | diff -u verify.txt -
pdflatex -halt-on-error -jobname=renaud-compact main.tex
pdflatex -halt-on-error -jobname=renaud-compact main.tex
```

The Lean file proves a frequency lower bound on arbitrary finite sets without bounding the universe. It separately checks the two witness tables, separation for the six-set table, the noncompact inequality and the failure of an inclusion-order embedding of the five sets in the three-cube. The five named declarations use only the standard axioms reported in the transcript. The formalization covers the mathematical ingredients of the two finite counterexamples. The interpretation of the original sources, minimality, the counting theorem and the limit are outside Lean.

The Python script finds ten orbits in each convention on four points. Six of the ten five-set representatives fail to embed in the three-cube even if the target need not be union-closed. The script also checks the numerical prefix count for every string of fourteen binary increments. The proof of the asymptotic counting theorem is independent of these tests.

## Prior work and search limits

Renaud's [1991 paper, pp. 278 and 282](https://doi.org/10.1017/S1446788700034236) already gives both the one-set extension used here and the boundary value four. [Renaud and Fitina (1993), Section 6](https://doi.org/10.1017/S0004972700012557) distinguish the order of a particular extremal family from their designated ordered construction. Their eleven-set example is itself on four points, so it has a realization in the predicted dimension. We located the [1995 follow-up](https://combinatorialpress.com/ars-articles/volume-041-ars-articles/a-second-approximation-to-the-boundary-function-on-union-closed-collections/) but could read only the abstract. [Hu](https://arxiv.org/abs/1706.06167) concerns the gap from a different frequency benchmark.

Searches of the web, the arXiv full-text index and GitHub code and commits on 17 December 2026 included the two sources and their numbered questions, reduced power sets, boundary collections, order isomorphism, extremal compactness and noncompactness, and the limiting frequency. No earlier resolution was located. Both finite examples are elementary and may well be known. The searches cannot establish priority. The question number refers to the survey's arXiv version. OpenAI Codex prepared the manuscript and checks. Independent expert review remains outstanding.

## Formal scope

Universal lower bounds on maximum frequency at sizes five and six in the respective conventions, both witnesses and the order-embedding obstruction. The asymptotic results are written proofs. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
