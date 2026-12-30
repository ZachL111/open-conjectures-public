# Random waves high in the modular cusp

Zachary J. Lewis • Open Conjectures • Unrefereed preprint  
Published 2026-12-30T00:03:29Z (2026-12-29T16:03:29-08:00).

[Paper](cusp-random-waves.pdf) · [LaTeX](main.tex) · [Prior work](PRIOR-ART.md) · [Proof checks](AUDIT.md) · [Test output](checks.txt)

## Problem

Berry's random wave prediction asks whether the view of an eigenfunction from a randomly chosen point, magnified to the wavelength scale, approaches a Gaussian plane wave. Conjecture A gives a fixed-region version on the modular surface. It remains open here.

The paper takes a smooth random height parameter $1<s<2$ and looks at height $y=ts/(2\pi N)$, where $t$ is the spectral parameter, $T<t\le 2T$, $N\to\infty$ and $\log N=o(\log T)$. About $N/s$ oscillatory Fourier modes are present. The region moves up into the cusp and its area tends to zero. Each form is studied separately, using its own spatial sampling law.

## Main results

| Result | Scope |
| --- | --- |
| Theorem 1 | For any prescribed admissible $N(T)$, a proportion tending to one of level-one Hecke–Maass forms has the Gaussian plane wave as local limit. Absolute moments below four converge. Those above four diverge. |
| Theorem 2 | The fourth moment has an explicit additive correction from the heights where modes stop oscillating. At $N\sim c\log T\log\log T$ the correction has a nondegenerate distribution over forms. |
| Theorem 3 | With horizontal position fixed, a second, reflected covariance term depends on rational approximations to twice that position. The comparison of laws is uniform over the position. |
| Theorem 4 | At a typical height the conditional field is Gaussian in the limit exactly when the largest sampling mass of an arc of length $1/N$ tends to zero. For uniform intervals of length $\ell$ the criterion is $N\ell\to\infty$. |
| Theorem 5 | A zero-density argument reduces the number of exceptions in a restricted range. Parts 2 and 3 state conditional extensions to individual forms. |
| Theorem 15 | The renormalized even moments above four have a joint limiting distribution given by Airy integrals and random Euler products. |
| Proposition 16 | An example with flat coefficients identifies the obstruction to estimating each oscillatory integral separately at fixed height. |

Theorem 2 concerns two different averages. First integrate the fourth power in space for one form. Then consider the resulting number across the forms with equal counting weights. For example, if $N=(\log T)^{1/2}$, values converge in distribution to a normal random variable even though their fourth moments diverge. Heights of very small probability account for the difference.

Theorems 1–4, 5(1) and 15 use established inputs. The potential role of [constantterm/gln](https://github.com/constantterm/gln) is explained in Section 6.4. We retain the hypotheses in Theorem 5(2–3). No files in that project are needed to compile or test this preprint.

Theorems 4 and 15 concern different ways to sample. At a typical height, the sixth moment along the circle is close to 15. Averaging that same moment over the entire band instead gives a quantity of scale $t^{1/3}(\log N)^4/N^2$ with an arithmetic factor. Rare heights have a large effect on this average.

[Paper 199](../horocycle-que/) treats quadratic mass for polynomially many active modes. This paper addresses the distribution of the field in a different range and does not rely on any result from paper 199.

## Reproduction

Run these commands from the extracted directory with a Python 3 environment containing NumPy and SciPy.

~~~sh
sh verify.sh
sh verify.sh --build
~~~

The second invocation repeats the checks and builds the manuscript in a temporary directory. For a persistent PDF run the following command.

~~~sh
tectonic --keep-logs main.tex
~~~

Tested with Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0 and Tectonic 0.17.0. Tectonic may need to download TeX packages on a first run. The Python programs use no network. The checksums apply to the distributed files before editing. Rebuilt PDFs may differ in metadata. The bibliography is embedded.

## Authorship and status

OpenAI Codex assisted with the research, derivations, manuscript and tests. Mathematical review and priority assessment are still required. The finite calculations test components of the argument. They cannot establish a spectral limit.
