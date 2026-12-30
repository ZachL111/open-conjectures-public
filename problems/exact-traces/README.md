# Exact local traces and prime zeros in the weight-twelve Hecke recurrence

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Preprint](exact-traces.pdf) · [LaTeX](main.tex) · [Finite checks](check.py) · [Transcript](check.txt)

## Question

How far can individual character estimates go toward Lehmer’s conjecture if every local matrix has exactly the prescribed integer trace and determinant?

Theorem 1 gives a conditional example in which the number of prime zeros up to $x$ has order

$$
\frac{x^{3/4}}{\sqrt{\log x\,\log\log x}}.
$$

The matching upper bound for sequences satisfying the stated tests is unconditional. The construction assumes GRH for Dirichlet $L$-functions, including the Riemann hypothesis for the zeta function. One can then take every auxiliary prime $q\ge5$ other than the indexing prime $p$. At each such prime the local matrix has trace $A_p$ and determinant $p^{11}$ in $\mathbb Z_q$.

The integer sequence obeys the weight-twelve Hecke recurrence. To prescribe agreement with Ramanujan’s coefficients modulo a fixed $M>1$, the theorem adds Artin holomorphy and Dedekind GRH for the fields specified in Section 1 and excludes the prime divisors of $M$ from the auxiliary primes.

These matrices need not arise from a common Galois representation. The example supplies no zero of Ramanujan’s tau function. Lehmer’s conjecture remains open.

## Relation to previous work

[Preprint 196](../lehmer-projective/) matched the trace modulo one prescribed modulus at each prime. Section 7 of that paper left open the exact local identity. Theorem 1 here gives simultaneous equality at every permitted prime and includes characters of the full general linear groups. Equation (2) specifies the interval tests. Pure determinant terms of angular degree zero are deterministic and are treated separately in the smooth estimates.

The local density in Section 2 is related to [Gekeler’s trace factors](https://www.math.uni-sb.de/preprints/preprint71.pdf) and [work of David, Koukoulopoulos and Smith](https://arxiv.org/abs/1510.05935). The proposed new step is Proposition 6. A single prime multiplier, sampled with a positive weight obtained by truncating the square root of the density and squaring, approximates all the character averages at once. Sections 5 and 6 apply this to the valuation laws and selection argument of preprint 196. The [Langlands repository](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L22706-L22724) motivates the Artin comparison. All analytic hypotheses are stated in the paper.

## Verification

Run `sh verify.sh` in this directory with Python 3.10 or later. The script uses the standard library and compares its output with the transcript. It checks finite matrix counts by scalar depth, two character identities, orthogonal conductor projections, positive prime weights and exact lifts. These examples do not verify the analytic estimates or the infinite construction.

Run `tectonic main.tex` to build `main.pdf`. The published copy is named `exact-traces.pdf`.

OpenAI Codex assisted with the derivations, literature review, proof checks, software and manuscript preparation. The general proofs and priority remain subject to independent review.
