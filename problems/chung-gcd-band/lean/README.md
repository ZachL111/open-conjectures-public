# Lean check of the counterexample 4782975

`ChungGcdBand.lean` refutes Conjecture 5.2 of [arXiv:2612.11603](https://arxiv.org/abs/2612.11603) in the form formalized by formal-conjectures.

## Source of the statement

The definitions `largestPrimePower`, `distinguishedPrime`, `soule` and `gcdCoprimeBand`, with their docstrings, are copied verbatim from `FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean` of google-deepmind/formal-conjectures at commit `c11508210912a7984671a77979dfd16aa72e4648` (main on 17 December 2026; the file was added by pull request 9804 and has not changed since). The formal statement there is

~~~lean
theorem gcdCoprimeBand_odd (n : ℕ) (hn : 2 < n) (hodd : Odd n) (hpp : ¬ IsPrimePow n) :
    gcdCoprimeBand n = n * distinguishedPrime n
~~~

## Comparison with the paper

| Paper (pages 2, 3, 10) | Formal statement |
|---|---|
| p^e, the largest prime power not exceeding n | `largestPrimePower n = sSup {m | m ≤ n ∧ IsPrimePow m}`; the set is bounded by n and contains 2 for n ≥ 2, so this is its maximum |
| p, the prime of p^e | `distinguishedPrime n = (largestPrimePower n).minFac` |
| b(n) = n − p^e | `soule n = n - largestPrimePower n` (no truncation, since p^e ≤ n) |
| B₁(n): C(n, k) with b(n) < k < n − b(n) and gcd(n, k) = 1 | indices `Finset.Ioo (soule n) (n - soule n)` filtered by `Nat.Coprime n` |
| gcd B₁(n), the gcd of a set of values | `Finset.gcd` of the indexed family `n.choose ·` |
| odd n > 2, not a prime power | `2 < n`, `Odd n`, `¬ IsPrimePow n` |

The only formal difference is that the formal gcd runs over the indexed family, in which C(n, k) = C(n, n − k) appears twice, while the paper takes the gcd of a set. The file proves both versions.

## Theorems

| Lean name | Statement |
|---|---|
| `largestPrimePower_eq` | `largestPrimePower 4782975 = 4782971` (`norm_num` proves 4782971 prime; 4782972, ..., 4782975 have two prime divisors each) |
| `soule_eq`, `distinguishedPrime_eq` | b(4782975) = 4 and p = 4782971 |
| `three_dvd_choose` | 3 divides C(4782974, j) for 6 ≤ j < 3^14, by Lucas's theorem modulo 3 (Mathlib) applied twice |
| `nine_dvd_choose` | 9 divides C(4782975, k) for every k in the band coprime to 4782975, via k C(n, k) = n C(n − 1, k − 1) |
| `nine_dvd_gcdCoprimeBand` | 9 divides `gcdCoprimeBand 4782975` |
| `gcdCoprimeBand_4782975_ne` | `gcdCoprimeBand 4782975 ≠ 4782975 * distinguishedPrime 4782975` |
| `not_gcdCoprimeBand_odd` | `¬ ∀ (n : ℕ) (_hn : 2 < n) (_hodd : Odd n) (_hpp : ¬ IsPrimePow n), gcdCoprimeBand n = n * distinguishedPrime n`, the negation of the formal statement |
| `B1`, `gcd_B1_eq`, `not_conjecture_5_2` | the same negation with the gcd of the set of values, as in the paper |

The band is never enumerated, and the file uses no `native_decide` and no `sorry`. The exact value gcd B₁(4782975) = 3 n p, minimality and the infinite families are proved in the paper only.

With Elan installed, run `lake exe cache get` and `lake build` here. To reuse a prebuilt dependency tree run `./verify.sh /path/to/.lake/packages`. The transcript is [check.txt](check.txt). Both main theorems depend on `propext`, `Classical.choice` and `Quot.sound` only.
