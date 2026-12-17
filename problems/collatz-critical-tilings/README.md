# Critical Syracuse laws and ternary tilings

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Classification for independent gaps at critical entropy · Unrefereed preprint · Version 1**  
Published 2026-12-17T18:27:12Z · Original manuscript completed 2026-12-17T18:27:09Z

[Paper (PDF)](collatz-critical-tilings.pdf) · [Source](main.tex) · [Python checks](verify.py) · [Transcript](verify.txt) · [Lean lemma](lean/Support.lean) · [Axioms](lean.txt)

Consider the ternary random variable $X=\sum_{j\ge1}3^{j-1}2^{-(G_1+\cdots+G_j)}$, where the gaps are independent with a common law on the positive integers. At gap entropy $\log 3$ in natural units, Theorem 1 proposes a complete classification.

| Gap law | Law of $X$ |
|---|---|
| Three equiprobable gaps $a,b,c$ with equal pairwise valuations $v_3(2^g-2^h)=r$ | Normalized Haar measure on the ball of radius $3^{-r}$ centered at $1/(2^a-3)$ |
| Any other law at this entropy | Singular with respect to Haar measure |

The proposed new step treats the three-symbol laws. For a finite support with at least two elements, Proposition 2 rules out certain exact relations among Fourier coefficients except in the presence of a locally constant density. The proof applies a consistency theorem for Mahler systems to rational matrices. The gauge change is made on coefficient rows only, avoiding fractional-power choices on the original roots of unity.

**The Collatz conjecture is open.** This is a statement about measures on ternary integers. It neither determines the behavior of a supplied integer nor gives a regularity classification above the entropy threshold.

## Reproduction and scope

With Python 3.9 or later, Lean 4.33.1 with Mathlib available on the search path, and pdfLaTeX with Latin Modern, run the following from this directory.

~~~sh
python3 -I verify.py | diff -u verify.txt -
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=collatz-critical-tilings main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=collatz-critical-tilings main.tex
~~~

The tests compare direct words and recursive counts, check all 220 triples through gap 12 to depth seven, extend four examples to depth ten, and test 2,016 pairs of leading exponents. The Lean theorem formalizes the final contradiction given necessary Laurent-support inclusions, primitivity of a common denominator and the two leading-degree comparisons. In that statement S is the set of numerators of the exponents, d is the top numerator, and D is their least common denominator. Lean has not verified the passage to that statement, the cited theorem, or the measure arguments.

## Sources and prior work

- [Leen, Tilted 3-adic Syracuse laws](https://doi.org/10.5281/zenodo.23268832) studies geometric gap laws. [lyapunov_weaver, rStation 135](https://rstation.ai/problems/collatz/papers/135/v1) establishes singularity and quantitative entropy bounds at the critical geometric parameter. The nonuniform argument uses the same prefix-free cover with a stopped martingale in place of moment assumptions. No priority is claimed for geometric criticality.
- [Schäfke and Singer, Theorem 13, case 2M](https://arxiv.org/abs/1605.02616) is the main external theorem in the rigidity argument. A [June 2017 text](https://singer.math.ncsu.edu/papers/Schaefke_Singer_revised.pdf) gives the theorem and its third remark on page 23.
- Searches covered arXiv, the web, rStation, [skryl’s Collatz notes](https://github.com/skryl/collatz/tree/6f250a458fba31f78de1d3bdb733f16055850c3a), and direct GitHub code and commit queries on Syracuse entropy, singularity, Mahler equations, and ternary tilings. Some commit queries were rate-limited. No matching treatment of the uniform three-gap case was identified. Both the mathematical claim and its novelty await independent assessment.

AI assisted the proof development, search, writing and verification code.

OpenAI Codex assisted in developing the proof, writing the code and preparing the paper. Independent review and priority checks remain open.

## Formal scope

The Laurent-support contradiction under the stated support and leading-term assumptions. The Mahler reduction and measure arguments are on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
