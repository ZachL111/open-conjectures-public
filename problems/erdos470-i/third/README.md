# The third prime of an odd weird square on at most eight bases

[Preprint](third.pdf) · [LaTeX](main.tex) · [Search](third.cpp) · [Lean](lean/) · [Fourth-prime checks](fourth.py)

**Proposed theorem.** An odd weird square with at most eight distinct prime factors must start with 3, 5 and one of 11, 17, 19. At excess eleven its third prime must be 17 or 19. The search excludes 23 and 29 as the third prime at eight bases. It also excludes every choice at least 23 at seven bases. The exponent of 3 is either 2 or at least 12. It equals 2 exactly when the third prime is 11. At excess eleven it is at least 16. The exponent ranges are unbounded.

The starting cases depend on [the reduction to four excesses](../squares/), [the exclusion for excess five](../five/) and [the exclusion for excess fifteen](../fifteen/). The final corollary also uses the [height and seven-prime results](../height/). These calculations are separate. This result does not settle the existence of odd weird numbers.

## Reproduction

Use 64-bit Linux with AVX-512F, an LP64 C++17 compiler with OpenMP and unsigned 128-bit integers, GMP including its C++ headers and Python 3.8 or later. The reference compiler was GCC. Keep assertions enabled, use binary64 round-to-nearest, disable contraction and avoid fast math. The large scans can take tens of minutes on a multicore machine.

~~~sh
OMP_NUM_THREADS=6 sh verify.sh
~~~

The [script](verify.sh) compiles in a temporary directory, runs the two versions of the planted tests and compares every search with the transcripts below. The seven-base compilation selects every third prime from 23 upwards. The main eight-base builds handle fixed third primes. The two additional builds with `-DSQUARE3` start with 3 squared and check 17 and 19 together. They identify the two ranges treated separately in the proof of Theorem 4. Each input has two lines of node counts. The first covers the tree and intervals ending at or below 200,000,000. The second is cumulative after all larger intervals have also been checked. Only the completed run certifies coverage.

| Bases | Third prime | Excess | Compiler option | Transcript |
|---|---|---|---|---|
| 7 | ≥23 | 7 and 11 | `-DSEVEN` | [seven.txt](seven.txt) |
| 8 | 29 | 7 | Default | [eight7.txt](eight7.txt) |
| 8 | 29 | 11 | Default | [eight11.txt](eight11.txt) |
| 8 | 23 | 7 | `-DPRIME23` | [three23seven.txt](three23seven.txt) |
| 8 | 23 | 11 | `-DWHEEL23` | [three23eleven.txt](three23eleven.txt) |
| 7 | 17, 19 | 7 and 11 | `-DSQUARE3 -DSEVEN` | [sqseven.txt](sqseven.txt) |
| 8 | 17, 19 | 7 and 11 | `-DSQUARE3` | [sqeight.txt](sqeight.txt) |

The build with `-DFINAL3` starts from the two retained five-base ranges at excess eleven. Its [transcript](final3.txt) excludes all branches except a specified sixth prime in one range. The separate [sum and product search](near11.cpp) checks that prime with no exponent cutoff. See its [transcript](near11.txt), [controls](near11_controls.cpp) and [control output](near11_controls.txt). The method and numerical enclosure proof come from [Section 4 of the excess-fifteen paper](../fifteen/near.tex).

The `nodes` fields are indexed from zero by the number of primes still missing. The `max_upper` field gives a bound on the penultimate prime. The `exact` field counts calls to the exact search after the two filters, and `terminal` counts narrow last-prime intervals. The optimized builds at excess eleven use a residue table for the last prime and cap the first phase at four threads. All builds run the segmented phase with the configured OpenMP thread count.

- [roots.txt](roots.txt) supplies local Jacobi witnesses inherited from the earlier searches. Only lines matching the current excess are used. Every used witness is checked.
- [planted.cpp](planted.cpp) supplies artificial exact solutions for both filters and the final recursion. Each build must reproduce [planted.txt](planted.txt). These tests do not exercise the initial choice of powers, and the synthetic inputs need not come from an integer prefix.
- [fourth.py](fourth.py) checks all omitted exponents below 40 with the help of [local.txt](local.txt), then verifies the fourth-prime bounds by rational arithmetic. Its [output](fourth.txt) gives the minimum of each open range, with the fixed and open exponents distinguished in the paper.
- [The Lean companion](lean/) checks the exact last-prime gap and an implication for the rounded integer test. The case reductions, floating-point bounds, prime enumeration and runs themselves remain outside Lean.

A failed assertion, a resource error or an incomplete traversal gives no certificate. This is an AI-assisted, unrefereed preprint.
