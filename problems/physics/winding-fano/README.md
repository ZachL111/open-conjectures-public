# Winding-current skewness under a Fano factor constraint

Zachary J. Lewis · Open Conjectures Public · Unrefereed preprint

[Paper](winding-fano.pdf) · [LaTeX](main.tex) · [Proof audit and prior work](audit.md) · [Recorded checks](check.txt)

A negative third cumulant of a positively oriented winding current requires at least seven states. If the Fano factor is at most **1/6**, the minimum rises to **ten**. A ten-state example with all rates strictly positive has $F\approx0.1616634092$ and $S\approx-0.0041638712$. The forward rates are 60 on one edge and 270 on the other nine. Every reverse rate is 1.

## The sharp noise bound

The model is a time-homogeneous continuous-time Markov chain on a single nearest-neighbor ring with $N\ge3$ sites, strictly positive rates in both directions and nonzero mean current. Count signed crossings of one edge, in units of full turns, oriented so the mean is positive. For the long-time cumulants per unit time $C_j$, use $F=C_2/C_1$ and $S=C_3/C_1$. The ratio $S$ differs from standardized skewness.

For $v>1/N$ write

$$
p=\min\left(v,\frac{N}{4(N-1)}\right),\qquad
m=\frac{1+\sqrt{(N-1)(Np-1)}}{N},\qquad b=\frac{1-m}{N-1}.
$$

Theorem 1 gives the sharp infimum over all positive drives and all allowed rates,

$$
\inf_{F\le v} S = 3p^2-2\big(m^3+(N-1)b^3\big).
$$

Every strictly bidirectional ring lies above the infimum. For $1/N<v\le N/[4(N-1)]$, requiring $F=v$ gives the same infimum. Theorem 6 quantifies the positive gap at finite affinity and identifies the limiting spectrum. Corollary 7 gives a state-count test for each noise level.

| Ring size | Can $S<0$ occur? | Can $S<0$ occur with $F\le 1/6$? |
|---|---|---|
| 3 to 6 | No | No. The noise cap itself is infeasible. |
| 7 or 8 | Yes | No. The sharp floor is positive. |
| 9 | Yes | No. The infimum is zero and is strict. |
| 10 | Yes | Yes. The rates above are one witness. |

The result applies to long-time cumulants. It gives no sampling guarantee for a finite record. Hidden excursions, extra cycles, different count units and time-dependent rates can change the problem.

## What the paper adds

The [companion paper](../winding-currents/) discusses unconstrained and fixed-affinity bounds. Earlier public manuscripts already contain those results. This paper compares rates at different affinities while enforcing the noise constraint, including the range where the cap changes the answer. The [audit](audit.md) separates those claims and links the closest prior work.

## Reproduction

In this directory, run the following with Python 3.9 or later and SymPy installed.

~~~sh
sh verify.sh
tectonic main.tex
~~~

The compilation produces main.pdf. The distributed PDF is named winding-fano.pdf. A change in build environment or time may change its bytes.

- [check_winding.py](check_winding.py) verifies the algebra of the constrained derivative, an adversarial cubic, the finite-drive comparison and the state thresholds. It compares exact expressions for cumulant ratios with tilted eigenvector derivatives on 260 inputs.
- [transfer.py](transfer.py) uses a two-by-two transfer matrix and exact fractions. It checks 87,360 labelled rate assignments and 4,500 seeded stress cases, including near equilibrium. It uses only the Python standard library.

OpenAI Codex assisted with mathematical derivation, literature research, internal review, coding and writing. No formal proof or external human peer review is claimed.
