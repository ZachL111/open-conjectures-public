# The measurable planar Steinhaus problem

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Manuscript](steinhaus.pdf) · [LaTeX](main.tex) · [Lean project](lean/) · [Theorems](Statement.md) · [Checks](verify.py) · [Transcript](check.txt)

The paper proves that no Lebesgue measurable set in the plane meets almost every rotated and translated copy of the square lattice in exactly one point. The same argument covers every planar lattice whose Gram matrix is rational up to scale.

[Jackson and Mauldin](https://doi.org/10.1090/S0894-0347-02-00400-9) constructed a set satisfying the pointwise incidence condition without assuming measurability. [Kolountzakis and Wolff](https://doi.org/10.1112/S0025579300007750) ruled out the higher-dimensional measurable analogues and proved that a measurable planar example would have to have an infinite second moment. [Chan and Mauldin](https://sites.math.unt.edu/~mauldin/papers/no140.pdf) treated lattices equivalent to integral lattices in dimensions at least three.

## How the argument works

1. Section 2 uses Parseval for subsets of a hypothetical tiling set to control its high-frequency Fourier energy by the area outside a disk.
2. Sections 3–4 select a positive weighted sum of circles and state the central local second-moment estimate as Proposition 6.
3. Sections 5–8 prove that estimate. Near tangency, the squared distance to the line of centers is an integer minus a quadratic in a second integer. Rational lines, a sieve and the minimum area of a lattice triangle control the resulting singular sum.
4. Section 9 uses the estimate to force an initial power bound for the area at infinity, then increases the exponent beyond two. The resulting finite second moment contradicts the obstruction of Kolountzakis and Wolff.
5. Section 10 gives the lattice extension.

## Reproduction

Run `sh verify.sh` with Python 3.9 or newer. The script uses only the standard library. It verifies rational inequalities for the four smoothing scales and the final exponent increase. It also checks 15,000 circle configurations, 729 block sieve examples, 70,056 affine sieve residue counts and 664 rectangular sieve residue counts. These finite tests supplement the analytic proof.

The [Lean guide](lean/) gives instructions for checking the proof that the two squared pairing estimates imply a finite second moment. The analytic estimates and the final contradiction are outside the formalization.

Compile `main.tex` three times with pdfLaTeX or run `tectonic main.tex` to build `main.pdf`. The supplied PDF is named `steinhaus.pdf`.

OpenAI Codex generated the mathematical argument and proofs, tested the identities and parameter inequalities, screened the literature and assisted with manuscript preparation. Independent review of the proofs and priority remains outstanding.
