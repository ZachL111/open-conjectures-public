# A Lean check of the Catalan triangle parity results

[Guo and Zeng, Section 7](https://arxiv.org/pdf/0909.0307v2#page=12) states Conjectures 7.2, 7.3 and 7.4 about $\sum_{k=1}^nk^mB_{n,k}^p$ modulo $\binom{2n}{n}$, where $B_{n,k}=\frac kn\binom{2n}{n-k}$. **Lean 4.33.1 checked the chain identity, the odd case of 7.2 and 7.4 (given the integrality proved by Guo and Wang), the corrected 7.3 for $s=1$, and the failure of the printed 7.3, on December 16, 2026.** The [transcript](check.txt) lists the exact statements and axioms. Every theorem depends only on `propext`, `Classical.choice` (printed as `choice` because the main file opens `Classical`) and `Quot.sound`.

## The formal statements against the source

| Source / paper | Lean | Status |
|---|---|---|
| $B_{n,k}=\frac kn\binom{2n}{n-k}$ | `catB n k = k * C(2n, n-k) / n` (natural division); `n_mul_catB` proves `n * catB n k = k * C(2n, n-k)`, so the division is exact | definition |
| $\sum_{k=1}^n k^mB_{n,k}^p$ | `catSum m p n`, a sum over `Finset.Icc 1 n` in `ℤ` | definition |
| $\binom{2n}{n}$, $\binom{2n-1}{n}$ | `D n`, `H n` | definition |
| chain identity, paper Theorem 7 | `chain_catalan`: `2 * n^p * catSum m p n = C(2n,n) * Gch ((m+p-1)/2) n (p-2) n` for `p ≥ 2`, `m+p` odd | unconditional |
| parity of the chain sum, paper Proposition 9 | `odd_Gch_odd` (odd `n`, odd `t`: odd iff `n = 2^a - 1`), `odd_Gch_even` (odd `n`, even `t`: odd iff `n = 1`) | unconditional |
| Conjecture 7.2, odd $n$ | `conj_7_2_odd`: for `r ≥ 1`, odd `n`, if `H n ∣ catSum 0 (2r+1) n` then `catSum ≡ H n [ZMOD D n] ↔ ∃ a b, b < a ∧ n = 2^a - 2^b` | hypothesis = Guo and Wang, Theorem 1.3 at q = 1 |
| Conjecture 7.4, odd $n$ | `conj_7_4_odd`: for `r, s ≥ 1`, odd `n`, if `H n ∣ catSum (2r) (2s+1) n` then `catSum ≡ (if ∃ a, n = 2^a - 1 then H n else 0) [ZMOD D n]` | same hypothesis |
| 7.3, parity part, odd $n$ | `conj_7_3_odd_parity`: odd `n ≥ 3`, `s ≥ 1`, if `H n ∣ catSum (2r+1) (2s) n` then `catSum ≡ 0 [ZMOD D n]` | same hypothesis |
| Conjecture 7.3 as printed | `Printed73 r s n`, the literal congruence with `4^(s-1)` | definition |
| corrected 7.3 | `Corrected73 r s n`, with `2^(2s-1)` in residue and modulus | definition |
| paper Theorem 3 ($s=1$) | `corrected73_s1 : ∀ r n, 3 ≤ n → Corrected73 r 1 n` | unconditional |
| failure of 7.3 | `printed73_fails_s1 : ∀ r n, 3 ≤ n → (∃ a, n = 2^a + 1) → ¬ Printed73 r 1 n` and `printed73_false : ¬ ∀ r s n, 1 ≤ s → 4^s - 1 ≤ n → Printed73 r s n` | unconditional |
| smallest case | `value_n3 : catSum 1 2 3 = 60 ∧ D 3 = 20 ∧ H 3 = 10` (by `decide`) | unconditional |

Not formalized: the even case of Conjectures 7.2 and 7.4 (paper Proposition 12, which evaluates the Guo and Wang $q$-analogue at $q=-1$) and the integrality $\binom{2n-1}{n}\mid\sum_kk^mB_{n,k}^p$ for general $n$ (Guo and Wang, Theorem 1.3). The odd-case theorems take that integrality as an explicit hypothesis, so they are exactly the source statements restricted to odd $n$ plus this hypothesis. The source's $r\ge1$ in 7.4 is kept as an unused hypothesis `_hr`.

## How the proof works

1. [Base](CatParity/Base.lean): inner sums `hsum`, the integers `ecoef`, and `hsum_eq`: $v!^2h_R(v+1)=(2v+1)!\,e_R(v+1)$.
2. [Chain](CatParity/Chain.lean): Vandermonde step `vand`, recurrence `Asum_succ`, base `G_base`, and `Tsum_eq`: $2\sum_kk^{2R+1}\binom{2n}{n-k}^{t+2}=\binom{2n}{n}G_t(n)$.
3. [Bits](CatParity/Bits.lean): binary digits as finite sets and Lucas' theorem modulo two (adapted from the Guo and Zeng 6.2 project in this repository).
4. [Count](CatParity/Count.lean): `Gch_mod_two`, the closed form of the chain sums modulo two, and the parity criteria.
5. [Catalan](CatParity/Catalan.lean): `catB`, `catSum`, exactness of the division, and `chain_catalan`.
6. [Square](CatParity/Square.lean): the case $p=2$, the sequence `fco`, the residue modulo $4$, and Kummer's theorem from Mathlib for $v_2\binom{2N}{N}$.
7. [CatParity.lean](CatParity.lean): the named statements, the counterexamples and the axiom printout.

## Reproduction

The [Lake project](lakefile.toml) pins [Mathlib 0df444a](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). With Elan available, a fresh checkout can use

~~~sh
lake update
lake exe cache get
./verify.sh
~~~

For the recorded check a prebuilt Mathlib package directory was reused:

~~~sh
./verify.sh /path/to/project/.lake/packages
~~~

The script checks the Mathlib revision, rejects `sorry`, `admit`, `native_decide` and `axiom` in the sources, builds all modules from source into a fresh temporary directory with warnings treated as errors, and prints the statements and axiom lists.
