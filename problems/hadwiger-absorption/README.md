# Absorption and spanning in signed polymatroids

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Reduction for nonuniform signed polymatroids · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:47:59Z · Original manuscript completed 2026-12-17T17:46:16Z

[Paper (PDF)](hadwiger-absorption.pdf) · [LaTeX](main.tex) · [Rational verifier](verify.py) · [Output](verify.txt) · [Lean](lean/Absorption.lean) · [Transcript](lean.txt)

This companion to [preprint 121](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/hadwiger-signed/) considers all positive singleton values. It gives a necessary configuration for failure of the bound, leaving one regime unresolved. It also proves the bound on a class described by a cardinality test with no numerical spread hypothesis.

Let $f$ be a normalized monotone submodular function with positive singleton values on $V$. The body is given by $\sum_{i\in A}|x_i|\le f(A)$ for every subset $A$. The target is at most $2^{d-1}$ pairs of opposite illuminating directions in dimension $d$, saving one pair for nonparallelotopes in dimensions at least three.

## What a counterexample would require

In some restriction to $U$ with $n=|U|\ge5$ all three conditions must hold.

1. No coordinate absorbs another. Every pair has value strictly larger than either singleton value.
2. For every nonempty $T\subseteq U$, after removing $T$ one can restore the full value $f(U)$ by reinstating strictly fewer than half the removed coordinates.
3. There is a set $H\subseteq U$ with $f(H)=\sum_{i\in H}f(\{i\})$ such that $2|H|\ge n$, or such that $2|H|+2\ge n$ and $f(H)<f(U)$.

For example, the target follows if in every restriction of size at least five satisfying condition 1, all additive sets have size at most the minimum size of a spanning set, with strict inequality for additive sets that do not span. A spanning set has value $f(U)$.

## What changes in the argument

- When $i$ absorbs $j$, points with zero $j$ coordinate use the directions of the restriction deleting $j$. At points with nonzero $j$ coordinate, every tight set involving $i$ must also contain $j$. Use the smaller restriction deleting both, and append both choices of a large $j$ component. If deleting $j$ gives a parallelotope, a blockwise linear change of coordinates gives the cubical projection case of [Sun and Vritsiou, Theorem 2](https://arxiv.org/abs/2407.11331).
- The minimum number of reinstatements replaces the rank loss in the deletion test. Its behavior at tight sets gives the majority lemma even with arbitrary positive singleton values.
- The remaining probabilistic proof uses the companion manuscript. A full coordinate with a partial successor now has at least three successors. The previous test required four. The exact calculation therefore checks 428 partial orders instead of 336.
- The last example in the paper satisfies all three necessary conditions. The independent random-order proof fails there. The example itself is covered by the earlier [laminar result](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/hadwiger-matroids). A proof for arbitrary signed polymatroids, much less the general Hadwiger illumination problem, still needs a different argument.

## Checks and sources

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

The script adapts the companion verifier by changing the minimum required parent degree. Its correctness argument is in Sections 4 through 6 of the companion paper. With Lean and Mathlib 4.33.1 on the search path, run

~~~sh
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
~~~

The Lean file checks four integer implications, including the deletion thresholds and direction count. It does not check the probability calculation or the geometric reasoning.

Compile twice with TeX Live and Latin Modern.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=hadwiger-absorption main.tex
~~~

The paper relies on the earlier project manuscript and the two low-dimensional and projection theorems of Sun and Vritsiou. Searches of web indexes, arXiv and GitHub for unconditional illumination, signed polymatroid bodies, submodular functions, absorption and unequal singleton values are incomplete. OpenAI Codex generated the manuscript and supporting checks. Independent review and assessment of priority remain outstanding.

## Formal scope

Lean checks four finite implications of the spanning and counting hypotheses. It does not verify illumination of the geometric bodies. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
