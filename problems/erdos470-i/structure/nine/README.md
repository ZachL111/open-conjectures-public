# Ten distinct primes in three families

**Candidate result, 15 December 2026.** An odd weird number divisible by 315, 1155 or 1365 must have at least ten distinct prime factors. All exponents are unrestricted. This leaves [Erdős 470(i)](https://www.erdosproblems.com/470) open.

[Paper](nine.pdf) · [LaTeX](main.tex)

This extends the [nine-prime companion](../main.tex). Run `bash verify.sh` here with Python 3.9 or later. The shell script repeats the companion calculation and compares each of three transcripts. Keep assertions enabled. The checker uses the standard library and integer arithmetic. A transcript match only checks reproducibility. The proof, implementation and coverage still need independent review.

## Research record for 15 December 2026

- The prime-power cutoff in Yu’s [first](https://doi.org/10.5281/zenodo.24701743) and [second](https://doi.org/10.5281/zenodo.24701729) notes motivates testing the deficient prefixes at which a larger prime can occur. [Amato et al., §5](https://www.sci.unich.it/~amato/papers/matparma16.pdf) already identify 815634435 as a possible starting number. The new small-deficiency search isolates it here, and the remaining primes would have to lie in an interval containing only one prime.
- The companion interval construction did not apply to the larger second primes now allowed. Dividing by the smaller prime while varying the coefficient of the larger gives 28 distinct quotients and 28 distinct residues. The three coordinates each lose at most nine choices. A direct check of the short initial segment permits the smaller interval threshold 12h.
- The [grp06 search for excess 630](https://github.com/grp06/erdos-470/tree/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/excess630) supplied the idea of filtering the last prime power by two simultaneous bounds. Its result is stronger for that specific equation. The present code derives exact bounds for each missing excess and skips exponent ranges by divisibility. Searches for the three bases and bounds on numbers of distinct prime factors found no identical theorem. Priority remains uncertain.

## Next action

Handle the exceptional deficiency-six prefix with four primes remaining. Its first prime can exceed the usual cutoff, so the short interval argument used for three remaining primes no longer suffices.
