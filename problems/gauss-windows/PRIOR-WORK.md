# Prior work and scope

Screened 31 December 2026, Pacific time. The references below use the versions examined.

## Closest results

- [Marcin Bartosiak, Predicting the Gauss circle error at prime-scaled radii](https://hexagonmath.org/pdf/2612.01994v1), Theorem 3 and Appendices A.3–A.4. The common-prime law supplies the relevant single-radius model. Appendix A.4 bounds integer blocks before passing to primes. See also the [companion formalization](https://github.com/mrbartosiak/common-prime-lean).
- [Y. T. Miah, The average positive error for integer dilates of the disk](https://hexagonmath.org/pdf/2612.08070v1), Theorem 1.1, equation (1.6), Proposition 4.2 and Corollary 4.3. This gives the integer-radius mean and variance used here and convergence on intervals with $H/(\sqrt T(\log T)^\nu)\to\infty$ for fixed $\nu>7/2$. The power savings on longer intervals in that paper remain useful. Its first-moment conclusions have different hypotheses from its second-moment conclusions.

The contribution here is the uniform estimate at and below the square-root length. The distribution model, the constant and the separation of square frequencies belong to the earlier work.

## Methods

[Ben Green, A note on multiplicative functions on progressions to large moduli](https://arxiv.org/pdf/1604.04481), Section 2, equation (2.1) and Proposition 2.2, gives the Ramaré weight and a bilinear reduction for bounded multiplicative functions. Section 3 of this manuscript supplies the estimates needed for the unbounded two-squares coefficients and a dual test of controlled mean square. The estimate in Section 2 uses two families of translations to remove the tests before applying the first derivative bound on intervals of fixed offsets. The fixed-order Bessel expansions in Sections 4 and 5 use [DLMF 10.17.3 and the real-argument error estimates](https://dlmf.nist.gov/10.17).

## Priority check

Searches covered the terms “integer radii”, “integer dilates”, “disk discrepancy”, “Gauss circle”, “moving intervals” and “second moment”, names and titles of the two recent preprints, and combinations of Kátai, Ramaré, square-root phases and translated correlations. We checked the public and private Open Conjectures indexes and paths, account-wide GitHub code search, and results from general web, arXiv, Hexagon, aiXiv, GitHub and indexed Zenodo searches. The latest papers are only days old. No journal versions or complete forward-citation lists for these preprints were available in the search results. Indexing and access may be incomplete.

We found no earlier proof of the same uniform endpoint. This search does not establish priority.
