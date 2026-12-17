# Primes in the Bernoulli denominator for the Erdős–Moser equation

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Partial result on the Erdős–Moser equation · Unrefereed preprint · Version 1**  
Published 2026-12-17T16:55:56Z · Original manuscript completed 2026-12-17T16:10:59Z

[Paper (PDF)](erdos-moser-denominator.pdf) · [LaTeX](main.tex) · [Lean proof](lean/Denominator.lean) · [Axioms](lean.txt) · [Arithmetic checks](verify.py) · [Expected output](verify.txt) · [Sources and priority](sources.md)

Suppose $1^k+\cdots+(m-1)^k=m^k$ for positive integers $m,k$ with $k\ge2$. Let $\mathcal D$ be the set of odd primes $p$ with $p-1\mid k$. By von Staudt–Clausen these are the odd primes dividing the denominator of the Bernoulli number $B_k$.

- **Every** $p\in\mathcal D$ satisfies $p^2-p+1\le m$. Lean checks a stronger alternative directly from the power-sum equation. Either $m=p^2-p+1$ or $m\ge p^2+p+3$. This excludes the next $2p+1$ integers after the endpoint.
- If $p$ also divides $k$, then $p\ll m^{18/41}$. The paper gives separate estimates for each value of $v_p(k)$.
- Two distinct primes in $\mathcal D$ of order $\sqrt m$ must be separated by $\gg m^{5/36}$. At most $(1+o(1))\log m/\log\log m$ primes in the set can be at least $\sqrt{m/2}$.
- If $p\ge\sqrt m$, then $m=p^2-p+1$. For each odd prime $q\mid p-1$ one then needs $q^3-2q^2-q\le p-1$.

The argument counts units in the sum. This gives $m-2=C_p p^2+(r-2)(p+1)$ for $r=m\bmod p$. Parity forces $C_p$ to be positive and odd. The same identity gives the two integers $(m-2-C_p)/(p+1)$ and $k/(p-1)$. Comparing them at nearby primes produces a rational approximation to $\log 2$. Primes with a common value of $C_p$ give integer points on one hyperbola, leading to the counting bound.

The [earlier paper on pairs of prime factors](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/erdos-moser-shifts) gives a stronger exclusion of two very large primes when both come from the four classical shifts. The present restriction applies even to primes outside those shifts. The results allow many small primes and **leave the Erdős–Moser conjecture open**.

## Checks

Run from this directory using Lean and mathlib 4.33.1, Python 3.10+ and TeX Live with Latin Modern. Use the pinned environment in the [Lean project](lean/).

~~~sh
(cd lean && lake exe cache get >&2 && lake env lean Denominator.lean) | diff -u lean.txt -
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-denominator main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-denominator main.tex
~~~

In Lean, `MoserDenominator.denominator` takes positive $k,m$, the equation, an odd prime $p$, and $p-1\mid k$. It derives the needed evenness of $k$, oddness of $m$, unit condition at $p$ and the bound $p^2+1\le m+p$. The theorem `MoserDenominator.sharp_gap` proves the alternative and includes the direct exclusion of 11. The printed axiom lists contain only `propext`, `Classical.choice` and `Quot.sound`. The link to Bernoulli denominators, extra congruences in the equality case, higher powers, analytic estimates and determinant argument are outside this proof.

The supplemental Python tests compare unit counts with modular sums and check determinant identities by exact elimination. The finite matches concern local congruences only. No computation establishes existence or nonexistence of an integer solution. OpenAI Codex prepared this preprint and its checks. Independent review of the manuscript and priority remains outstanding.

## Formal scope

The denominator bound and the gap up to the first admissible value above equality, directly from the power sum. The growth and spacing estimates remain written arguments. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
