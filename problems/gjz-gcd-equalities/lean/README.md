# A Lean disproof of the second equality in Guo, Jouhet and Zeng's Conjecture 5.4

[Guo, Jouhet and Zeng, Conjecture 5.4](https://arxiv.org/pdf/math/0511635#page=13) (Acta Arith. 127 (2007), 17 to 31; page 13 of the arXiv version) predicts, for every positive integer $n$,

$$\gcd\Bigl(\sum_{k=-n}^{n}(-1)^k\binom{2n}{n+k}^{3r+1},\ r=1,2,\dots\Bigr)=\binom{2n}{n}\,7^{\beta(n)}\,13^{\gamma(n)} .$$

**Lean 4.33.1 with Mathlib 0df444a checks that this statement is false.** The [transcript](check.txt) prints the axioms of the main theorem: `propext`, `Classical.choice` and `Quot.sound`. No `sorry`, `native_decide` or new axiom is used.

## The formal statement

All definitions are in [GJZ/Second.lean](GJZ/Second.lean).

```lean
def S (s n : ℕ) : ℤ :=
  ∑ k ∈ Icc (-(n : ℤ)) n, (-1 : ℤ) ^ k.natAbs * ((Nat.choose (2 * n) ((n : ℤ) + k).toNat : ℕ) : ℤ) ^ s

def IsGcdOfFamily (g : ℤ) (f : ℕ → ℤ) : Prop :=
  (∀ r, 1 ≤ r → g ∣ f r) ∧ ∀ d : ℤ, (∀ r, 1 ≤ r → d ∣ f r) → d ∣ g

def SecondEquality : Prop :=
  ∀ n : ℕ, 1 ≤ n →
    IsGcdOfFamily (((Nat.choose (2 * n) n : ℕ) : ℤ) * 7 ^ beta n * 13 ^ gamma n)
      (fun r => S (3 * r + 1) n)

theorem second_equality_false : ¬ SecondEquality
```

`beta` and `gamma` are computed from `Nat.digits 7 n` and `Nat.digits 13 n`, reversed so that the most significant digit comes first, as the paper writes them.

- `beta n` counts the digits 1 that are not immediately followed by 4, 5 or 6. A final digit 1 is counted.
- `gamma n` counts the digits 1 immediately followed by one of 7, ..., 12, or by a run of 6s and then one of 7, ..., 12.

The file also checks the four worked examples printed on page 12 of the paper: $\beta(2480)=1$, $\beta(400)=4$, $\gamma(3296)=1$, $\gamma(97110800)=4$.

## Comparison with the paper

- The sum runs over the integers $k$ with $-n\le k\le n$, as in the paper. Since $k$ is an integer, $(-1)^k$ is written `(-1) ^ k.natAbs`, which has the same value. The lower index $n+k$ lies in $[0,2n]$, so `toNat` does not truncate.
- The paper's equality "gcd(family) = N" is stated as `IsGcdOfFamily N family`: $N$ divides every member and every common divisor of the family divides $N$. The predicted number $N$ is positive, so this is equivalent to $N$ being the nonnegative greatest common divisor of the family.
- The conjecture is stated for every positive integer $n$ and the exponents $3r+1$ with $r=1,2,\dots$, as in the source.

## How the proof works

At $n=74$ the base 7 digits are 134 and the base 13 digits are 5, 9, so $\beta(74)=1$ and $\gamma(74)=0$. The conjecture would give $7\binom{148}{74}\mid S_4(74)$, the member with $r=1$. The theorem `Sf_4_74` evaluates

$$S_4(74)\bmod 7\binom{148}{74}=5\binom{148}{74}$$

in the kernel with `decide +kernel`. To make the kernel computation fast, `S_eq_Sf` first rewrites every binomial coefficient as a quotient of factorials (Mathlib's `Nat.choose_eq_factorial_div_factorial`). As a control, the same file with remainder `4 * ...` in place of `5 * ...` is rejected by the kernel.

The third equality of Conjecture 5.4 and the other results of the manuscript are not formalized.

## Reproduction

The [Lake project](lakefile.toml) pins [Mathlib 0df444a](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). With Elan available, a fresh checkout can use

~~~sh
lake update
lake exe cache get
./verify.sh
~~~

To reuse a prebuilt Mathlib package directory, pass it as the argument:

~~~sh
./verify.sh /path/to/project/.lake/packages
~~~

The script checks the Mathlib revision, compiles both modules from source into a temporary directory with warnings treated as errors, and prints the axiom lists. The whole check takes a few seconds. The first line of the transcript depends on the host platform. The runner adapts the one in [chen-wang-boolean](../../chen-wang-boolean/lean/verify.sh).
