# Three prime factors above 31 in an odd weird number

[Preprint](boundary.pdf) · [Source](main.tex) · [Code](boundary.cpp) · [Expected transcript](verify.txt) · [Lean](lean/)

Any odd weird number must have at least three distinct prime factors greater than 31. The three largest, in descending order, must therefore be at least **101, 67 and 37**. This applies to squares and nonsquares, with no restriction on exponents, total size, or abundance. It does not settle [the existence question](https://www.erdosproblems.com/470).

## Starting point

The proof uses Theorems 1 and 5 in [version 2 of the three-prime paper](../largest/). The earlier search and interval certificates leave two possible lists when the third largest prime equals 31. The current verifier starts from those lists. To verify the input as well, follow the earlier paper's instructions first.

The small-prime product is denoted by $b$, the two larger primes by $q<r$. Both exponents are unrestricted. For final exponent one the integer tested is $r+1$. For higher exponents the integer is $r$. A lower bound on the deficiency of $bq^a$ keeps the small-deficiency option from being lost in this test.

## Reproduction

Run `sh verify.sh` with 64-bit Linux, GMP and its C++ headers, and a C++17 compiler supporting unsigned 128-bit integers. Assertions must stay enabled. No floating-point optimizations or special vector instructions are needed. The script first exercises 11,520 synthetic positive intervals, then checks the two candidate lists at two choices of precision. Allow several minutes and about 300 MB of memory.

- The first argument to `boundary` selects list A (0), B (1) or both (2).
- The second is the reciprocal of the largest allowed interval width before enumerating $q$. The two recorded values are 50,000 and 180,000.
- The [controls](controls.cpp) use exact rational inputs with the divisor sum treated as an independent variable. They test the integer filter in isolation.
- Both runs must complete and agree with their respective transcript entries. Different precision settings give different numbers of branches. Resource exhaustion or a failed assertion cannot certify an exclusion.

All index and exponent calculations use GMP or bounded integers. The [Lean development](lean/) checks the gap and integer acceptance steps. The original reduction, the enumeration and the correspondence between the program and the written proof still require independent review. This AI-assisted preprint is unrefereed.
