# Lean proof of the Euler–Sombor maximum at fixed diameter

**Kernel-checked on 2026-12-15.** [EulerDiameter.eulerSombor](Euler.lean) proves the maximum part of [Ali et al., Problem 3.1.6(i), p. 109](https://doi.org/10.47443/dml.2026.056), also asked by [Khanra and Das, open problem (1), p. 546](https://match.pmf.kg.ac.rs/electronic_versions/Match94/n2/match94n2_525-548.pdf#page=22). [EulerDiameter.maximum](Euler.lean) covers the whole quadratic family $0\le\lambda<2$ in the [project proof](../README.md). The minimum and the paper's extension to general edge weights are outside this formalization. The status and priority search is in the project proof. Formal verification does not establish priority.

For any finite vertex type $V$ and integer $1\le d<|V|$, the theorem constructs a connected simple graph on $V$ with Mathlib diameter $d$. Its score equals the stated formula. Every connected graph of the same order and diameter satisfies the bound. Equality is equivalent to the stated layer structure, and every equality case is isomorphic to the constructed graph. The separate theorem `diameter_zero` gives order one and zero index for connected graphs of diameter zero.

## Reading the definitions

* [Edges](Euler/Edges.lean) defines `sombor` as a sum over Mathlib's unordered edge finset with actual vertex degrees. [Weight](Euler/Weight.lean) defines $W(x,y)=\sqrt{x^2+\lambda xy+y^2}$. The theorem `index_agrees` counts both orders of each edge, relating this definition to the internal directed sum divided by two.
* [Euler.lean](Euler.lean) defines `sharp` as the complete graph value at diameter one and [value](Euler/Value.lean) with $s=|V|-d$ at larger diameters. [Tails](Euler/Tails.lean) supplies the two tail contributions and `place`, the enlarged layer's position.
* `Maximizer` requires the complete graph when $d=1$. For $d\ge2$ it requires a labeling by $0,\dots,d$, with one vertex per layer except for $s$ vertices at layer 1 if $d\le3$ or 2 otherwise. Distinct vertices are adjacent exactly when their labels differ by at most one. The label order can always be reversed.

## Derivation

The complete-layer reduction, concentration strategy and tail comparison come from the [research team's argument](../README.md). The formalization develops discrete versions of the concentration and comparison steps. All local Lean code was written for this project.

1. [Geometry](Euler/Geometry.lean) takes distances from one diametral endpoint, truncates them at $d-1$ and puts the other endpoint alone at $d$. This gives a complete layer graph containing every original edge. It constructs walks and proves the diameter is exactly $d$. [Graph](Euler/Graph.lean) proves strict increase under proper edge addition and expresses the index as half the sum over ordered layer pairs.
2. [Layers](Euler/Layers.lean) and [Transfer](Euler/Transfer.lean) consider both moves of a single vertex between two interior layers $i<j$ of size at least two. Write $\delta=e_i-e_j$ and $q_k$ for the old degrees. For each ordered layer pair $k,m$ at distance at most one, expand the multiplicities after the two moves. The sum of the two resulting contributions is at least twice the old contribution plus $2\delta_k\delta_m W(q_k,q_m)$. This uses midpoint convexity and monotonicity. The inequality is strict for $(i-1,i)$. The corrections sum to a nonnegative number whenever the two layers are separated or their degrees coincide. A maximizer with two large layers would therefore require them to be adjacent with unequal degrees. Their exterior neighbors must both be singletons by the same separation argument, forcing equal degrees.
3. [Value](Euler/Value.lean) sums the resulting single enlargement. [Tails](Euler/Tails.lean) compares possible positions using triangle inequalities. For example, when $D=s+1>2$, decompose $(D-1)(2,1)$ into $(D-2)(1,1)+(D,1)$ and $(D-1)(D,2)$ into $D(1,1)+(D-2)(D,1)$. The first triangle inequality is strict. Adding the two bounds yields $W(2,1)+W(D,2)<W(2,2)+W(D,1)$.
4. [Profiles](Euler/Profiles.lean) realizes the transfers on actual vertices and constructs a maximizing labeling. [Euler.lean](Euler.lean) reflects labels when necessary, constructs isomorphisms from bijections of equal-size fibers, and joins the arguments with the complete graph case.

## Reproduction

Lean 4.33.1 and [Mathlib at 0df444a](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474) are pinned. From this directory, give the check script an existing prebuilt dependency directory containing Mathlib and its sibling packages.

```sh
./verify.sh /path/to/project/.lake/packages
```

The [recorded check](lean-check.txt) uses that method. The script creates fresh local proof objects, uses a single thread, treats warnings as errors and leaves the dependency tree unchanged. The axiom reports show only `propext`, `Classical.choice` and `Quot.sound`. To obtain dependencies independently, use the included Lake project.

```sh
lake update
lake exe cache get
LEAN_NUM_THREADS=1 lake build
./verify.sh
```
