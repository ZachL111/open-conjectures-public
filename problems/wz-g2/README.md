# Strict increases in the G₂ constant term polynomial

**[Paper](wz-g2.pdf)** · [LaTeX](main.tex) · [Reproduce all checks](verify.sh)

2026-12-15. **Candidate solution of the positivity problem for $A_q(m,n)$** in [Warnaar and Zudilin, *q-rious and q-riouser*, p. 3](https://people.smp.uq.edu.au/OleWarnaar/pubs/qriouser.pdf#page=3). Let $m,n$ be nonnegative integers. Using ordinary $q$-factorials, put

$$
P(q)=\frac{[3m+3n]![3n]![2m]![2n]!}{[2m+3n]![m+2n]![m+n]![m]![n]!^2}.
$$

The proposed proof gives strictly positive coefficients and strict increase through degree $\lfloor3(m^2+n^2)/2\rfloor$ except at the following three ties. The table lists the degree of the later coefficient.

| $m$ | $n$ | Degree |
|---:|---:|---:|
| 1 | 1 | 2 |
| 1 | 1 | 3 |
| 3 | 1 | 15 |

Thus the factor $1+q$ in [Warnaar–Zudilin, *q-rious unimodality*, Conjecture 5](https://arxiv.org/pdf/2502.03993v2#page=3) gives a polynomial with a single possible tie on that half, at $(1,1,3)$. Simultaneous dilation by any integer at least two removes all three exceptions even without the factor.

## Reproduction

Run `./verify.sh` here with assertions enabled in Python 3.9 or newer, and a C++17 compiler supporting signed and unsigned 128-bit integers and overflow trapping. The optional variables `CXX` and `JOBS` select the compiler and one to six workers. The script works in a temporary directory and checks the saved transcripts.

| Scope | Method and output |
|---|---|
| $1\le m+n<240$ | [First differences by division of series](finite.cpp), [28,919 pairs](finite.log) |
| $m+n\ge240$ | [Low indices and local bounds](checks.py), [variance](variance.cpp), [intermediate angles](compact.cpp), [harmonic sums](harmonic.cpp), [transcript](analytic.log) |
| Separate diagnostics | [665 direct products](small.py), [55 Laurent expansions](constant_term.py), [transcript](direct.log) |

The infinite range depends on the analytic argument in the paper. Execution of the programs alone does not verify that argument. No independent review or complete formalization is claimed.

## Sources and development on 2026-12-15

1. Askey's Advanced Problem 6514, *American Mathematical Monthly* 93 (1986), pp. 304–305, concerns the integer specialization. Warnaar and Zudilin give the polynomial question and the Macdonald–Morris constant term identity on p. 3 of their [note](https://people.smp.uq.edu.au/OleWarnaar/pubs/qriouser.pdf#page=3), citing Habsieger, Zeilberger and Cherednik. The identity gives polynomiality and a uniform bound for the finite computation. A direct Laurent expansion independently checks the orientation and parameters in (2).
2. [Qin, §§2–3](https://arxiv.org/abs/2611.38062) supplies the half-integer contour and maximum principle. The writing and programs share local estimates, rounding arguments and test routines with our [super Narayana](../super-narayana/unimodality/), [log-concavity](../super-narayana/unimodality/c2/), [two-parameter](../wz-b/), [sporadic](../wz-sporadic/) and [Dixon](../wz-dixon/) drafts. Sections 2, 5–7 and 9 give the dependencies. No conclusion from those papers is assumed.
3. The signed multiplicity can change sign more than once. Factoring off the first quotient in (3) gives a pairing that works even on the axes. For larger angles the signed intervals give a tighter estimate. The resulting comparison works on two independent positive parameters. Near the edge of the strip the crucial test subtracts the variance cost for the same parameter box, avoiding a loss from taking its global maximum separately.
4. Checks before and after the argument covered “Askey”, “Advanced Problem 6514”, “G2”, “Macdonald Morris”, “q-rious and q-riouser”, “factorial ratios”, “Warnaar”, “Zudilin”, “Qin”, “unimodality” and “positivity”, including equivalent constant-term and dilation statements, related preprints and reports on Diderot and Zenodo. We found no prior proof or erratum settling this family. Priority remains uncertain.

A later scope check on 2026-12-15 located [A q-rious counterexample, Corollary 6.1](https://projectdiderot.com/papers/ae0f59f5-0adf-4644-8fc3-9962ffac8876) and [Correia, Theorem 1](https://doi.org/10.5281/zenodo.24997906). The preprints report counterexamples to the unrestricted conjecture and to eventual positivity and unimodality under dilation. We checked their statements in the papers. Their proofs have not been independently verified here. The positive claim in this folder is confined to the stated family.

## Phase correction on 2026-12-15

The original phase test in the shared program used an unscaled length as an index on its grid. This made the phase upper bound $1.30$ through $t=5.25$ invalid. The revised paper uses $3.40$, which preserves the cost bound $.04$. See the [correction record](../../VERIFICATION.md#3-fourier-phase-verification) and [regression test](../super-narayana/unimodality/test_phase.py).
