# The paired bound for signed polymatroids

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed proof of the paired illumination bound for a class of bodies · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:17:15Z · Original manuscript completed 2026-12-17T17:14:30Z

[Paper (PDF)](hadwiger-signed.pdf) · [LaTeX](main.tex) · [Exact verifier](verify.py) · [Output](verify.txt) · [Lean](lean/Deletion.lean) · [Transcript](lean.txt)

For a nondecreasing submodular function $f$ on $d$ coordinates with $f(\varnothing)=0$ and common positive singleton value, set

$$
K_f=\{x\in\mathbb R^d:\ \sum_{i\in A}|x_i|\le f(A)\ \text{for all nonempty }A\}.
$$

The preprint proposes that $2^{d-1}$ opposite pairs of illuminating directions suffice in every dimension. For $d\ge3$ one pair can be saved unless the body is a parallelotope. The ordinary illumination number equals $2^d$ precisely for parallelotopes. After normalizing the common singleton value to one, these are exactly the cases where $f$ counts how many blocks of a fixed partition into singletons and pairs meet the given set.

This answers the finite question in the earlier *Illumination of signed polymatroids*. The full Hadwiger conjecture for arbitrary convex bodies is still open here. The proof also leaves arbitrary unequal singleton values outside the class studied.

## Proof outline

1. A greedy vector defines a partial order. Its tight sets are exactly the order ideals. The fraction $L_x$ of permutations generating the unsigned vector $x$ equals its linear-extension probability. The $L_x$ sum to one.
2. A block $T$ can be split off if the loss $f(V)-f(V\setminus T)$ exceeds $\lfloor(|T|-1)/2\rfloor$. For a minimal such block a majority count and one parity adjustment suffice. Further sign choices save a pair when the complementary restriction would give no saving.
3. If the deletion test never applies, every positive element in the partial order has at least two strict successors. Every full coordinate preceding a partial one has at least four. The proof uses one random order for each opposite pair of signs except the constant pair.
4. The comparison is local to each unsigned greedy vector. The expected number of missed signings up to reversal is strictly less than $L_x$. Two inequalities for orders give a first test in terms of principal ideal sizes. The remaining tests use recurrences on two levels or direct enumeration of predecessor sets.
5. Summation gives an expected number of misses strictly below one. Since the number is an integer, some family misses none.

## Finite calculation

The program checks the range through dimension 31 using exact rational arithmetic. An exponential estimate first discards entire ranges. The remaining calculation uses 226 tests of products. Of these, 43 profiles require a two-level recursion and 15 profiles with partial coordinates require a more detailed check. The latter yield 336 partial orders after the necessary degree restrictions. The largest upper bound among the refinements is below 0.989. The script need not decide which partial orders come from submodular functions. Every realizable one must pass the stated necessary conditions. An analytic estimate covers all dimensions from 32.

## Prior work

- [Sun and Vritsiou, Theorem 1](https://arxiv.org/abs/2407.11331) gives the strict paired bound for unconditional bodies in dimensions three and four except parallelotopes. The proof uses this theorem.
- [SauersML’s matroid note](https://github.com/SauersML/group-approximation/blob/dc7238667661d3ec738636a346e147265ab33d1c/research/op-hadwiger-matroid-bodies-proof.md) uses signed orders and probabilities of illuminating a basis. [Illumination of symmetrized matroid bodies](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/hadwiger-matroids) supplies the parity idea and treats matroid rank sums. The earlier paper [Illumination of signed polymatroids](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/hadwiger-polymatroids) allows sign errors at partial coordinates and reduces the equal-singleton target to dimensions 3 through 17.
- [Björner and Wachs](https://doi.org/10.1016/0097-3165(89)90028-9) give the linear-extension inequality. The preprint proves the dual form and a related bound for avoiding first positions by expanding over chains.
- The comparison included arXiv, web indexes, GitHub files and commits under Hadwiger, illumination, unconditional convex bodies, signed polymatroids, submodular functions, matroid bodies and generalized permutohedra. A further search concerned order ideals and hook inequalities. No earlier full proof for this class was identified. The search cannot establish priority.

## Reproduction

Use Python 3.10 or later, with assertions enabled.

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

The geometric reductions and the proof that the finite tests suffice are in the paper. To replay the scalar Lean checks use Lean and Mathlib 4.33.1 with Mathlib on the search path.

~~~sh
(cd lean && lake exe cache get >&2 && lake env lean -DwarningAsError=true Deletion.lean) | diff -u lean.txt -
~~~

The Lean file verifies the integer threshold implications for proper intersections and the whole deletion block, and the minimum size of an upper set with positive mass beyond its full coordinates. It assumes the inequalities supplied by the geometry. The probability estimates, finite enumeration and overall illumination theorem have no Lean formalization in this preprint.

Compile twice with TeX Live and Latin Modern.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=hadwiger-signed main.tex
~~~

OpenAI Codex generated the paper, verifier and Lean file. Independent mathematical review, assessment of priority and full formal verification remain outstanding.

## Formal scope

Three counting implications for the deletion and upper-set tests. The geometric induction, order estimates and rational certificate are outside Lean. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
