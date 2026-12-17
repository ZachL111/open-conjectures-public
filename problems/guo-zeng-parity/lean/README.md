# A Lean proof of the parity of the Guo and Zeng sums

[Guo and Zeng, Conjecture 6.2](https://arxiv.org/pdf/1008.3316#page=10) predicts the parity of two normalized sums. **Lean 4.33.1 checked the first assertion, the corrected second assertion, and the failure of the printed second assertion on December 16, 2026.** The [transcript](check.txt) lists the exact types and axioms. Every theorem depends only on `propext`, `Classical.choice` and `Quot.sound`.

For $a\ge1$, $r\ge0$, $n\ge0$ and $\varepsilon=\pm1$ let

$$N_\varepsilon=\sum_{k=0}^{n}\varepsilon^k(2k+1)^{2r+1}\binom{2n+1}{n-k}^{2a+1}.$$

The main theorem `GZParity.guo_zeng_6_2` states, for all such $a,n,r$,

1. $(2n+1)\binom{2n}{n}$ divides $N_1$ and $N_{-1}$;
2. $N_1/\binom{2n}{n}$ is odd if and only if $n=2^b-1$ for some $b$;
3. $N_{-1}/\binom{2n}{n}$ is odd if and only if $n$ is even and no two adjacent binary digits of $n$ are both $1$.

## The formal statement against the source

| Source (p. 10) | Lean |
|---|---|
| $a,n\in\mathbb Z^+$, $r\in\mathbb N$ | `a n r : ℕ` with `1 ≤ a`; `n = 0` is allowed, which only adds a case |
| $\sum_{k=0}^n\varepsilon^k(2k+1)^{2r+1}\binom{2n+1}{n-k}^{2a+1}$ | `gzSum ε a n r`, a sum over `Finset.range (n + 1)` in `ℤ`, printed in the transcript |
| $\binom{2n}{n}^{-1}\sum\cdots$ is an integer (their Corollary 6.1) | proved: parts 1 and 2 of the conjunction give divisibility by `(2n+1) * C(2n,n)`, so the integer division `gzSum ε a n r / C(2n,n)` is exact |
| odd iff $n=2^b-1$ | `Odd (gzSum 1 a n r / C(2n,n)) ↔ ∃ b, n = 2 ^ b - 1` |
| odd iff $n=2^b+2^c$ (false) | `printed_second_half_false` (with $b,c\ge0$) and `printed_second_half_false_pos` (with $b,c\ge1$): the universal statement fails, witnessed by $n=6$, $a=1$, $r=0$ |
| corrected condition | `Odd (gzSum (-1) a n r / C(2n,n)) ↔ Even n ∧ ∀ i, ¬ (n.testBit i = true ∧ n.testBit (i + 1) = true)` |

`printed_second_half_false_converse` shows that $n=42$, which is not a sum of two powers of two, has an odd quotient. `value_six` evaluates $N_{-1}=924\cdot352716$ at $n=6$, $a=1$, $r=0$ by kernel computation (`decide`). `Nsum_eq` is the chain identity $N_\varepsilon=(2n+1)\binom{2n}{n}G_{2a-1}(n)$ with the explicit integer cofactor `Gch`.

Nothing is assumed. The divisibility that Guo and Zeng prove in their Corollary 6.1 is reproved here for odd exponents. The statement is not weaker than the paper's Theorem 1, and it covers every $a\ge1$, $r\ge0$ and $n\ge0$ with no bound.

## How the proof works

The modules follow Section 3 of the [paper](../main.tex).

1. [Base](GZParity/Base.lean) defines the inner sums `hsum` and the integers `ecoef`, proves the recurrence in $r$ and the two values at $r=0$, and concludes `hsum_eq`: $u!^2h_r(u)=(2u+1)!\,e_r(u)$.
2. [Chain](GZParity/Chain.lean) proves the Vandermonde step `vand`, the recurrence `Asum_succ`, the base `G_base`, and `Nsum_eq`.
3. [Bits](GZParity/Bits.lean) identifies binary digits with finite sets through Mathlib's `Nat.bitIndices`, derives Lucas' theorem modulo two from Mathlib's `Choose.choose_modEq_choose_mod_mul_choose_div_nat`, and converts sums against $\binom zu$ modulo two into sums over subsets.
4. [Count](GZParity/Count.lean) proves the subset identity `core_sum` by induction, the closed forms `Gch_mod_two`, and the two parity criteria `odd_Gch_pos`, `odd_Gch_alt`.
5. [GZParity.lean](GZParity.lean) translates the set conditions into binary digits and states the main theorem and the counterexamples.

## Reproduction

The [Lake project](lakefile.toml) pins [Mathlib 0df444a](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). With Elan available, a fresh checkout can use

~~~sh
lake update
lake exe cache get
./verify.sh
~~~

For the recorded check a prebuilt Mathlib package directory was reused. Supply the directory containing Mathlib and its sibling dependencies as follows.

~~~sh
./verify.sh /path/to/project/.lake/packages
~~~

The script checks the Mathlib revision, rejects `sorry`, `admit`, `native_decide` and `axiom` in the sources, builds all modules from source into a fresh temporary directory with warnings treated as errors, and prints the statements and axiom lists. The first line of the transcript depends on the host platform.
