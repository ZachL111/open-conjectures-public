# A Lean disproof of Kellner’s Conjecture 3

The target is the upper bound in §4 of [Kellner, arXiv:1003.1646v2](https://arxiv.org/pdf/1003.1646v2), pages 3–4. Write $S_k(m)=\sum_{1\le j<m} j^k$, $N_k=\operatorname{num}(B_k)$ and $g_k(m)=\gcd(S_k(m),S_k(m+1))/m$. The denominator of the gcd ratio is cast to the reals before division.

[Family.lean](Family.lean) proves four results.

| Declaration in KellnerFamily | Content |
|---|---|
| `divisible` | For every $k=284+36\cdot37^3 n$, some positive $m$ gives gcd divisible by $m\lvert N_k\rvert 37^{k-3}$. |
| `counterexamples` | For every natural $r,C$ there are even $k\ge10$, $k>C$, and $m>0$ with $g_k(m)>\lvert N_k\rvert (\log \lvert N_k\rvert)^r$. |
| `no_eventual_bound` | No fixed positive integer logarithmic exponent and eventual threshold suffice, even for a weak upper bound. |
| `exponential_failure` | For every fixed $A>0$, $0<b<37$ and natural $r$, the same strict violation with the extra factor $A b^k$ occurs for every sufficiently large $k$ on this progression. |

Taking a particular $m$ that exceeds the proposed bound suffices to refute the assertion about the maximum. No assumption about how the threshold is computed is needed. The statement leaves the original Erdős–Moser equation and the separate integer-ratio conjecture open.

## How to verify

Use Lean 4.33.1. The project pins Mathlib commit `0df444a360eaa60ab8c11dca51a86af692955474`. From this directory, with the Lean toolchain installed, run

~~~sh
lake exe cache get
lake env sh verify.sh
~~~

The script compiles all local proof modules from source into a temporary directory, treats warnings as errors, prints the definitions and statements and shows the axiom dependencies. To replay each module with Lean's kernel after compilation, use `REPLAY=1 lake env sh verify.sh`. The replay uses Lean's own checker. The [captured compiler output](checked.txt) reports only `propext`, `Classical.choice` and `Quot.sound` for the main theorems. The original build used a prebuilt Mathlib tree on `LEAN_PATH`. All fourteen proof modules were also replayed with `leanchecker`. OpenAI Codex developed this formalization.

## Guide to the proof

1. [Periodic](Periodic.lean) proves the two small power-sum congruences along the entire progression using Euler's theorem and kernel computation at exponent 284.
2. [Scale](Scale.lean) applies Mathlib's Faulhaber and von Staudt–Clausen theorems. At multiples of 37 a common denominator coprime to 37 gives an integral polynomial with a constant and quadratic part modulo $37^3$.
3. [ScaleSeed](ScaleSeed.lean) and [Seed](Seed.lean) recover those two coefficients from the residues. [Num](Num.lean) gives the exact power of 37 dividing the Bernoulli numerator.
4. [Kellner](Kellner.lean), [Lift](Lift.lean), [Split](Split.lean), [CRT](CRT.lean) and [Transport](Transport.lean) lift the root and arrange the remaining prime factors while controlling the common denominator. [Assemble](Assemble.lean) gives the gcd divisibility.
5. [Growth](Growth.lean) bounds the Bernoulli numerator from the recurrence. [Family](Family.lean) combines the results and converts the intermediate sums beginning at zero to the positive-index sums in the source. [Statements](Statements.lean) prints the final checks.

The formal progression is sparser than the one in Theorem 1 of the [paper](../kellner-gcd.pdf). The density, sharper subsequence estimates and simultaneous finite-modulus refinement are separate written proofs.

## Exact finite example

[KellnerWitness](KellnerWitness.lean) contains a second proof, independent of the infinite-family argument. Its 791-digit input is recorded in [m284.txt](../m284.txt). Interpolation at the 286 integers from 0 through 285 identifies the supplied coefficient lists with a scaled polynomial for the sum of 284th powers. Its linear coefficient gives Mathlib's Bernoulli numerator. The gcd and real logarithmic comparison then give an exact ratio of $37^{281}$ after division by $\lvert N_{284}\rvert$ and a cutoff of $r=151$. No external certificate is assumed in the proof.

Neither the finite example nor the family requires trusting the accompanying Python script.
