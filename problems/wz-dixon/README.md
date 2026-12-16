# Unimodality of the Dixon quotient

**Candidate proof, December 15, 2026.** Let $l\ge m\ge n\ge0$. The symmetric polynomial

$$P(l,m,n;q)=\frac{[l+m+n]![2l]![2m]![2n]!}{[l]![m]![n]![l+m]![m+n]![n+l]!}$$

has unimodal coefficients. For $n>0$, its first differences through the lower midpoint are strictly positive except for a zero at $(l,m,n,t)=(3,1,1,5)$. This strengthens the corresponding instance of Warnaar and Zudilin's Conjecture 5, which includes a multiplier $1+q$.

[Paper](wz-dixon.pdf) · [LaTeX](main.tex) · [Analytic checks](analytic.log) · [Finite sweep](strict.log)

The paper also gives the boundary ties for $n=0$. These follow from earlier Gaussian polynomial results of [Pak and Panova, Theorem 1](https://math.ucla.edu/~pak/papers/StrictCR.pdf) and [Cheng and coauthors, Theorem 4.1](https://arxiv.org/pdf/1601.03465#page=18). Corollary 2 deduces the square cases directly and the small-case check tests the complete tie list.

The proof uses exact integer certificates, with the reductions and the analysis written in mathematical prose. Independent review remains outstanding.

## Reproduction

Run the following command from this directory with Python 3.9 or newer and a C++17 compiler providing 128-bit integers and signed overflow trapping.

~~~sh
./verify.sh
~~~

Keep assertions enabled. Set CXX for the compiler or JOBS for the number of finite-sweep workers, from 1 through 6. The default is 3. The finite sweep is the slow step, taking several minutes. The runner builds in a temporary directory and checks the outputs against the two logs.

## Research record

### December 15, 2026

- [Warnaar and Zudilin, arXiv:2502.03993v2, pp. 4–5](https://arxiv.org/pdf/2502.03993) give the exact quotient after formula (8). They cite Andrews's q-Dixon summation, which establishes polynomiality, and discuss the computational evidence for unimodality. I searched for q-Dixon unimodality, q-factorial ratios, alternating sums of three Gaussian coefficients, q-super Catalan positivity, and the authors’ conjecture. I did not locate a previous proof of the stated theorem. Priority is uncertain.
- With the parameters sorted, all positive signed length multiplicities are below or at $l$, and all negative ones above $l$. The positive multiplicity at length one is two for $n>0$. These facts permit direct strict inequalities for the first 2,057 indices at large $l$, and a positive second logarithmic derivative before proving coefficient positivity.
- I first tried expansion through super Narayana numbers. The residual terms included a quotient by a central Gaussian coefficient. Numerical tests were promising but no proof of positivity for those terms emerged.
- The useful factorization is $P=T(m,n)V$, with $T$ the q-super Catalan polynomial. Its positivity follows from [Warnaar and Zudilin, Proposition 2](https://arxiv.org/abs/1003.1999). The remaining product $V$ has denominator lengths $1,\ldots,l$ and numerator lengths at least $l+j$ in position $j$. It need not even be polynomial. At $(4,2,2)$ it has a negative cyclotomic valuation of order 3. The proof uses only the real product and its modulus off the positive axis.
- I replaced the log modulus contributions of the shifted numerator lengths by a decreasing upper envelope and bounded the harmonic expansion by combining the two numerator intervals. These two steps remove both smaller parameters from the angle estimates. A direct approach using the variance bound at the outside of a sector of width 1 loses too much near the boundary at $s=2$. Using width $0.65$ and separate compact bounds recovers an explicit exponential margin.
- The finite sweep uses a first-difference recurrence in the last parameter, with sign detection justified by the alternating Dixon identity. The weak sweep was followed by a strict sweep, including the equality test. A separate direct computation compared factorial products with q-Dixon sums through $l=9$.
- A second pass checked that the cutoff in (6) multiplies the upper endpoints in units of $10^{-5}$ and $10^{-3}$, that $x=.65$ implies $M\ge307$, and that the contour exponent there exceeds $.141l$ after the variance loss. Signed differences in the previous lower half have already passed the sign test before zero extension. I reran the entire sweep with integer overflow trapping enabled and audited all 220 small triples again after adding the boundary cases. Independent review of the estimates remains desirable.

A later scope check on 2026-12-15 located [A q-rious counterexample, Corollary 6.1](https://projectdiderot.com/papers/ae0f59f5-0adf-4644-8fc3-9962ffac8876) and [Correia, Theorem 1](https://doi.org/10.5281/zenodo.24997906). The preprints report counterexamples to the unrestricted conjecture and to eventual positivity and unimodality under dilation. We checked their statements in the papers. Their proofs have not been independently verified here. The positive claim in this folder is confined to the stated family.

## Code and mathematical sources

- [Qin, §§2–3](https://arxiv.org/abs/2611.38062) motivates the half-integer tilt and the maximum principle. The local analysis in the manuscript adapts [our super Narayana draft](../super-narayana/unimodality/main.tex), including its exact routines for local Taylor bounds, variance and scalar comparisons. [checks.py](checks.py) calls those routines and verifies the additional inequalities.
- [compact.cpp](compact.cpp) uses the integer function tables from [c2/large/compact.cpp](../super-narayana/unimodality/c2/large/compact.cpp). [harmonic.cpp](harmonic.cpp) adapts the arc routines used in [the family B project](../wz-b/harmonic_b.cpp).
- [finite.cpp](finite.cpp) uses the modular carry method of [the family B sweep](../wz-b/finite.cpp) for a new recurrence. [audit.py](audit.py) computes the alternating Dixon sum directly by Gaussian Pascal recursion and uses [explore.py](explore.py) for factorial length profiles.

## Phase correction on 2026-12-15

The original phase test in the shared program used an unscaled length as an index on its grid. This made the phase upper bound $4.05$ through $t=6$ invalid. The revised paper uses $27$, which preserves the cost bound $.01$. See the [correction record](../../VERIFICATION.md#3-fourier-phase-verification) and [regression test](../super-narayana/unimodality/test_phase.py).
