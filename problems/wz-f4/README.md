# Strict unimodality for the F4 quotient

**Candidate proof, December 15, 2026.** [Paper](wz-f4.pdf) · [LaTeX](main.tex) · [Reproduce the checks](verify.sh). Independent review is outstanding.

For nonnegative integers $m,n$, let $P(q)$ be the product of $q$-factorials of the arguments in $a$ divided by the product for $b$, where

$$
\begin{aligned}
a={}&(2m,2n,3m,3n,4n,2m+4n,4m+2n,2m+6n,4m+4n,6m+6n),\\
b={}&(m,m,n,n,n,m+n,m+2n,2m+n,m+3n,2m+3n,\\
     &\quad 3m+3n,3m+4n,3m+5n,5m+6n).
\end{aligned}
$$

The candidate proves strict increase from degree zero through $6(m^2+n^2)$, followed by the symmetric decrease. This implies positivity and the corresponding case of Warnaar and Zudilin's Conjecture 5 with the extra factor $1+q$.

## Sources and derivation log

All entries below are dated December 15, 2026.

1. [Warnaar and Zudilin, *q-rious unimodality*](https://arxiv.org/abs/2502.03993), pp. 3 and 5, supplies this root-system example and the conjecture. The same arguments appear in the [author-hosted version](https://people.smp.uq.edu.au/OleWarnaar/pubs/q-nimodality.pdf). The F4 constant term identity is background. Polynomiality is checked here by subdividing the square into cells cut by all integer levels of the linear forms.
2. I found that the signed factorial lengths can alternate several times, so a single separating endpoint fails. The cumulative multiplicity stays nonnegative. Sorting the normalized endpoints on fourteen intervals proves the pairing, the two lower ranges of multiplicity four and the thresholds for numerator lengths of multiplicity one and two.
3. I adapted [Qin's contour method](https://arxiv.org/abs/2611.38062), Sections 2–3, and the proofs and programs in [partition families](../wz-partitions/main.tex), [sporadics](../wz-sporadic/main.tex), [Dixon](../wz-dixon/main.tex), [WZ B](../wz-b/main.tex), [super Narayana](../super-narayana/unimodality/main.tex) and [log-concavity](../super-narayana/unimodality/c2/main.tex). The manuscript specifies shared passages, table routines, exact arithmetic and the new estimates.
4. Taking only an initial denominator prefix was too weak for low coefficients when one parameter is small. Keeping the extra three copies for lengths greater than four times the smaller parameter up to the larger parameter gives the strict bound through degree 2132.
5. The previous large-angle test failed near a primitive cube root even after recursing near minus one. I grouped multiples of three and applied the circle bound at the cubed argument by induction. Extending the compact range through 64 for the largest tilt scales covered the remaining angles near the positive axis.
6. The finite recurrence passed all 7259 pairs with $1\le m+n<120$. A separate direct product implementation passed all 90 pairs through $m+n=12$. During review I increased the variance tail charge to account for negative length multiplicities of two, reran the interval calculation and regenerated its log. All required bounds still pass.
7. Searches for the explicit F4 arguments, the Macdonald–Morris identity, strict unimodality and stronger positivity results did not locate a previous proof of the restricted claim. Priority remains uncertain. The general conjecture has a reported counterexample in [GPT 6-Astra, GPT 6.1-Sol, Levicán-Santibáñez and Yoshida, Corollary 6.1](https://projectdiderot.com/papers/ae0f59f5-0adf-4644-8fc3-9962ffac8876). [Correia, Theorem 1](https://doi.org/10.5281/zenodo.24997906) reports failures for all sufficiently large dilations of certain fixed pairs. These claims concern other families.

## Reproduction

Run `./verify.sh` from this directory in a checkout of the repository. It needs Python 3.9 or newer with assertions enabled, and a C++17 compiler with threads, signed and unsigned 128-bit integers and signed overflow trapping. Set CXX to choose the compiler or JOBS to select one through four finite workers, default two.

- [explore.py](explore.py), [params.py](params.py) and [family.h](family.h) supply the arguments and parameters.
- [structure.py](structure.py) checks the floors, length comparison and variance. [low.py](low.py) proves the low coefficient bounds. [checks.py](checks.py) handles scalar estimates and local enclosures.
- [moments.cpp](moments.cpp), [compact.cpp](compact.cpp) and [harmonic.cpp](harmonic.cpp) check the remaining interval bounds. They use directed integer arithmetic.
- [finite.cpp](finite.cpp) computes all remaining signs by signed modular recurrence. [audit.py](audit.py) directly multiplies the same input arguments through the full degree for the small cross-check.
- The runner compares output to [analytic.log](analytic.log) and [finite.log](finite.log). Shared utilities are imported from the super-Narayana folders.

On 2026-12-15 a separate run reproduced both transcripts and all 90 direct comparisons. The review also tightened failure propagation in the frequency test. The next review should check the arrangement of integer levels, the negative multiplicity tail factors, the two harmonic recursions and the correspondence between the manuscript and the directed integer inequalities.
