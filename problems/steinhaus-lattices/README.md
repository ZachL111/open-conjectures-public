# The measurable Steinhaus problem for arbitrary lattices in dimension at least three

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Manuscript](steinhaus-lattices.pdf) · [LaTeX](main.tex) · [Statement](Statement.md) · [Checks](verify.py) · [Transcript](check.txt) · [Lean project](lean/)

The paper proves that no Lebesgue measurable set meets almost every rotated and translated copy of a given full-rank lattice in exactly one point in dimension three or higher. It allows every real positive definite Gram matrix.

[Kolountzakis and Wolff](https://doi.org/10.1112/S0025579300007750) treated the integer lattices in these dimensions. [Chan and Mauldin](https://sites.math.unt.edu/~mauldin/papers/no140.pdf) extended this to lattices equivalent to integral lattices. Section 1 explains why the lattice length comparison used there cannot handle generic Gram matrices. The [related planar manuscript](https://github.com/ZachL111/open-conjectures-public/blob/main/problems/steinhaus/steinhaus.pdf) treats a different dimension under an arithmetic hypothesis.

## Proof outline

1. Sections 2 and 3 give two estimates for ternary quadratic forms. The proof adapts the lattice-height method of [Buterus, Götze, Hille and Margulis](https://arxiv.org/abs/1004.5123v4) to a local average with an exponent below two.
2. Section 4 proves Proposition 7 on the local second moment of a positive sum of spherical measures. Keeping the oscillation in the separation between two sphere centers gives the saving in (4.6).
3. Section 5 uses the same shell estimates to test a smoothed sphere sum against any bounded measurable set at the inverse radius scale.
4. Section 6 combines the two estimates with dual lattice sampling. Doubling a translation gives a lower bound on the Fourier energy outside a ball. The two analytic estimates force an incompatible recurrence with exponent product 21/20. The translation lemma and the deduction of the contradiction from the estimates have [Lean proofs](lean/). The estimates themselves are proved in the manuscript.

## Reproduction

Run `sh verify.sh` with Python 3.9 or newer. The standard-library script checks the exponents using exact rational arithmetic, 2,160 phased volume identities and 12,000 sphere configurations including the strip and coarea formulas. These are finite supplementary tests.

Compile `main.tex` three times with pdfLaTeX or run `tectonic main.tex` to produce `main.pdf`. The supplied PDF is named `steinhaus-lattices.pdf`.

OpenAI Codex generated the mathematical argument and proofs, tested the identities and parameter inequalities, screened the literature and assisted with manuscript preparation. Independent review of the proofs and priority remains outstanding.
