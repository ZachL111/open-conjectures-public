# Source and referee audit

**Question.** Guo, Jouhet and Zeng, Acta Arith. 127 (2007), [arXiv:math/0511635](https://arxiv.org/pdf/math/0511635#page=13), Conjecture 5.4. The four arXiv versions agree on the statement and on the digit rules; in versions 1 and 2 the conjecture is numbered 4.2. The journal text was not opened.

## Priority

Searches on 16 December 2026, before and after the proofs, through the works citing the source in Semantic Scholar, OpenAlex and zbMATH. No treatment of the first or second equality was found. The third equality follows in a few lines from a theorem of Cao and Pan (2010), and the paper says so.

## Round one, 16 December 2026

The three drafts of 15 December were re-derived, corrected and merged. Two referees then worked separately from frozen copies and wrote their own programs from the source. One copy contained a deliberately false step, without either referee being told: the block decomposition was stated for all primes instead of odd primes, with a false reason in the proof. That referee found both sentences and gave the failing example at 2.

| Item | Referee A | Referee B |
|---|---|---|
| Fidelity to the source | Stands | Stands |
| Refutation at 74 | Stands | Stands, found again before reading |
| Digit factorization, periodicity | Stand | Stand |
| Prime 73 and minimality | Stand, minimality confirmed by a different search | Stand, all 1,752 classes recomputed for all 146 digit pairs |
| Block decomposition and runs | Stand for odd primes | Stand |
| Power of three, all tables | Stand | Stand |
| Lean file | Stands | Stands |
| Programs | Reproduce | Reproduce |

Referee B computed the infinite gcds exactly for n up to 150 and the corrected product for all n below 400. Neither report asks for a change to the mathematics of the real text. Their suggestions on wording were taken up, and the exact gcd for n below 400 was added to `verify.py`.

## Round two, 16 December 2026

After round one a new part was added to the second theorem: the corrected divisor can be exceeded by any power of 7 and of 13. A third referee gave most effort to it. The referee re-derived the words of four digits, the reduction to two sums for each class of exponents and the grouping of compositions by joins, recomputed all 132 sums with separate code, and tested the combination argument by direct summation modulo powers of p in about 1,950 cases with n up to 2·10^8. The full construction, with 24 digits in base 7, is too large for direct summation and rests on the proof. The referee also computed that no n below 10^6 exceeds the corrected divisor, which the paper does not use. The rest of the paper was checked again at normal depth, including the prime 73 by a different computation.

No mathematical error was found. One repair was required and made: the chain formula is a special case of a theorem of the source, and the paper now says so in the introduction and in the section on the method.

A fourth reader confirmed the changes after that report, the abstract, the README and this file against the theorems, and rebuilt the PDF and all transcripts from a clean copy. Two last corrections came from this reading: the credited theorem of the source starts at s = 3, and two section labels of `verify.py` named the wrong theorem.

## What is checked by machine

[Lean](lean/README.md) proves the negation of the second equality, by n = 74, with no axioms beyond `propext`, `Classical.choice` and `Quot.sound`. Everything else is proved in the paper, with finite checks by two separate programs. No human referee has read the paper.

## Version 3 verification, 17 December 2026

In version 2 the finite gcd check below 400 was in the first program only. The second computed a minimum at 73 without counting all witnesses. The revised second program uses even Pascal rows and symmetric pairs for both gcds. At n = 43 the first progression needs the sixth term, as its gcd falls from 15 to 3. For the 73 search the program considers both possible incoming carries for each digit and caches the number and least value of all completions. It finds no shorter witness and 3648 of length seven, with minimum 164157502843. The zero sets of the seven local factors cover the exponent classes collectively. For s = 4 only the fourth factor vanishes.
