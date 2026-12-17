# A size bound for odd weird squares on eight primes

[Preprint](ninety.pdf) · [LaTeX](main.tex) · [Verifier](verify.sh) · [Reference output](verify.txt)

**Proposed theorem.** Every odd weird square on at most eight distinct prime factors exceeds $10^{90}$. This is a necessary condition. The existence question in [Erdős 470(i)](https://www.erdosproblems.com/470) remains open.

The [earlier height paper](../height/) proves the statement for excess seven and reduces the other possibilities to excess eleven on exactly eight primes. The [third-prime paper](../third/) forces the third prime to be 17 or 19 at excess eleven and the exponent of 3 to be at least sixteen. Those two results and their prerequisites are used as inputs. This directory checks the remaining excess-eleven case up to the stated bound.

## Reproduction

Use 64-bit Linux with AVX-512F, GNU C++17, OpenMP, GMP with its C++ interface, support for unsigned 128-bit arithmetic and undefined-behavior sanitizer, plus Python 3.9 or later. Keep assertions enabled. Use strict binary64 arithmetic with round-to-nearest and contraction disabled. Several GB of RAM and several minutes of CPU time are needed.

~~~sh
OMP_NUM_THREADS=4 sh verify.sh
~~~

The wrapper builds temporary executables, checks the control output and compares the calculation with the transcript. The three groups are consecutive parts of one output file. Changing the thread count can change the order of the six divisibility records, which are sorted within each group before comparison. All three groups and the audit must finish. Any unresolved record, assertion failure or incomplete run invalidates the check.

## What to check

- [pairs.cpp](pairs.cpp) adapts the bounded search in the height paper. The initial lower bound for the exponent of 3 and the allowed third primes have changed. [roots.txt](roots.txt) supplies local exclusions checked on input.
- [progression.cpp](progression.cpp) uses [cert.txt](cert.txt) and [moduli.txt](moduli.txt) to verify prime divisors of the five-power sums and enumerate possible square roots. For short lists it uses product and remainder trees. For long lists it tests progressions of lifts for each possible sixth prime. Each of the six final divisibility records needs an additional exclusion.
- [audit.py](audit.py) independently reconstructs the 427,768 complete five-power records, checks the group boundaries and proves that each of the six records has a divisor smaller than the proposed least remaining prime. The printed divisibility records alone are insufficient.
- [positive.py](positive.py) and [control.hpp](control.hpp) exercise the progression arithmetic on synthetic data under the undefined-behavior sanitizer. The [expected output](positive.txt) includes 233 planted hits, 114 clipped cases and 312 direct comparisons.

This AI-assisted preprint is unrefereed. No complete formal verification is claimed. The study uses established reductions and shares code with the earlier papers in this directory tree.
