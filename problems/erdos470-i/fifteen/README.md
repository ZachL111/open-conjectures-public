# Excess fifteen and the prime factors of odd weird numbers

[Paper](fifteen.pdf) · [LaTeX](main.tex) · [Direct searches](scan.tex) · [Long intervals](near.tex) · [Lean](lean/)

**Proposed theorem.** If an odd weird number has excess fifteen, it has at least nine distinct prime factors. In particular, every odd weird square on at most eight primes is divisible by fifteen. Primitive eight-prime squares can have only excess seven or eleven. This leaves the existence problem open.

The starting row and the other exclusions are from [the eight-prime reduction](../squares/) and [the excess-five paper](../five/). This computation starts at equation (1) in the new paper. It does not replay those prerequisites. All three LaTeX files in this directory are needed to rebuild the PDF.

## Reproduction

Use 64-bit Linux, a C++17 compiler with OpenMP and unsigned 128-bit integers, the GMP C++ development package and a processor with AVX-512F. The recorded run used GCC, IEEE binary64 in round-to-nearest mode, no fast math and no fused contraction. Keep assertions enabled. From this directory run

~~~sh
OMP_NUM_THREADS=5 sh verify.sh
~~~

The script creates a temporary build, runs the planted controls and compares the direct and long searches to the four stored transcripts. The long search uses five processes regardless of the OpenMP setting. The direct sieve stores about 636 MB of primes plus an odd-composite bit vector during construction. Allow several minutes on a multicore machine. A resource failure, an assertion failure or a partial transcript cannot certify the exclusion.

| Files | What to check |
|---|---|
| [far.cpp](far.cpp) and [far.txt](far.txt) | All twelve exponent classes for sixth prime above 1,783,500. The two arguments are the first and last class, inclusive. |
| [middle.cpp](middle.cpp) and [middle.txt](middle.txt) | The lower range with upper endpoint below twenty billion. The remaining 328 cases are counted by class. |
| [near.cpp](near.cpp), [exclusions.txt](exclusions.txt) and [near.txt](near.txt) | Independent enumeration of the remaining cases, local witnesses, 324 retained branches and 1,603 refined cases. Run [verify_near.sh](verify_near.sh) separately to check this portion. |
| [controls.cpp](controls.cpp), [near_controls.cpp](near_controls.cpp) and [near_controls.txt](near_controls.txt) | Artificial algebraic solutions exercise the search filters. In the direct tests the two scales recover 1,728 and 1,920 cases. The long-search tests recover all 324 inputs. |

The inputs used in the positive controls need not be divisor sums of actual prefixes. They test whether branches containing known equalities survive. For the exact divisibility tests GMP may admit a composite as a possible prime. Only a definite composite result permits rejection on primality grounds.

The [Lean project](lean/) proves two integer implications in the direct search. The analytic reductions, floating-point bounds, prime enumeration, near-pole search and computations still require independent review. This is an AI-assisted unrefereed preprint.
