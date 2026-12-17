# Counterexamples to Kellner’s gcd conjecture for consecutive power sums

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Disproof of Kellner’s Conjecture 3 · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:49:16Z · Original manuscript completed 2026-12-17T15:37:14Z

[Paper (PDF)](kellner-gcd.pdf) · [LaTeX](main.tex) · [Witness](m284.txt) · [Verifier](verify.py) · [Expected output](verify.txt) · [Lean lemmas](lean/Kellner.lean) · [Formal witness](lean/KellnerWitness.lean) · [Prior work](sources.md)

Let $S_k(m)=1^k+\cdots+(m-1)^k$ and write $B_k=N_k/D_k$ in lowest terms. [Kellner’s Conjecture 3, revised version, pp. 3–4](https://arxiv.org/pdf/1003.1646) asks for a fixed power of $\log |N_k|$ bounding

$$\frac{1}{|N_k|}\max_{m\ge1}\frac{\gcd(S_k(m),S_k(m+1))}{m}.$$

At $k=284$ the supplied 791-digit integer $m$ gives **exactly** $37^{281}$ for the normalized value before maximizing. The paper extends the lower bound $37^{k-3}$ to all $k\equiv284\pmod{49284}$ and to a larger set of natural density $1/2736$. A second construction gives normalized values of at least $\exp((1/2-o(1))k\log k)$ along a sequence of exponents divisible by $2\operatorname{lcm}(1,\ldots,100042)$.

The obstruction comes from cancellation between the constant and quadratic terms of the power-sum polynomial divided by its argument. The construction also permits any prescribed finite modulus in the Erdős–Moser equation, with the witness depending on the modulus. It leaves the exact equation and Kellner’s integer-ratio conjecture open.

## Formal disproof

[Family.lean](lean/Family.lean) proves `KellnerFamily.no_eventual_bound` without hypotheses. For every natural $r,C$ there are an even $k\ge10$ with $k>C$ and a positive integer $m$ violating the bound. Even a multiplier $A b^k$ with fixed $A>0$ and $0<b<37$ is insufficient. The proof uses the progression $284+36\cdot37^3n$, a subset of the progression in the first theorem. [Build instructions and theorem map](lean/README.md) · [Compiler output](lean/checked.txt)

This disproves the proposed sufficient condition in §4 of arXiv:1003.1646v2. It leaves the Erdős–Moser equation open. In particular a large gcd does not imply $S_k(m)=m^k$.

## Checking the preprint

Run from this directory with Python 3.10 or later, Lean 4.33.1 and TeX Live with Latin Modern. The Python verifier uses only the standard library. It recomputes the modular sums at both primes, reconstructs the supplied integer by lifting and the Chinese remainder theorem, evaluates its power sum via the exact Bernoulli recurrence, and computes the gcd directly.

```sh
python3 -I verify.py | diff -u verify.txt -
lean lean/Kellner.lean | diff -u lean.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=kellner-gcd main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=kellner-gcd main.tex
```

The Lean file [Kellner.lean](lean/Kellner.lean) imports only `Std`. It checks the three short modular power sums by kernel reduction and proves the following algebraic steps.

- `lift` and `lift_polynomial_37` lift the simple root of a quadratic perturbed by a multiple of the prime. Local rational coefficients may be cleared by a common multiple of denominators congruent to one modulo the prime.
- `hit_digits` constructs preimages of residues under an explicit finite-difference hypothesis for integer-valued functions. In the paper one can use integer representatives of $T$ at the desired precision and restrict the argument to its first $h$ steps. The separate Bernoulli proof supplies the finite-difference congruences.
- `gcd_bound` assembles the local divisibility hypotheses into the claimed lower bound for the gcd.

The separate Mathlib formalization [KellnerWitness.lean](lean/KellnerWitness.lean) proves the actual gcd identity at the supplied $m$ from the power sums in the natural numbers and Mathlib’s numerator of $B_{284}$. It also checks that the normalized value exceeds $(\log |N_{284}|)^r$ exactly for natural $r\le151$. The infinite family is essential because the proposed bound allows a starting threshold.

The [axiom report](lean.txt) covers the standalone Lean lemmas. The density calculation, sharper progression, limsup and simultaneous finite congruences remain written arguments. Independent review is pending.

## Formal scope

The complete disproof of the eventual upper bound in Kellner’s Conjecture 3 and the exact finite witness. The density and limsup refinements remain written arguments. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
