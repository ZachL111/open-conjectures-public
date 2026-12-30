# Prior work and search record

**Search date** — 29 December 2026. This is a record of the comparisons used to select the problem and evaluate overlap. It does not establish priority.

## Question screened

For a single level-one Hecke–Maass form, sample a random point with $y=ts/(2\pi N)$ and $s$ in a fixed compact subinterval of $(1,2)$. Let $N$ diverge more slowly than every positive power of $t$. Is there an entire Gaussian field limit at wavelength scale for most forms, including a description on prescribed vertical lines? How do its moments change at the turning heights? Does the normalized fourth-moment correction have a law over forms?

## Closest mathematical comparisons

| Source | What it supplies and where the proposed argument differs |
| --- | --- |
| [Berry (1977)](https://doi.org/10.1088/0305-4470/10/12/016), [Hejhal and Rackner (1992)](https://doi.org/10.1080/10586458.1992.10504562), [Ingremeau](https://arxiv.org/abs/1712.03431) | Random wave prediction, numerical evidence for modular eigenfunctions and a local weak limit formulation. We use a moving center distribution that concentrates at the cusp. |
| [T. Zhu, arXiv:2612.39693v1](https://arxiv.org/abs/2612.39693v1), especially §§2.2, 9.5–9.6 | Announces the fixed bounded continuous weight fourth moment for level one. For the present sampling, the Radon–Nikodym derivative relative to normalized area is $ts^2w(s)/(6N)$. Its size grows like $t/N$. An error tending to zero for fixed weights cannot simply be multiplied by this factor. The moving measure also changes the question from a global moment to a local field limit. |
| [M. P. Young, arXiv:1711.03944](https://arxiv.org/abs/1711.03944), Conjecture 1.3 and §8 | Predicts an arithmetic secondary term for the second moment on a fixed vertical segment. The arithmetic factor at 1 is his. We obtain the reflected covariance across a moving vertical segment, including two spatial arguments, arbitrary bounded derivative order in the topology of convergence, and a term in the fourth moment from individual modes. Young's fixed-segment question remains open here. |
| [Q. Sun and Q. Zhang, arXiv:2611.10676](https://arxiv.org/abs/2611.10676) | Restricted quadratic mass on the imaginary axis under generalized Lindelöf. Our point samples have growing height. The proof also treats arbitrary horizontal coordinates. |
| [A. Ghosh, A. Reznikov and P. Sarnak, arXiv:1207.6625](https://arxiv.org/abs/1207.6625) | Uses the Fourier expansion, the Bessel transition and related estimates for zeros. The transition asymptotics are established tools. The proposed fourth-moment contribution requires separating the diagonal and controlling pairs with nearby turning points. |
| [P. Humphries and R. Khan, arXiv:1904.05235](https://arxiv.org/abs/1904.05235) | Dihedral random wave statistics. The level-one spectrum here has no dihedral forms. |
| [Y.-K. Lau and Y. Wang](https://hkumath.hku.hk/~yklau/p/43.pdf), Lemma 3.3, and [F. Brumley, J. Thorner and A. Zaman](https://doi.org/10.4171/JEMS/1134), Theorem 1.3 | Natural-counting trace and zero-density inputs. The paper uses these with a high even moment estimate, a uniform additive twist argument and a two-variable divisor convolution. The trace formula alone gives no spatial distribution for a fixed form. |

The closest version of a possible overlap is an existing theorem for heights comparable to $t$ divided by a slowly growing function, with the area of the region divided out. The searches did not locate a theorem giving the three conclusions together or a direct implication for any of the moving field, reflected field or fourth-moment transition claims. The underlying estimates and the general probabilistic methods all have precedents.

## Further comparisons for the horizontal law and higher moments

- [Sarnak's letter to Reznikov](https://publications.ias.edu/sites/default/files/SarnakJun08LtrNEW.pdf), point 4, predicts Gaussian behavior along a fixed closed horocycle. [Young](https://arxiv.org/abs/1306.1554) discusses this immediately after Conjecture 1.4. Theorem 4 here concerns typical moving heights and any prescribed sequence of probability measures. In particular, the precise condition for shrinking intervals is part of the conclusion.
- [Open Conjectures 199](../horocycle-que/) uses heights with polynomially many active modes. It proves estimates for quadratic mass and its height moments. Raising an integrated square to a power removes Fourier interactions that occur when the power is taken before the integral. Theorem 4 gives a law for the field, including moments, in the complementary subpolynomial regime. No result of paper 199 is used as a premise.
- [Nordentoft, Petridis and Risager](https://arxiv.org/abs/2011.05810) study shrinking regions at infinity for holomorphic eigenforms. [Humphries, §1.1.2](https://arxiv.org/abs/1705.05488) discusses earlier observations of Hejhal and Strömbergsson about the effect of cusp transitions on global moments of even order at least 12. The present law isolates a band whose probability is rescaled to one and gives joint distributions in the spectral family.
- [Luo](https://doi.org/10.1515/crll.1999.007) is a precedent for distributions of symmetric-square values at one. [Wu and Xu](https://doi.org/10.1007/s11139-013-9520-0) study Hecke power sums, and [Yang and Yang](https://arxiv.org/abs/2602.01571v2) treat moments in the regular algebraic setting. The Catalan numbers and the divisor-sum factorial are classical. Theorem 15 uses a family of short sums together with the same normalization at every order.
- Further searches used Gaussian restrictions to horocycles, Sarnak's prediction, shrinking horizontal intervals, local weak limits for arbitrary center distributions, high even moments, Airy spikes, higher Hecke power sums, and joint random Euler products. I found no earlier statement or direct implication giving the sampling criterion in Theorem 4 or the joint law in Theorem 15.

## Repository comparison

We inspected [constantterm/gln](https://github.com/constantterm/gln/tree/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474), including [Results/Main.lean](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L127-L138) and the [challenge definitions](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L23629-L23639). The relevant declarations concern temperedness and zeros of completed automorphic functions. [Sutherland's independent verification report](https://math.mit.edu/~drew/gln/) distinguishes checking the formal challenge from identifying its definitions with the classical objects. Section 6 states the precise classical hypotheses still needed and derives the quantitative estimates from them.

The original search of 195 preprints was refreshed against the [209-paper index](https://github.com/ZachL111/open-conjectures-public/blob/ce68e525cca7349bcd298dc58e5a8de7f757597d/README.md) after the appearance of paper 199. We found no indexed paper on the field limit or the fourth-moment transition. The article format follows the collection's LaTeX convention.

GitHub searches also surfaced [PC-001334](https://github.com/TianyuCodings/physics-commons-solutions/tree/main/PC-001334), [a mixing and Berry bounds project](https://github.com/xiaohuang-6/pc-1334-mixing-berry-rwm-bounds) and [a Hecke–Maass discrepancy project](https://github.com/xiaohuang-6/pc-14048-hecke-maass-discrepancy). The first two concern mixing and random waves on closed manifolds. The last concerns mass discrepancy in balls. None of the inspected material yielded the high-cusp field law or the distribution of the fourth-moment correction.

## Search coverage

Searches used general web results, arXiv metadata and full-text retrieval, GitHub repository and code queries, and the public preprint index. The following are reproducible query families, with spelling variants and combinations grouped.

- [Berry random wave conjecture and Maass forms](https://arxiv.org/search/?query=Berry+Maass+random+wave&searchtype=all), Gaussian distribution of Hecke eigenfunctions, local weak limits, modular surface, wavelength-scale statistics.
- [Maass forms and the cusp](https://arxiv.org/search/?query=Maass+forms+cusp&searchtype=all), moving cusp, high in the cusp, growing height, shrinking horocycles, vertical geodesics, restricted QUE, rational lines and Bessel turning points.
- Fourth power of Maass forms, fourth moment cusp contribution, exceptional heights, random Euler products, fourth powers of Hecke eigenvalues, Plancherel distribution, symmetric-square values at one, zero density.
- GitHub code searches for [Maass with moving cusp](https://github.com/search?q=%22Maass%22+%22moving+cusp%22&type=code), [Maass with random wave](https://github.com/search?q=%22Maass%22+%22random+wave%22&type=code), and comparisons using Berry, Gaussian, horocycle, local limit, fourth moment and high cusp.

Search indexes can miss recent revisions, text in unindexed PDFs, alternate terminology, nonpublic work and repository branches. A result may follow from a more general theorem with different language. The search should be refreshed before public submission.
