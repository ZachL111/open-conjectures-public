# The rank of the twists in a weak converse theorem

[Preprint](converse-twists.pdf) · [LaTeX](main.tex) · [Finite checks](check.py)

**Status** — Conditional, AI-assisted and unrefereed. Independent verification and further priority checks remain open.

## Results

* **Theorem 1** proposes counterexamples to a weak converse implication in degrees $d\ge 4r+5$, even with every cuspidal twist up to rank $r$. It assumes temperedness through rank $r$ and the Riemann hypothesis for the associated Rankin–Selberg pairs.
* **Theorem 5** removes the temperedness assumption for $r=2$. It requires a common zero-free half-plane $\Re s>\sigma_0$ for the pole-cleared pair functions with $1/2\le\sigma_0<1-6/d$. In degree 13 the upper endpoint is $7/13$. The zero-free hypothesis remains a substantive assumption.
* **Section 5** explains the failure of this method at degree eight for character twists. The original question in degrees four through eight remains open in this work.

## Review guide

[Gu and Iskander, §13](https://hexagonmath.org/pdf/2612.02573v5) give the character counterexamples in degrees at least nine and develop the reflection method. Here the testing representations themselves include higher-rank cusp forms. The [companion counting paper](../weyl-schanuel/) supplies the local estimate and the level argument. Lemma 2 here keeps the continuous norm twists by using Plancherel in the scalar variable.

Check the diagonal subtraction at the unique matching pole, the terms at ramified primes, the estimates when discrete-series parameters nearly coincide, and the dependence of the contraction on all twisting representations. For the rank-two extension, inspect the fourth moment estimate and the uniform tail divided by the logarithmic weight.

The [Langlands repository](https://github.com/constantterm/gln/tree/2e2c0bfdd88e) suggested the hypotheses. The preprint assumes their classical versions directly. See [the verification notes](https://math.mit.edu/~drew/gln/) for the distinction between proof checking and mathematical interpretation.

## Reproduction

Run `tectonic main.tex` to build the PDF. Run `sh verify.sh` with Python 3.9 or later to compare with [the recorded output](check.txt). These arithmetic checks cover sample exponents, Jacobian determinants and archimedean block multiplicities. They do not verify the analytic construction or its hypotheses.
