# Quantum unique ergodicity on moving horocycles

[Preprint](horocycle-que.pdf) · [LaTeX](main.tex) · [Finite checks](checks.py) · [Transcript](checks.txt)

Zachary J. Lewis · 29 December 2026 · AI-assisted, unrefereed preprint

The problem is the Maass part of [Young's Conjecture 1.4](https://arxiv.org/pdf/1306.1554#page=5). A high-frequency eigenfunction can equidistribute over the modular surface while a single horizontal curve carries exceptional mass. This paper asks what happens as the curve moves into the cusp.

**Scope.** The paper proposes unconditional results for a density-one family of level-one Hecke–Maass forms. The individual-form argument assumes the zero-free half-planes in Hypothesis H. The full unconditional Maass conjecture and the holomorphic clause remain open in this work. The manuscript records the role of the formal Langlands repository separately. Its statements are not used to discharge H.

## Results for review

- **Theorems 1 and 2** address a range of heights simultaneously. Removing the two frequencies nearest the Bessel turning point gives a two-point limit at wavelength scale. For the constant test, Parseval restores the omitted pair exactly.
- **Theorem 3 and Corollary 4** distinguish distribution relative to the total mass from an absolute unit-mass asymptotic. A selected height of order $T^{2/3}$ can carry a positive excess while the normalized horizontal distribution still converges to the uniform measure.
- **Theorem 5** gives a threshold for higher moments of the mass error. Set $X=T/(2\pi y)$ and sample $X$ uniformly on $[T^\gamma,2T^\gamma]$. In density one, for $2<r\le13$, the $r$th absolute moment tends to zero above $\gamma_r=(r-2)/(3(r-1))$ and diverges at or below it. Under H the same dichotomy holds for every sequence for $2<r\le4$. H and finite-place Ramanujan give all finite orders above two. For example, at $\gamma=1/6$ the second moment tends to zero and the third absolute moment tends to infinity.
- **Proposition 6 and Lemmas 11–14** contain the arithmetic estimates, the integrated Airy profile, the concentration argument at equality and the spectral bounds for high moments. The density-one argument permits an exceptional family.

## Prior results and limits of the search

[Toth and Zelditch, Proposition 38](https://arxiv.org/pdf/1104.4531#page=46) already give a fixed closed-horocycle quantum ergodic restriction result. [Ghosh, Reznikov and Sarnak, Proposition 3.4](https://arxiv.org/pdf/1207.6625#page=14) isolate the Airy term. Section 10 explains a discrepancy with the uniform estimate in their Theorem 5.1(2) as printed in arXiv v3, under the horizontal coordinate measure. Their fixed-height bound is unaffected. [Buttcane and Khan, Lemma 2.1](https://arxiv.org/pdf/1606.06703#page=3) already yield conditional height-averaged second-moment control for the unweighted mass by Mellin inversion. The paper also uses [Huang's prime moment estimate](https://arxiv.org/pdf/2612.22318#page=5) and [Young's Kuznetsov transform](https://arxiv.org/pdf/2205.07754#page=8).

The results submitted for scrutiny concern the uniform moving-height decomposition, the weighted two-point limit, and the transition for moments across heights, especially equality. Searches of indexed papers, preprints and public code on 29 December 2026 found no matching proof of that combination. Some recent comparisons were limited to abstracts. Priority and mathematical correctness await independent review.

## Reproduction

Run `sh verify.sh` in this directory using Python 3 with SymPy 1.14.0 and mpmath 1.3.0. It compares the output with the included transcript. The tests check the Hecke polynomial identities, interval counts, exponent calculations, phase derivatives, Bessel integrals and finite Airy profiles. They do not verify any asymptotic statement. No Lean formalization is claimed.

Compile `main.tex` with pdfLaTeX three times, or with Tectonic. The published PDF is named `horocycle-que.pdf`.
