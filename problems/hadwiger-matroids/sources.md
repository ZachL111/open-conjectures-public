# Scope and prior work

**17 December 2026** · [Paper](hadwiger-matroids.pdf) · [Overview](README.md)

## Closest comparison

The starting point was SauersML’s public [matroid body note](https://github.com/SauersML/group-approximation/blob/dc7238667661d3ec738636a346e147265ab33d1c/research/op-hadwiger-matroid-bodies.md) and [proof](https://github.com/SauersML/group-approximation/blob/dc7238667661d3ec738636a346e147265ab33d1c/research/op-hadwiger-matroid-bodies-proof.md), at the December 16 commit dc72386. These give an order construction in several ranges, reduce the remaining question to a finite list of sizes up to 19 elements, and leave equality open. They already use fundamental circuits, random orders shared by opposite signs, and splitting off dense subsets of the dual. The [largest-facet criterion](https://github.com/SauersML/group-approximation/blob/dc7238667661d3ec738636a346e147265ab33d1c/research/op-hadwiger-zero-one-largest-facet.md) includes binary matroids. The [all-dimensions note](https://github.com/SauersML/group-approximation/blob/dc7238667661d3ec738636a346e147265ab33d1c/research/op-hadwiger-zero-one-all-dims.md) discusses more general signed zero-one bodies.

The present paper uses almost equal weights with one parity adjustment on a dense subset. It needs no order there. It then uses a probability recurrence and two counts of exchanges to handle the remaining ranks. This addresses the geometric bound plus the equality case. Whether two disjoint bases suffice for the stronger combinatorial construction in the earlier note remains a separate question.

For example, take the rank-four matroid on nine elements whose independent sets have size at most four and contain at most two of the first three elements. It is a truncation of a partition matroid, with a circuit of size three and a restriction $U_{4,6}$ on the last six elements. It is neither paving nor binary. The latter follows by contracting two elements of that restriction to obtain $U_{2,4}$. For every proper $Y$ its rank is at least $|Y|/2$. By duality every nonempty $X$ has $|X|<2r_{M^*}(X)$. It lies in the rank-four, corank-five range left in the earlier list. This example illustrates the scope of the statement. Individual cases can admit easier arguments.

## Other comparisons

- [Sun and Vritsiou, unconditional bodies](https://arxiv.org/abs/2407.11331) prove the bound and strict improvement for dimensions three and four and particular higher-dimensional families. The nine-element example above has coordinate cubes of dimension at most four, and its signed-basis vertices have five zeros.
- [Sun and Vritsiou, 1-symmetric bodies](https://arxiv.org/abs/2407.10314) cover all uniform matroids via coordinate-permutation symmetry. Remark 25 explains the connection with Lassak’s opposite-pair question and the X-ray conjecture. The example above distinguishes the first three coordinates.
- [Schejter, finite boundary sets and prescribed cube corners](https://arxiv.org/abs/2612.01032) covers sets of up to $2^d+1$ boundary points. The nine-element example has $(\binom94-6)2^4=1920$ vertices. Each signed basis uniquely maximizes its own linear functional. Thus a small-vertex count alone does not suffice.
- [Kohl, Olsen and Sanyal](https://doi.org/10.1007/s00454-020-00199-8) study unconditional reflexive polytopes, in particular those related to perfect graphs. The matroid class here allows minimal nonfaces of size larger than two. The proof uses the rank inequalities directly.

## Extensions

- [Dughmi, Roughgarden and Yan](https://arxiv.org/abs/1103.0040), Section 2 and Appendix D.2, define matroid rank sums and explain their limits as a subclass of monotone submodular functions. The manuscript uses a projection argument for summands on overlapping coordinate subspaces. It also gives an independent criterion using strict elementary submodular inequalities.
- [Livshyts and Tikhomirov](https://arxiv.org/abs/1710.05070) establish a strict saving near a cube. For an actual cube summand, one can shrink the other summand without changing the collection of normal cones. The ordinary strict bound in this case therefore also follows by their theorem. Section 6 gives a short argument in terms of individual normal cones that also handles opposite pairs.
- The laminar argument uses the principle of deep illumination from [Sun and Vritsiou](https://arxiv.org/abs/2407.10314), recursively applied at all nodes of the inclusion tree. With only the full support and singletons, deep illumination already gives the result. No priority is claimed for that special case.

## Search record

Searches of publication indexes and the web combined illumination, X-ray, Hadwiger covering, matroid bodies, signed matroid polytopes, unconditional independence polytopes, anti-blocking bodies and generalized permutohedra. GitHub searches of code, commits, repositories and issues included “symmetrized matroid”, “matroid bodies”, “Hadwiger” with “matroids”, and “illumination conjecture” with “matroid”. Follow-up searches combined illumination with matroid rank sums, Minkowski summands, laminar supports, weighted cross-polytopes and deep illumination. Graph coloring versions of Hadwiger’s conjecture were excluded. The December 16 GitHub notes were the closest match.

No full result for these bodies with the stated equality classification was found in this search. Searches cannot certify novelty or exclude a deduction from other work.
