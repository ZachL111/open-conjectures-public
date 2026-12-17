# Excess five and the prime factors of odd weird squares

Zachary J. Lewis · 17 December 2026

[Preprint](five.pdf) · [LaTeX](main.tex) · [Earlier eight-prime reduction](../squares/) · [Main transcript](verify.txt)

For [Erdős problem 470(i)](https://www.erdosproblems.com/470), let excess mean the sum of all positive divisors minus twice the integer. Our candidate theorem raises the minimum number of distinct prime divisors of an odd weird number of excess five from eight to **nine**. [Adrian Tušar's earlier result](https://aixiv.online/abs/2612.03764) also gives a lower bound of ten to the 64th power, independent of the prime count.

For an odd weird square on exactly eight prime bases, the three remaining small excesses have the following restrictions.

| Excess | First prime bases | Additional necessary conditions |
|---|---|---|
| 7 | 3, 5 | The third prime is 11, 17, 19, 23 or 29 |
| 11 | 3, 5 | The third prime is 17, 19, 23 or 29 |
| 15 | 3, 7, 17, 19, 53 | The first five exponents are 10, at least 10, 2, at least 10 and at least 6, respectively. The sixth prime is between 1,777,902 and 5,338,516. The number exceeds ten to the 120th power. |

These exhaust the primitive case by the earlier reduction. The earlier exceptional nonprimitive cases are unchanged. The existence question is open.

## Reproduction

Run `sh verify.sh` from this directory on an x86-64 system with AVX-512F, a C++17 compiler supporting unsigned 128-bit integers, GMP and GMPXX development libraries and Python 3.10 or later. Leave assertions enabled, use round-to-nearest binary64 and keep fast math disabled. The full calculation includes many billions of trials and may take tens of minutes. Failures or incomplete traversals provide no certificate.

| Files | Purpose |
|---|---|
| [reduce.cpp](reduce.cpp) and [trace.txt](trace.txt) | Integer arithmetic for 7, 11 and 15. Sets aside specified six-prime ranges. The trace option prints these boxes and bypasses the final pair computation. |
| [five.cpp](five.cpp) and [verify.txt](verify.txt) | The full excess-five search and the additional searches on 7, 11 and 15. A binary64 vector filter with explicit outward margins precedes the integer tests. The two passes for 15 fix the exponent of three at eight and four respectively. |
| [roots.txt](roots.txt) | Additional bad factors. Each row lists the excess, prime, exponent and a divisor whose Jacobi symbol is checked on input. |
| [controls.cpp](controls.cpp) and [controls.txt](controls.txt) | Constructed equalities exercising the actual pair filters. |
| [height.py](height.py) and [height.txt](height.txt) | Size bound for the remaining excess-15 family using modular square roots and trial division. |

The main transcript lists node counts by number of unchosen prime bases from zero through eight. Trial counts include repeated values in different boxes and some composites. The controls test arithmetic identities. The coverage proof is in the paper. This work builds on the cited exponent searches and pair inequalities, especially [Regnier's seven-prime square calculation](https://github.com/AndrewRegnier/erdos-470/blob/main/research/erdos470/constructive/squareclosure.md). It is an AI-assisted, unrefereed preprint with shared code between runs. Independent human review, formal verification and a complete priority check remain outstanding.
