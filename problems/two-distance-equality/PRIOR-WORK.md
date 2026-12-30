# Prior work and scope

The questions of maximum size in all dimensions are [Erdős 502](https://www.erdosproblems.com/502) and [503](https://www.erdosproblems.com/503). This paper classifies the equality cases for two distances in dimensions 22 and 24, and for isosceles sets in dimension 24. Both two-distance maxima were already known.

## Dimension 22

[Bu, Lee, Sheng, Tsai, Yi and Yu, Corollary 1.2 and the discussion alongside it](https://arxiv.org/pdf/2610.40367v1#page=2) give the value 275 and distinguish the spherical classification from the remaining Euclidean one. [Yi, Theorem 3.3](https://arxiv.org/pdf/2611.05421v2#page=10) records spherical uniqueness. Our contribution is to force sphericity at this size by a congruence and a sparsity argument.

The arithmetic method builds on [Lee and Yu](https://arxiv.org/abs/2612.35306v1), [Lopez](https://github.com/Javilop/erdos-503-isosceles/blob/main/paper.tex) and [Davis](https://github.com/1337isnot1337/solved-conjectures/blob/main/results/erdos-503-isosceles/PROOF.md). See Section 2 for the quadratic refinement and the argument modulo sixteen.

## Dimension 24

[Musin, Remark 4](https://arxiv.org/pdf/0801.3706v3#page=8) predicted uniqueness in the spherical problem in a range including 24. [Bu et al., Theorem 1.1](https://arxiv.org/pdf/2610.40367v1#page=2) already characterize equality for distance ratio 1 to the square root of 2. [Our earlier paper](https://github.com/ZachL111/open-conjectures-public/tree/a9db7fccc5f02be1d477ccdd477004f6c048e4a4/problems/two-distance-24) proves the cardinality bounds and excludes 301 points at squared distances 4 and 6. The present paper excludes 300. It uses a new equality argument over odd fields, signed moment identities for orthogonal roots, a shifted inequality on root planes, a two-mark bound on the sign shell and new four-point certificates. Some notation, explanations of shared arguments and code are reused from that paper.

[Yi, Corollary 10.2](https://arxiv.org/pdf/2611.05421v2#page=29) supplies the reduction of the isosceles classification to the spherical two-distance problem. The isosceles statement here is a consequence of that work and our two-distance classification.

## Search limitations

Searches on 30 December 2026 covered the cited literature, arXiv, recent preprint listings, GitHub and the web. We used combinations of the dimensions, extremal sizes, Johnson and McLaughlin configurations, Euclidean and spherical uniqueness and the distance ratios. We found no earlier unrestricted classification in either dimension. This search cannot exclude an unindexed, differently phrased or simultaneous proof.
