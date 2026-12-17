# Superpolynomial gaps between solutions in the Erdős–Moser equation

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Partial result · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:12:16Z · Original manuscript completed 2026-12-17T12:19:05Z

[Paper (PDF)](erdos-moser-gaps.pdf) · [LaTeX](main.tex) · [Sources and priority checks](sources.md)

The [Erdős–Moser problem](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Moser_equation) asks whether the only sum of consecutive positive $k$th powers equal to the next $k$th power is $1+2=3$.

The proposed theorem rules out **two sufficiently large solutions whose bases are within any fixed power of one another**. For example, beyond a threshold, if $m$ is a solution base then the next one would have to exceed $m^{100}$. The threshold depends on the power and the paper gives no practical numerical value.

- Theorem 1 would imply $o(\log\log X)$ solution bases up to $X$. It also applies to fixed positive rational multipliers and a fixed positive integer step in the sum.
- Section 7 shows how real quantifier elimination would give a terminating algorithm for a threshold. The same argument handles sufficiently small normalized errors. The algorithm has not been run.
- The result allows finitely many exceptions and an infinite sequence with increasingly large gaps. It supplies no increase in the known lower bound on the first possible further solution.

## How the proof works

After scaling by the final power, the real exponent has an expansion in the reciprocal of the base. Its coefficients are polynomials in the transcendental number $\log 2$ for the original equation. The key is to treat that number as a parameter and compare the expansions at two different solution bases.

1. An integer polynomial in the two pairs of coordinates can be chosen to tend to zero. Its integer values must eventually vanish. A formal factorization then puts the two scales on a common branch.
2. A second count on that branch shows the two coordinates of the second point must be algebraic over the two coordinates of the first point. The count is over the rationals. Adjoining the logarithm as an extra independent element at this stage would not give the conclusion needed later.
3. This algebraicity forces the same expansion to reproduce itself at a smaller argument through an analytic substitution. The coefficient norm in Section 6 shows that its coefficients would then grow at most exponentially in a disk of parameter values. A derivative at zero contradicts this by a geometric moment calculation.

The main places to scrutinize are extraction of a single branch in Section 4, the finite-dimensional coefficient bound in Section 5, and the change of parameter and contraction in Section 6. The effectiveness argument uses only bounded sets of integrality tests at any finite stage.

## Checks

Python 3.10 or later with the standard library suffices for the supplemental calculations.

```sh
python3 -I verify.py | diff -u verify.txt -
```

[verify.py](verify.py) uses exact rational arithmetic to check the implicit coefficient recurrence, degree bounds and derivative identity through order 12 for seven rational multipliers. It also runs 21 high-precision numerical comparisons and counts the linear conditions in the first dimension argument for four input bounds. [verify.txt](verify.txt) records the results.

The proof does not depend on these checks. They verify sample identities and give no certification of the infinite-dimensional deductions or a working threshold for Section 7. Build twice under TeX Live with Latin Modern.

```sh
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-gaps main.tex
```

OpenAI Codex developed the argument and AI agents reviewed the draft internally. Independent human review, complete formal verification and confirmation of priority remain outstanding.

## Lean 4.33.1

Dimension counts and eventual vanishing under the jet and decay hypotheses, the contraction estimate and the zero-radius obstruction. [Theorems, hypotheses and commands](lean/).

Run [verify.sh](verify.sh) to reproduce and compare the [saved transcript](verify.txt).
