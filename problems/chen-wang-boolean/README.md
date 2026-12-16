# Factorial ratios on the Boolean lattice and regular set families

**[Paper](chen-wang-boolean.pdf)** · [LaTeX](main.tex) · [Checks](check.py) · [Output](check.txt) · [Lean proof](lean/) · [Kernel transcript](lean/lean-check.txt)

**Machine-verified Boolean solution, December 15, 2026.** [Xin Chen and Jane Wang, University of Minnesota REU report (2012), Section 6.1, pp. 11–12](https://www-users.cse.umn.edu/~reiner/REU/ChenWang2012.pdf#page=11) ask whether

$$
\frac{\prod_{i=1}^n (2^{n-1}a_i)!}{\prod_{\varnothing\ne S\subseteq\{1,\dots,n\}}(\sum_{i\in S} a_i)!}
$$

is an integer for all nonnegative integer inputs. They report computer confirmation through dimension six. They also ask for sufficient conditions in the more general matrix problem (9). The [companion paper](../chen-wang/) treats their separate positivity conjectures.

## Proposed results

- Theorem 1 proves polynomiality of the Boolean $q$-factorial ratio in every dimension. It allows any family closed under taking subsets that contains all nonempty sets of size at most three and has the same number of occurrences for every element. Multiplicities may increase on passing to smaller sets.
- Proposition 3 gives infinitely many nonintegral examples for a simple set family with a unique largest degree of at least two. On five vertices take all singletons, pairs, triples and the four-element sets containing vertex one. The vector $(27,2,2,2,2)$ gives exponent $-1$ at the prime 29.
- Proposition 4 gives a sufficient condition for arbitrary nonnegative integer matrices using one inequality per column. It covers the vertex and edge ratio of every regular loopless multigraph. Equation (7) is an exact finite criterion for any fixed matrix. Each failed test yields infinitely many nonintegral inputs.

The exact Boolean divisibility and its polynomial extension passed a clean Lean build. The statements for weighted families, the negative examples and the matrix tests are candidate results. The coefficient signs for general set families remain open here. Independent mathematical review and historical priority remain outstanding.

## Derivation log on 2026-12-15

1. The report supplies the question, floor criterion, experiments and an earlier criterion using the total row excess. The project audit agent rewrote a hypothetical failure using fractional parts of subset sums. Pairing subsets differing in coordinate $i$ forces every coordinate within $(n-1)/2^{n-1}$ of an integer for the Boolean problem.
2. That first argument handled possible large positive subset sums in dimensions three through five separately. It counted all subsets of the negative coordinates and then sets obtained by adjoining a single nonnegative coordinate.
3. I found that singletons and pairs on the positive coordinates already give a lower bound equal to their number if the positive sum reaches one. Pairing sets of sizes at most three through each outside index then contradicts a failure. Truncating the count of negative subsets at triples proves the weighted regular theorem. I also derived the maximum-degree obstruction and the two matrix criteria by examining the upper corners of the boxes for the vertex floors.
4. Searches before and after the derivation covered Chen and Wang, Boolean and generalized factorial ratios, regular simplicial complexes, hypergraphs, subset sums of fractional parts, Landau's condition, unequal column sums and equivalent product divisibilities. I found no earlier general proof of the Boolean question. The finite test is a specialization of the floor method and no claim of historical priority for that method is intended.
5. I formalized the Boolean case with integer remainders. Mathlib supplies Legendre's formula and the product of cyclotomic factors for a geometric sum. [The formalization](lean/) gives exact references and a reproduction procedure. Both theorems passed from clean source with warnings treated as errors.

## Reproduction

Run `python3 -B check.py | diff -u check.txt -` with Python 3.9 or later and assertions enabled. The script tests every Boolean fractional box through dimension five up to permutation, checks (5) through dimension 150, and computes the obstruction at 29.

As diagnostics of (6) and (7), it enumerates matrices up to row permutation with no zero row or column in the following ranges.

| Columns | Entries | Rows | Matrices | Sufficient condition | Exact criterion |
|---|---|---|---:|---:|---:|
| 2 | 0, 1, 2 | 1–5 | 1,246 | 105 | 379 |
| 3 | 0, 1 | 1–7 | 3,095 | 106 | 230 |

All 211 matrices certified by the simpler test also passed the exact one. The examples in the last paragraph of Section 5 and complete graphs with doubled edges are checked separately.
