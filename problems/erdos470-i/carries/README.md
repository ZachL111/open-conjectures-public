# Stabilization of weirdness along prime powers

[Preprint](carries.pdf) · [LaTeX source](main.tex) · [Lean proofs](lean/) · [Axiom audit](lean/axioms.txt)

**17 December 2026 · [Erdős 470(i)](https://www.erdosproblems.com/470).** Fix a positive integer $c$ and a prime $q$ with $q\nmid c$. Put

$$B=\left\lfloor\frac{\sigma(c)-1}{q-1}\right\rfloor.$$

For every $a\ge B$, the number $cq^a$ is weird if and only if $cq^B$ is weird. The result covers even and odd bases, including deficient bases. For $c=10$ and $q=7$ the switch occurs at the cutoff. The number 70 is weird and 490 is representable by a subset of its proper divisors.

## A finite test

Let $A$ be all subset sums of the positive divisors of $c$, allowing $c$ itself. Carry $j$ can move to carry $k$ exactly when $qk-j\in A$. A carry is accepting if $c-j$ is a subset sum of the proper divisors of $c$. Starting at zero, a shortest successful walk uses at most $B$ steps. A separate argument controls abundance by the same bound.

For $c$ odd and weird, $3q>\sigma(c)$ and $E=\sigma(c)-2c$, the following tests use at most three targets.

| Conditions on $c$ | When $cq^a$ is weird |
|---|---|
| $15\mid c$ with $E=7,11$, or $21\mid c$ with $E=15$ | For every $a\ge1$ exactly when $q,2q\notin A$ |
| $7\mid c$ and $E=5$ | At $a=1$ exactly when $2q\notin A$. At $a\ge2$ also require $q\notin A$ or $2q-1\notin A$ |

No odd weird number is exhibited. The tests do not assume the candidate reduction of [the eight-prime square paper](../squares/).

## Verification

The stabilization theorem, the small-excess tests and the numerical example were checked with Lean 4.33.1 and pinned Mathlib. [Reproduction instructions](lean/README.md) cover all source dependencies, including two shared modules in [the squares project](../squares/lean/). The favorable axiom report concerns the formal statements. The AI-assisted manuscript is unrefereed and priority remains uncertain.
