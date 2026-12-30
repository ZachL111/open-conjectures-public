# Prior results and verification scope

Review date 29 December 2026. [Local laws](README.md) · [Short intervals](../short-vertical/README.md)

### Which conjecture is addressed?

[Ma, Refinements on vertical Sato–Tate](https://arxiv.org/pdf/2310.08791v2) is the source of the local laws, the product model and the question of identifiability. See [the journal entry](https://doi.org/10.4064/aa240121-29-5). The numbering below refers to the second arXiv version.

- Theorem 1.3 compares the prime-dependent two-dimensional laws with the model. Corollary 1.4 supplies a sufficient condition for a subsequential limit. Proposition 5.8 already distinguishes some choices at 2. Proposition 5.10 explains what would follow from Conjecture 5.9.
- The first preprint addresses the remaining implication, including the possibility of infinitely many differing primes. At an odd prime the first Mellin zero of the minus law lies on the boundary of the elementary region without zeros. Larger primes have a strictly wider region. At 2 the certificate distinguishes the three limiting types inside the common region of the odd factors. The extra type at 2 is tested on the boundary. Theorem 6 controls possible losses from factors shared by both products.
- The proof treats all sequences for which the product is finite almost surely. If infinite values are allowed, two divergent products can give the same point mass at infinity. That qualification has no effect on the converse to Corollary 1.4.
- [Gao, version 1, §4](https://hexagonmath.org/pdf/2611.00852v1) studies a related sampling problem, including how residue data can affect limiting losses. Distinguishing a particular change of local data in such a statistic does not give injectivity for all independent product laws. [Ma and Yap, with an appendix by Achter and Gordon](https://arxiv.org/pdf/2601.20824) study counts of abelian varieties with fixed trace.

### How short are the intervals?

The second preprint asks for a relative error uniform over the location of the trace interval. The maximum may be taken separately for each prime. The following comparison uses lengths in integer trace units.

| Source | Result compared |
| --- | --- |
| [David, Koukoulopoulos and Smith, Theorem 1.3](https://arxiv.org/pdf/1510.05935) | A relative estimate for every prime with a power-length threshold and arbitrary logarithmic savings. Their formulation scales the trace by twice the square root of the prime. |
| [Ma, Theorem 1.5](https://arxiv.org/pdf/2310.08791v2) | Uniform histogram convergence at power length and, under GRH, when the logarithm of the length grows faster than the square of the iterated logarithm of the prime. |
| [Shparlinski and Zhao, Theorem 1.1](https://arxiv.org/pdf/1611.05258) | An upper estimate for the average size of an isogeny class on a dyadic trace interval. |
| [Granville and Soundararajan, §2](https://arxiv.org/pdf/math/0206031) and [Montgomery’s density bound as given by Thorner and Zaman, (1.5)](https://arxiv.org/pdf/1906.07717) | Analytic ingredients for the two ranges of exceptional discriminants. The proof specifies the height and conductor separately. |
| [Earlier family preprint](https://github.com/ZachL111/open-conjectures-public/tree/bcfbfbcb074b96fcf7299d10fdbf994e244eb282/problems/lang-trotter-average) | Both curves varied independently. Keeping one curve fixed removes that averaging variable. |
| [Akbary and Parks](https://arxiv.org/abs/1711.00176) and [Chen, Jones and Serban](https://doi.org/10.1007/s11139-021-00543-3) | The first treats separately prescribed traces. The second formulates a fixed-product problem for a nonzero sum. A growing interval with one fixed curve does not give the fixed-pair asymptotic. |

The main proposed advances are the maximum inside the prime mean at lengths below every fixed power of log X, the uniform translated correlations and the results for one fixed curve. The bounds for every prime are closer to standard applications of zero density and completion. The split and nonsplit identity uses the elementary parametrization of monic quadratics, and the proof uses the classical Weil bounds. No separate priority claim is made for those tools, the scaling of Weierstrass equations, Gekeler’s formula or the general Mellin method.

### Analytic assumptions

The fixed-level condition (C) and division-field hypothesis (D) in the second preprint are separate. See [Amri](https://arxiv.org/abs/2610.36464) for related effective estimates with explicit assumptions. Relevant proposed declarations in [constantterm/gln](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474) include [the pair statement](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L132-L138) and [the Artin correspondence](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L208-L209). The [verification report](https://math.mit.edu/~drew/gln/) is relevant to their status. Neither manuscript depends on accepting the specifications or proofs in that repository. The first paper and Theorem 2 of the second paper are unconditional in their stated domains.

### Search and review

Searches covered journal records, arXiv metadata and full text, author pages, Hexagon, public GitHub repositories and indexed code, and web searches for other public preprints. Terms included Ma’s title and arXiv number, Conjecture 5.9, the converse, independent products, Mellin transforms, vertical Sato–Tate, short trace intervals, isogeny class sizes, Gekeler, shifted class numbers, one fixed elliptic curve and Lang–Trotter trace sums. GitHub comparisons also included [uniform family statistics](https://github.com/ZachL111/open-conjectures-public/tree/5ecd80c6c849eb2dc0c4608eecedb52b0ded5a9a/problems/weyl-schanuel) and [joint half-space discrepancies](https://github.com/ZachL111/open-conjectures-public/tree/5ecd80c6c849eb2dc0c4608eecedb52b0ded5a9a/problems/angle-halfspaces), which address different distributions.

No matching earlier proof of the main claims was located. Search coverage is incomplete, especially for unindexed files, later versions and manuscripts using other terminology. Internal AI-assisted proof reviews and the finite scripts are documented separately from independent peer review. No formal verification of the general theorems is claimed.
