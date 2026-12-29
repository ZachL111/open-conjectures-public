# The Weyl–Schanuel law and Sato–Tate for the universal family of cusp forms

[Preprint](weyl-schanuel.pdf) · [LaTeX](main.tex) · [Finite checks](check.py)

**Status** — AI-assisted, unrefereed preprint. The paper proposes an unconditional argument. Independent review and further priority checks remain open.

## Results

* **Theorem 1** treats the full family over a number field, including nonspherical archimedean types in rank at least three. The error is qualitative.
* **Theorem 2 and Corollaries 6–7** describe the local laws and the universal-family version of Sato–Tate. A product probability almost surely has infinitely many ramified places. The full Cartesian product accommodates this law.
* **Section 5** counts families with restricted conductors. For conductors equal to a varying prime ideal raised to a fixed power $a$, the exponent becomes $n+1/a$. Powers of one fixed prime give a different limiting formula that depends on the cutoff in rank two over the rationals.
* **Section 6** allows several prime norms to grow subpolynomially with the family cutoff. The last corollary gives a complex Gaussian limit for normalized sums of traces on a dyadic interval of primes.

The paper does not address prime equidistribution for a single cusp form. The use of Rankin–Selberg zero-free hypotheses in the [companion preprint](../converse-twists/) is confined to that paper.

## Review guide

[Brumley and Milićević](https://arxiv.org/abs/1805.00633) give the expected constant, a theorem in low rank and for the spherical family, and a conditional deduction of the Sato–Tate law. The universal-family question appears in [Sarnak, Shin and Templier, §2.10](https://publications.ias.edu/sites/default/files/Families%20of%20L-Functions%20and%20their%20Symmetry.pdf). [Jana and Nelson](https://arxiv.org/abs/1911.01880) develop the analytic newvector method. [Finis and Lapid](https://arxiv.org/abs/1504.04795) supply the fixed-test limit. For earlier central limit theorems in other families see [Kim, Wakatsuki and Yamauchi](https://arxiv.org/abs/2501.12704).

The steps to check most carefully are the linear dependence on central eigenvalues in Lemma 3, the common unipotent period lattice and the first nonzero matrix entry in Proposition 4, and the truncated trace and approximation of spectral windows in Section 6.

## Reproduction

Run `tectonic main.tex` to build the PDF. Run `sh verify.sh` with Python 3.9 or later to compare with [the recorded output](check.txt). The tests cover both orderings of the symmetrized principal minors through rank five, fixed-row bounds over small residue rings and local oldform inversion. They verify finite calculations only.
