# Exact supersaturation for Eventown in Lean

The project formalizes Theorem 1 of the [paper](../eventown.pdf) from the definition of even subsets, including the lower bound and a construction attaining it. The statement of [O'Neill's conjecture](https://arxiv.org/pdf/2109.09925#page=2) is also available separately.

## Statements to inspect

[Sets.lean](Sets.lean) defines `Family n` as a finite set of finite subsets of `Fin n`. This enforces distinctness. `AllEven` asks for even cardinality of every member. The definition `orderedOdd` counts all ordered pairs of members with odd intersection. [Minimum.lean](Minimum.lean) orients unordered pairs by a fixed indexing of the subsets. `ordered_eq_twice` proves that for an even family, each unordered odd pair contributes twice to the ordered count.

* `Eventown.oneill_unordered` in [Minimum.lean](Minimum.lean) gives $2e(S)\ge 2^{\lfloor n/2\rfloor}s$ whenever $S$ is even and $|S|\ge 2^{\lfloor n/2\rfloor}+s$, for every natural $s$. This includes the whole conjectured range.
* `Eventown.minimum_unordered` in the same file gives both attainment and minimality at every $M$ with $n\ge 3$ and $b\le M\le 2^{n-1}$. It uses ordinary natural-number quotient and remainder. The target is multiplied by four to keep the formula integral.
* [Eventown.lean](Eventown.lean) defines `bSize`, `width` and `formula`, respectively $b$, $R-b$ and $\ell(\ell-1)R(R-b)+2\ell R a$. Its `exact_minimum` accepts any decomposition $M=b+\ell(R-b)+a$ with $a<R-b$. Theorems `zero_families` and `small_ground` give the zero minima for the small cases.

## How the proof works

[Walsh](Walsh.lean), [Cut](Cut.lean) and [Lift](Lift.lean) prove the lifting lemma using coordinate cuts. [Spectral](Spectral.lean) and [IntegerBound](IntegerBound.lean) prove the integer correction for every coordinate of the residual. [Weights](Weights.lean) proves the supporting line bounds for the two possible fiber sizes. In the case $b=2$ an entry equal to one is split into the two possibilities zero and two. This suffices for Theorem 1. Proposition 4 with arbitrary real weights is a separate extension in the written proof.

[CubeForm](CubeForm.lean), [Sets](Sets.lean) and [Lower](Lower.lean) realize the symplectic quotient for odd and even $n$ and count the resulting pairs of sets. [Plane](Plane.lean) gives a change of coordinates using a triangular matrix. [FieldLines](FieldLines.lean) uses a basis of a finite field and the values of a nonzero linear functional on products of field elements. [Spread](Spread.lean) and [Construct](Construct.lean) assemble the extremal families.

## Reproduction

This project uses Lean 4.33.1 and [Mathlib at the pinned revision](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). From this directory run

~~~sh
lake exe cache get
lake build
lake env leanchecker --fresh --verbose Minimum
~~~

For an offline check with the compiled packages at the pinned versions, provide absolute paths and an output directory that does not yet exist.

~~~sh
bash check-local.sh /path/to/.lake/packages /path/to/lean/bin /new/output/directory
~~~

The [offline transcript](replay.log) records the warnings-as-errors build and fresh kernel replay. The reported axioms are `propext`, `Classical.choice` and `Quot.sound`. OpenAI Codex produced the mathematical argument, formalization and internal checks. Independent human review is outstanding.
