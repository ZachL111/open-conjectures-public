# Schmidt attainment for the nonlocal stabilizer Rényi entropy of two qutrits

Zachary J. Lewis · Independent researcher · 31 December 2026

**Unrefereed preprint with a candidate computer-assisted proof.** The result treats all pure states in dimension 3 × 3 for the second stabilizer Rényi entropy, with independent, unrestricted unitary changes of the two local bases.

[Manuscript](qutrit-magic.pdf) · [LaTeX source](main.tex) · [Exact verifier](verify.py) · [Rational certificate](certificate.json)

Published `2027-01-01T00:47:07Z` (`2026-12-31T16:47:07-08:00`). Original manuscript completed `2027-01-01T00:30:58Z`. Run [verify.sh](verify.sh) with `sh verify.sh` to reproduce the [recorded checks](check.txt). Compiling [main.tex](main.tex) produces `main.pdf`.

## What the theorem says

A qutrit has three basis states. For two qutrits, how much nonstabilizerness survives even after each party chooses a basis to minimize it? The proposed answer uses just the three eigenvalues of either reduced density matrix. Our proof establishes why matching computational basis labels attain the global minimum on the entire local-unitary orbit.

For the nonnegative Schmidt amplitudes $\lambda_i$ with $\sum_i \lambda_i^2=1$, let $p=\sum_i \lambda_i^4$, $e=(\lambda_0 \lambda_1 \lambda_2)^2$ and $s=\sum_i \lambda_i$. The minimum equals

$$-\ln(1-2p+2p^2+4es^2).$$

The largest such minimum is $\ln 2$, attained exactly when the reduced state has eigenvalues $(1/2,1/2,0)$. At full Schmidt rank every minimizer is a local Clifford image of the aligned state. At rank two a relative phase is free. The manuscript gives a quantitative bound for the two extreme Schmidt vectors as well.

The result covers the two-qutrit case. It leaves open the extension to other prime dimensions. It gives no claim for mixed states, other Rényi orders or the separate problem of maximizing magic over arbitrary states.

## Reproducing the proof

Run the following command from this directory with Python 3.10 or newer. The verifier uses the standard library alone.

```sh
python3 verify.py
```

Expected output

```text
Verified 45 polynomial identities over 9144 monomials.
Checked 2489 positive rational terms.
Verified the aligned formula and both endpoint remainders.
```

The file `certificate.json` records one list for each coefficient of the polynomial in the two consecutive Schmidt gaps and the smallest amplitude. Each key `"a,b"` maps to `[denominator, [[i, j, numerator], ...]]`. Indices are zero-based four-digit ternary words in lexicographic order. The two endpoint terms are displayed separately in the paper. The verifier checks signs, forms the adjugate and determinant polynomials, and compares every integer coefficient. It also independently expands the closed formula for the aligned state. A random sample of unitaries cannot substitute for these identities.

Numerical linear programming selected candidate supports. Exact rational reconstruction and the separate integer calculation establish the identities without relying on the optimizer. The calculation is reproducible code, with no formal proof-assistant certification or peer review. To build the manuscript, run `tectonic main.tex` or use two passes of pdfLaTeX in a full TeX distribution.

## Relation to prior work

- [Busoni, Gargalionis, Wallace and White, Phys. Rev. A 114, 042414 (2026)](https://doi.org/10.1103/jh55-rmc6) proposed Schmidt attainment and derived the conditional formula. See [arXiv:2603.09155v2](https://arxiv.org/abs/2603.09155v2), especially Section III and Eqs. (45)–(46). Their application treats pion scattering. The formula and extremal value are theirs.
- [Knipfer, Roman, Matcheva and Matchev, arXiv:2607.07197](https://arxiv.org/html/2607.07197v1) discuss the same hypothesis in Section III.1 and Eq. (31), in terms of Schmidt probabilities.
- [Sierant, arXiv:2609.13106](https://arxiv.org/abs/2609.13106) reduces the analogous qubit optimization to one local basis. The qutrit Weyl average here acts as a ternary reflection, which supplies a different finite certificate.

The priority check on 31 December 2026 covered the authors, titles, preprint identifiers, citation trails and combinations of “Schmidt attainment”, “two qutrits”, “nonlocal magic”, “nonstabilizerness” and “stabilizer Rényi entropy”, including searches for public proofs and code. We found no earlier general proof for two qutrits. This search cannot establish priority exhaustively.

OpenAI Codex, including parallel agents, assisted with literature searches, proof development, the certificate, software, checks and drafting.
