# Two positivity conjectures of Chen and Wang

**Candidate proof, December 15, 2026.** [Paper](chen-wang.pdf) · [LaTeX](main.tex) with exact auxiliary verification programs. Independent mathematical review and priority checks remain outstanding.

[Xin Chen and Jane Wang, University of Minnesota summer REU report (2012), Conjectures 6.3 and 6.4, p. 11](https://www-users.cse.umn.edu/~reiner/REU/ChenWang2012.pdf#page=11) ask for coefficient positivity of

$$
P_k(q)=\frac{[k\ell]![km]![kn]!}
{[\ell]![m]![n]![\ell+m]![\ell+n]![m+n]![\ell+m+n]!^{k-3}}
$$

for $k=3,4$ respectively, with $\ell,m,n$ arbitrary nonnegative integers. The candidate proves strict increase from the constant coefficient one through the lower midpoint and symmetry, which imply both conjectures. The [Boolean ratio](../chen-wang-boolean/README.md) is the separate question following equation (8) of the report.

## Sources and derivation log

All entries below are dated December 15, 2026.

1. A search for extensions of the super Catalan numbers and Wider's height-two example in [Soundararajan, p. 5](https://arxiv.org/abs/1906.06413) led to the Chen–Wang report above. It supplies the exact statements, original polynomiality argument and small-case evidence. The report is the source for the conjecture numbering.
2. I sorted the three arguments. The numerator dominates the denominator in decreasing prefix sums. This permits pairing each negative factorial length with a smaller positive one even when positive and negative blocks alternate. The negative lengths exceed the largest parameter, allowing a direct estimate for low coefficients. For bounded degrees, clipping both smaller parameters at the start of the analytic range preserves the available denominator lengths.
3. The tilted contour uses [Qin, Sections 2–3](https://arxiv.org/abs/2611.38062). I adapted earlier project proofs and code from [F4](../wz-f4/main.tex), [partition families](../wz-partitions/main.tex), [Dixon](../wz-dixon/main.tex), [sporadics](../wz-sporadic/main.tex), [WZ B](../wz-b/main.tex), [super Narayana](../super-narayana/unimodality/main.tex) and [coefficientwise log-concavity](../super-narayana/unimodality/c2/main.tex). The manuscript identifies the shared calculations and new arguments.
4. The large-angle estimate originally failed at small tilt scales. A single charge for the signed real-axis discretization, based on the maximum net multiplicity, avoids charging every denominator prefix separately. For the complex sum I retained the exact factor relating a geometric right sum to its integral, then bounded it by a rational expression. These improvements and three-dimensional subdivision give uniform estimates down to scale 12.
5. The finite sweep passed 171,699 triples for $k=3$ and 73,149 for $k=4$. A direct series calculation passed all 166 sorted small cases with largest coordinate one through six. The full runner passed again after tightening propagation of failed frequency subdivisions. These checks cover the auxiliary claims, with the analytic reductions still requiring independent review.
6. Searches for Chen and Wang, the two numbered conjectures, Boolean factorial products, exact factorial arguments and stronger positivity results did not locate a previous proof. Priority remains uncertain. The theorem also implies two cases of [Warnaar and Zudilin, Conjecture 5](https://arxiv.org/abs/2502.03993). The unrestricted statement has a reported counterexample in [GPT 6-Astra, GPT 6.1-Sol, Levicán-Santibáñez and Yoshida, Corollary 6.1](https://projectdiderot.com/papers/ae0f59f5-0adf-4644-8fc3-9962ffac8876). [Correia, Theorem 1](https://doi.org/10.5281/zenodo.24997906) reports failures at all sufficiently large dilations for certain fixed pairs. Both reports concern other families.

## Reproduction

Run `./verify.sh` from this directory within the repository. Use Python 3.9 or newer with assertions enabled and a C++17 compiler with threads, signed and unsigned 128-bit integers and signed overflow trapping. CXX selects the compiler, and JOBS sets one through four workers for the finite sweep, default three.

- [forms.py](forms.py), [params.py](params.py) and [family.h](family.h) supply the endpoint forms and parameter boxes.
- [checks.py](checks.py) handles variance, local bounds and scalar estimates. [low.py](low.py) computes the partition sublists and tests the low coefficients.
- [moments.cpp](moments.cpp), [compact.cpp](compact.cpp) and [harmonic.cpp](harmonic.cpp) perform the directed analytic subdivisions.
- [finite.cpp](finite.cpp) handles the residual finite ranges, with [audit.py](audit.py) using the same inputs in a separate direct calculation.
- Outputs are compared to [analytic.log](analytic.log) and [finite.log](finite.log). Shared utilities are imported from the super-Narayana directories.

A separate run on December 15 reproduced all three checks. Review included the source statement, floor cases, sorted lengths and the geometric correction in the large-angle estimate. The [shared algebra audit](../contour-audit/) gives a second check of the local inequalities. The three-dimensional clipping and the arithmetic of the finite sweep still warrant external review.
