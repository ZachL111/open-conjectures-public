# Failure of fixed-charge specific heat bounds for scalarized black holes

Zachary J. Lewis · Unrefereed preprint · 2027-01-01T00:46:22Z

Published in [Open Conjectures Public](https://github.com/ZachL111/open-conjectures-public). Prepared with assistance from OpenAI Codex.

[Read the preprint](black-hole-specific-heat.pdf) · [LaTeX source](main.tex) · [Sources and audit](audit.md)

Lu and Lü proposed two limits on how fast the temperature of a static spherical black hole can change with entropy at fixed charge. The proposed counterexample uses a family of black holes with a nonconstant scalar field. Entropy reaches a minimum while temperature is still rising. At regular points on opposite sides of that minimum the temperature slope becomes arbitrarily large with opposite signs. The gauge coupling stays positive and the strong and dominant energy conditions hold.

## Results

- Theorem 1 gives both signs in one fixed theory. No derivative is taken at the turning point.
- Theorem 2 constructs any prescribed finite number of violations in one model at common mass and charge, all with more entropy than the corresponding Reissner–Nordström solution. The model can depend on the number of examples and the requested size of the violation.
- Proposition 6 gives the radial index for the small-amplitude witnesses in Theorem 2. Only the lower-bound witnesses have a nonnegative radial quadratic form.
- Appendix A treats the exterior exponent hierarchy of Sun and coauthors for analytic, ordinary Einstein–Maxwell–scalar models at a nonextremal, nodeless onset of finite contact order.

The restricted theorems for reciprocal metric components and extremal horizons are unaffected. The calculations neither prove full dynamical stability nor select a globally preferred phase. No independent human review or machine-checked proof is claimed.

## Numerical example

Both rows use electric charge 1 and mass 1.060150. The last column is the slope multiplied by $4\sqrt{\pi} S^{3/2}$. The argument in the paper is analytic. The table is a separate floating-point test.

| Horizon scalar squared | Proposed lower limit | Proposed upper limit | Calculated slope |
| ---: | ---: | ---: | ---: |
| 0.02155135 | −0.25610 | 1 | −19.4942 |
| 0.02907455 | −0.25848 | 1 | +20.6692 |

## Reproduction

Run from this directory with Python 3, NumPy and SciPy. A LaTeX installation with Latin Modern, microtype and PGFPlots builds the paper. The checked-in curve data allow a build without running either numerical test.

```sh
sh verify.sh
pdflatex -halt-on-error -jobname=black-hole-specific-heat main.tex
pdflatex -halt-on-error -jobname=black-hole-specific-heat main.tex
pdflatex -halt-on-error -jobname=black-hole-specific-heat main.tex
```

[check.py](check.py) integrates from the horizon, differentiates the zero-source condition and tests a centered secant. [collocation.py](collocation.py) independently solves a boundary-value problem with unknown horizon radius and varies the target mass. Neither script needs a network connection. Use `python3 check.py --curve` to regenerate [curve.dat](curve.dat) for Figure 1. Compare the output with [verification.txt](verification.txt) and [collocation.txt](collocation.txt). Keep Python assertions enabled.

The next review should examine the two local thermodynamic coordinates, the radial constraints and the scope of the original conjecture. A useful computational follow-up is interval certification of the particular numerical pair.
