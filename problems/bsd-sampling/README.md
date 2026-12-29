# Sparse Euler products and the original Birch and Swinnerton-Dyer conjecture

[Preprint](bsd-sampling.pdf) · [LaTeX](main.tex) · [Finite checks](checks.py) · 29 December 2026

**Status** — AI-assisted, unrefereed preprint. The paper gives a proposed criterion for RH and conditional results on the original prime product. It does not establish RH, the rank formula, or convergence of the product through all cutoffs.

## Results for review

* **Theorem 1** recovers the supremum of horizontal displacements of zeros to the right of the critical line from real log moduli at sharp cutoffs. It treats the Riemann zeta function with its pole term subtracted and elliptic curve L-functions. The cutoff sequence is fixed first. A set of vertical parameters of logarithmic capacity zero may be exceptional. The proof requires no hypothesis on the zeros.
* **Theorem 2** assumes RH for the curve. For bases outside a set of Hausdorff dimension zero, the normalized fluctuations at $b^n$, $b^{n^2}$ and higher polynomial powers have a joint product law with convergence of all mixed moments. The same curve may occupy every coordinate. This includes averages over intervals whose starting index grows polynomially in their length.
* **Theorem 3** bounds the logarithmic Hausdorff measure of bases at which the analytic product prediction fails. If the full prediction fails, the exceptional bases contain a dense countable intersection of open sets and satisfy a lower measure bound. The upper estimate assumes RH for the curve.
* **Theorems 8 and 9** allow any prescribed base by varying a multiplier or the exponent. The law for a fixed base with a varying multiplier may retain frequency relations. A particular base, multiplier and exponent taken together can remain exceptional.

## Prior work and scope of the search

[Sheth](https://arxiv.org/abs/2312.05236v4) obtains a finite-logarithmic-measure exceptional set. The unscaled conclusion along geometric sequences for Lebesgue almost every base follows from that result by integration. [Simultaneous crossings of elliptic curve prime products](https://hexagonmath.org/pdf/2612.04721v1) already gives the continuous law with full support, the comparison to a zero series, and estimates for continuous averages of the ratios. Its [public source](https://github.com/twinheterodox/number-fields-and-arithmetic-geometry/tree/a11580dd2edfa9ad2897c218f4b3df88fe756e24/elliptic-prime-products) was checked as well. The proof here gives explicit estimates for the omitted frequencies on the discrete samples themselves.

[Chen](https://hexagonmath.org/pdf/2612.09166v1) studies exponential growth using weighted sums and moving grids. [Gardiner and Manolaki](https://arxiv.org/abs/1602.03323) use nonpolar sets in controlling Dirichlet polynomials. The first theorem here employs two applications of Cartan’s envelope theorem to successive differences and their real parts. It leaves the lower growth estimate at any one prescribed height open.

The [Langlands project](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/Challenge.lean) motivated separating the standard L-function from its Rankin–Selberg product. No claim about formal verification of the analytic inputs is required for these statements. The paper cites the established prime number theorem used for the pair.

Searches covered public GitHub code, arXiv, Hexagon and indexed literature, including partial Euler products, geometric or polynomial sampling, almost periodic error terms, prime races, capacity, and exceptional Hausdorff gauges. No matching statement of the main discrete or vertical growth results was located. The search cannot guarantee priority.

## Reproduction

Run `sh verify.sh` with Python 3.10 or later. Only the standard library is needed. The program checks small point counts, local factors, vertical differences of log moduli, and exact identities for shifted powers. It does not verify the asymptotics. Run `tectonic main.tex` to compile the manuscript. The published PDF is named `bsd-sampling.pdf`.
