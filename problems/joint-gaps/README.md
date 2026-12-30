# Simultaneous gaps at the symmetry point

**Zachary J. Lewis** · Open Conjectures · Unrefereed preprint

[Paper](joint-gaps.pdf) · [LaTeX](main.tex) · [Verification](verify.sh) · [Related work](PRIOR-ART.md)

For a fixed set of four different primitive real characters, twist each by the same Legendre symbol modulo a varying prime p. How often do all four functions have a gap around the central point? This paper studies a joint prediction motivated by the Katz–Sarnak density conjecture.

## Bounds for the arithmetic family

Theorem 1 gives the following strict lower bounds on the limiting inferior, under the generalized Riemann hypotheses specified there. The interval excludes every zero whose normalized ordinate γ log(p)/(2π) has absolute value at most the stated radius.

| Radius | Lower proportion |
| --- | --- |
| 1/10 | 1/40 |
| 3/20 | 1/100 |
| 1/5 | 1/400 |
| 1/4 | 1/100000 |

Theorem 2 supplies the joint moment calculation, allowing the prime to be chosen by a Frobenius condition in a varying field. Remark 4 explains why fixing the amplitude at the center loses the gain for the class of tests considered. Section 1 gives an example for the relative zeta function of a quadratic extension of the eighth cyclotomic field.

## What the statistics leave undetermined

Theorems 6 and 7 concern abstract random measures and require no hypothesis on L-functions. Theorem 6 gives a lattice example for moments of total Fourier radius below one. Theorem 7 keeps the exact symplectic marginal laws and makes every proper subfamily independent. For any fixed finite bandwidth, even the conditional factorial statistics at every order can be held fixed while making small, prescribed changes to the joint law of the first points in a bounded window, subject to the necessary marginal conditions.

Neither construction gives a counterexample to the arithmetic prediction. The full joint law remains open here.

## Verification

Run `sh verify.sh` from this directory using Python 3.10 or later and a POSIX shell. Both programs use the standard library only.

- [verify.py](verify.py) uses outward-rounded arithmetic with integer endpoints to check the four inequalities in the proof of Theorem 1. [Recorded output](certificate.txt)
- [fold.py](fold.py) checks the ordinary and reflected trace calculations for three finite cycles in Theorem 6. [Recorded output](folds.txt)

Compile [main.tex](main.tex) twice with pdfLaTeX and Latin Modern installed. The scripts do not verify the analytic proof, Theorem 7 or priority. OpenAI Codex assisted with the mathematics, code, writing and internal review. Independent human review is pending.
