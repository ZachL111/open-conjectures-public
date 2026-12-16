# A Lean proof of the Boolean factorial ratio

[Chen and Wang, §6.1, equation (8)](https://www-users.cse.umn.edu/~reiner/REU/ChenWang2012.pdf#page=11) ask if the factorial ratio is integral. **Lean 4.33.1 checked the ordinary and polynomial divisibilities on December 15, 2026.** The [transcript](lean-check.txt) includes the exact types and axioms of both theorems. Each depends only on `propext`, `Classical.choice` and `Quot.sound`.

For a positive integer $n$, put $M=2^{n-1}$. For any $n$ nonnegative integers $a_i$ write $a(S)=\sum_{i\in S}a_i$. Then

$$\prod_{\emptyset\ne S\subseteq I} a(S)! \ \Big| \ \prod_{i\in I}(Ma_i)! \quad\text{in }\mathbb N,$$

$$\prod_{\emptyset\ne S\subseteq I} [a(S)]! \ \Big| \ \prod_{i\in I}[Ma_i]! \quad\text{in }\mathbb Z[X].$$

- [CWBoolean.chen_wang](Boolean.lean) uses Mathlib's natural factorial and divisibility. The indices are `Fin n`, and the empty subset is removed explicitly.
- [CWBoolean.chen_wang_q](Boolean/QFactorial.lean) uses the same indexing. The definition `qFac n` is the product over $0\le j<n$ of the geometric sums $\sum_{i=0}^j X^i$.

These theorems impose no upper bound on the dimension or the inputs. They say nothing about coefficient signs, priority or the broader families in the [paper](../chen-wang-boolean.pdf).

## How the proof works

The project audit agent found the subset pairing and negative-set count. The project lead developed the positive-subset lemma and wrote the formalization. Details of the derivation and literature search are in the [research note](../README.md).

1. [Basic](Boolean/Basic.lean) splits a power set at a coordinate, lower-bounds sums by contributions from two layers, and proves the exact multiplicity of a coordinate.
2. [Residue](Boolean/Residue.lean) centers each input modulo $d>0$ so that $-d\le 2x_i<d$. The sum of the two remainders on each pair is at least $|x_i|$. The difference of the two remainder totals equals $d$ times the opposite difference of quotient sums.
3. [Positive](Boolean/Positive.lean) keeps singletons and pairs of nonnegative coordinates. Every outside index gives a separate contribution by pairing through a largest nonnegative coordinate. This shows that a hypothetical failure forces every subset sum below $d$.
4. [Count](Boolean/Count.lean) and [Negative](Boolean/Negative.lean) count all $2^m-1$ nonempty subsets of the $m$ negative indices. For each outside index, pairing through a most costly negative index supplies at least $2^{m-1}\ge m$ negative sums whenever the outside quotient is too small. The handwritten extension uses only sets of size at most three at this step.
5. [Division](Boolean/Division.lean) concludes the floor inequality, including for signed inputs. [Boolean.lean](Boolean.lean) uses Legendre's formula from Mathlib at each prime and sums these inequalities over powers. [QFactorial](Boolean/QFactorial.lean) proves the cyclotomic factorization directly by induction using the Mathlib identity for a geometric sum. Comparing exponents gives polynomial divisibility.

## Reproduction

The [Lake project](lakefile.toml) pins [Mathlib 0df444a](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). In particular, see [Legendre's formula](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/Data/Nat/Choose/Factorization.lean#L42) and [the cyclotomic product](https://github.com/leanprover-community/mathlib4/blob/0df444a360eaa60ab8c11dca51a86af692955474/Mathlib/RingTheory/Polynomial/Cyclotomic/Basic.lean#L358). These are library results. The subset argument is new code written here. The build configuration and shell runner adapt the [earlier proof project](../../graph-search/lean/).

With Elan available, a fresh checkout can use

~~~sh
lake update
lake exe cache get
./verify.sh
~~~

For the recorded check I reused a prebuilt Mathlib package directory. Supply the directory containing Mathlib and its sibling dependencies as follows.

~~~sh
./verify.sh /path/to/project/.lake/packages
~~~

The script checks the Mathlib revision, builds all project modules from source into a fresh temporary directory, treats warnings as errors and prints the axiom lists. The first line of the transcript depends on the host platform.
