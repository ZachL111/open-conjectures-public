# Half-space discrepancy for joint Sato–Tate moments

[Preprint](angle-halfspaces.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Recorded output](check.txt) · 29 December 2026

**AI-assisted, unrefereed preprint.** The extremal bounds and the integer sequence construction concern moment assumptions. The application to primes of fixed elliptic curves is conditional. The Akiyama–Tanigawa conjecture for actual curves remains unresolved here.

## Results for review

* Theorem 1 computes the sharp order of the half-space error under a uniform bound $\delta$ on normalized nonconstant products of $\mathrm{SU}(2)$ characters. For a fixed normal with $r$ nonzero coordinates the order is $\delta^{1/(r+1)}$. The implicit equation in the theorem allows the normal to vary.
* A second sharp estimate includes a simultaneous box discrepancy bound. The lower construction uses a mixed derivative supported near a plane and can preserve every proper marginal for a fixed full-support normal.
* For two elliptic curves the proposed conditional estimate for the trace comparison count has error $O(x^{5/6}(\log x)^{-2/3})$. Section 5 states a sufficient mixed symmetric-power hypothesis, including its dependence on the degrees. Section 7 gives an unconditional application to shifted Kloosterman sums.
* Section 6 constructs one sequence of integer traces in the Hasse intervals with the predicted size of the worst joint error at every sufficiently large cutoff. Each proper coordinate projection has a square-root error up to logarithms. Traces are chosen separately at each prime. A global elliptic curve need not realize them.

## Prior work checked

[Chen, §13](https://hexagonmath.org/2612.04694v2) treats smooth prime estimates and angle rectangles. [Grenfell](https://github.com/macklpgr/joint-sato-tate-moments) already gives sharp box discrepancy, sign examples and shifted sums. The uniform-measure comparison between isotropic and box discrepancy has a [classical precedent](https://doi.org/10.1007/s00605-022-01742-w). [Miller](https://ecommons.cornell.edu/entities/publication/0dbe751e-6d49-4641-9fa9-08168dfe992e) and [OmoriRay and collaborators](https://github.com/OmoriRay/Maximal-Sato-Tate-Wasserstein) give related constructions in one dimension.

The distinctive questions here concern thresholds such as $\theta_1<\theta_2$, dependence on the normal under both constraints, and simultaneous sharpness over all large cutoffs with small projected errors. The search included journals, theses, arXiv, Hexagon and public GitHub material. Priority remains provisional.

## Reproduction

Run `sh verify.sh` with Python 3.10 or later, NumPy and SciPy. The checks cover 840 Fourier coefficients, 54 scale and normal combinations, four central excesses and 120 integration-by-parts comparisons. They use floating-point quadrature and do not certify the proofs. Build with `tectonic main.tex`.
