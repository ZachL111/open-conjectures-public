# Vertical Sato–Tate in short intervals of traces

[Preprint](short-vertical.pdf) · [LaTeX](main.tex) · [Tests](test_traces.py) · [Transcript](check.txt) · [Prior work](../ma-vertical/PRIOR-ART.md)

For each prime $p$, choose a nonsingular short Weierstrass equation uniformly over $\mathbb F_p$. How short can an interval of traces be while its probability still agrees with the semicircle prediction? Theorem 1 measures the largest relative error over all intervals with at least $H$ integer traces, including those near the Hasse endpoints.

| Primes | Length condition | Assumption |
| --- | --- | --- |
| Mean of the maximum over $X<p\le2X$ | $\log H/\sqrt{\log\log X}\to\infty$ | Unconditional |
| Every sufficiently large prime | $H\ge\exp(5\sqrt{\log p\log\log p})$ | Unconditional |
| Every sufficiently large prime | $H\ge(\log p)^{2+\varepsilon}$ | GRH for primitive quadratic Dirichlet functions |

The first result allows intervals chosen after seeing $p$. Lemmas 4–5 express a complete moment in two variables as a sum over split and nonsplit quadratics and bound the maximum over starting points. Theorem 7 treats joint moments of translated trace probabilities after removing the semicircle factor.

### Application to Lang–Trotter

Fix any non-CM elliptic curve over the rationals. Vary just the second curve in an integer box and count good primes between $X$ and $2X$ for which the two traces sum to a specified integer or fall in an interval.

- **Theorem 2** gives unconditional upper and lower bounds of order $\sqrt X/\log X$ for the mean at one target. It gives an asymptotic for growing intervals in the first range above, and concentration around the mean under larger box conditions, even at one target.
- **Theorem 8** gives an exact single-target coefficient assuming qualitative Chebotarev–Sato–Tate at fixed torsion levels and GRH for specified division fields. The mean absolute error over a growing interval requires only the first assumption.

The earlier [family preprint](https://github.com/ZachL111/open-conjectures-public/tree/bcfbfbcb074b96fcf7299d10fdbf994e244eb282/problems/lang-trotter-average) varied both equations. Lang–Trotter for two fixed curves remains open here.

### Verification

Run `sh verify.sh` with Python 3.10 or later, or `tectonic main.tex` to rebuild the manuscript. The tests check 3,227 multisets of shifts, 108 composite moments, 4,248 maximum and translation inequalities, 1,260 matrix counts and 18 shifted factorizations.

This is an AI-assisted, unrefereed preprint. The finite checks leave the asymptotic claims to the written arguments. Independent peer review and complete priority checks remain outstanding.
