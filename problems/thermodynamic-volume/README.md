# Unbounded thermodynamic volume at fixed black hole mass

Zachary J. Lewis · 2027-01-01T01:00:34Z · Unrefereed candidate disproof

[Paper](thermodynamic-volume.pdf) · [LaTeX source](main.tex) · [Audit and prior work](audit.md) · [Recorded checks](verification.txt)

## Question

[Mann, Pourhassan and Dehghani](https://arxiv.org/abs/2609.14108) proposed that the thermodynamic volume of an asymptotically flat black hole is at most the Schwarzschild volume at equal mass. Their equation (35) defines volume by the change in mass when cosmological pressure varies at fixed entropy, angular momenta, charges and other work data. This paper concerns the **left side of their equation (48)**. The examples satisfy the ordinary Penrose inequality and the reverse isoperimetric inequality.

## Two ways the upper bound fails

**In four dimensions**, a charged black hole is surrounded by neutral particles on circular orbits. A distant band of matter changes the rate of a clock near the black hole by order 1/R across a region whose volume scales like R³. Together these give a volume response of order R². The underlying pressure derivative is calculated on a family of equilibrium solutions with the particle rest masses and specific angular momenta held fixed.

Four bands allow the ADM mass, charge, horizon area, temperature, electric potential and total particle rest mass to stay the same across examples while the response grows without bound. The material profiles can differ across these examples. Each derivative holds its own full profile of orbital data fixed. With a prescribed upper radius for the cluster the paper gives a sharp finite replacement bound.

**In vacuum**, a six-dimensional Myers–Perry solution with one nonzero rotation parameter and squared spin ratio 63 has exactly 67/64 of the proposed maximum. The ratio is unbounded in every dimension from six onward. The paper also determines the sharp lower endpoint at fixed mass and shows that one spin maximizes volume at fixed mass and sum of squared angular momenta in those dimensions.

## Limits of the result

The matter example has smooth geometry and stress, with a distribution supported on circular orbits in momentum space. It passes the local heat capacity and compressibility tests at fixed charge and material data. Full dynamical stability remains open. These are black holes with exterior matter in four dimensions. The vacuum counterexamples require higher dimensions. No claim is made of a failure for four-dimensional Kerr or Reissner–Nordström.

## Reproduce

Run in this directory with Python 3, NumPy, SciPy and SymPy. A pdfLaTeX installation with Latin Modern, microtype and PGFPlots builds the manuscript. The paper builds independently of the Python runs.

```sh
sh verify.sh
pdflatex -halt-on-error -jobname=thermodynamic-volume main.tex
pdflatex -halt-on-error -jobname=thermodynamic-volume main.tex
pdflatex -halt-on-error -jobname=thermodynamic-volume main.tex
```

- [exact.py](exact.py) checks algebraic identities, rational estimates and 15,161 spin tuples.
- [orbits.py](orbits.py) compares the variational calculation with fresh equilibrium solutions at neighboring pressures. It checks the energy scaling relation, both heat capacities, both compressibilities and the outer-radius bound.
- [bands.py](bands.py) solves the three matching conditions of the four-band construction using two quadrature orders.

The argument is analytic. The code checks selected steps and examples. Floating-point errors can vary between platforms. OpenAI Codex assisted with research, derivation, writing, programming and internal checks. Independent human review and definitive priority assessment remain open.
