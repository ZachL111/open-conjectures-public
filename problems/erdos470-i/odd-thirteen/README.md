# Twenty-nine distinct primes for a family in Erdős 470(i)

[Paper](odd-thirteen.pdf) · [LaTeX](main.tex) · [Integer checks](check.py) · [Output](check.txt)

**15 December 2026 · Candidate partial theorem.** If an odd weird number is divisible by $1365=3\cdot5\cdot7\cdot13$ and the exponent of $13$ is odd, at least **29** distinct primes divide it. There are no upper limits on the exponents or on the primes. This improves the count of 25 for this case in the [companion draft](../structure/). The existence question remains open.

## Sources and derivation, 15 December 2026

I used [Benkoski and Erdős](https://www.renyi.hu/~p_erdos/1974-24.pdf) and [problem 470](https://www.erdosproblems.com/470) for the question, [Yu](https://doi.org/10.5281/zenodo.24701729) for the cutoff and the [companion argument](../structure/main.tex) for the starting family, the two-prime interval construction and the method of representing an excess at the last exceptional prime. I also looked at [grp06's work on the three bases](https://github.com/grp06/erdos-470/tree/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/signed) using signed sums. The present proof does not use its results.

At a first prime larger than the earlier proper-divisor total minus five, the prefix deficiency must be 42. I tried using only the spacing two of consecutive odd numbers. That fails to exclude a tail of 21 primes. Keeping the actual admissible offsets modulo 210 instead gives a strict deficit for 21 primes uniformly in the prefix. It also leaves a large margin for adding further primes.

I initially used bit vectors to look for missing small excesses at the specific prefix 1365. At 24 available primes, only one branch remained after ten primes and none after eleven. That narrow set of missing sums led to a direct proof for arbitrary eligible prefixes. Choose a multiple of the first new prime so there is room to replace one term by a later prime. The exceptional coefficient three needs a pair of replacements to avoid using coefficient two. Among thirteen choices the residuals span at least 48, whereas the central omissions span just 46. This handles the lower end of the interval without an exponent search. Finally, after 22 primes a second exceptional transition could still occur. The only pair close enough to the required ratio at the base 1365 is 1319 and 1321. Their difference two supplies exactly the missing low sums.

After deriving the argument, I repeated searches for odd weird multiples of 1365, deficiency 42, odd exponents of 13, support bounds and the prime-power cutoff. I checked [the recent index](https://aixiv.online/problems/erdos-470) and the above sources. I found no prior version of the 29-prime argument. Priority and external review remain open.

## Reproduction

~~~sh
python3 -IB check.py > actual.txt
diff -u check.txt actual.txt
pdflatex -no-shell-escape -halt-on-error -jobname=odd-thirteen main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=odd-thirteen main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=odd-thirteen main.tex
~~~

Use Python 3.9 or later. The short arithmetic tests follow the paper. The additional 3,070-prefix search uses integer bit vectors, adapting the layer approach from [the earlier checker](../structure/check.py). For each proposed next prime it fills the remaining positions up to 24 with consecutive primes and allows all exponents to tend to infinity. This is an upper bound for abundance and decreases as the proposed prime grows. Every branch must reach a failed upper bound before the prime table ends. The search also checks that all small excesses congruent to 42 modulo 84 have a sum before depth 15. The proof replaces this additional computation with the spacing argument.

For a higher prime count, a small positive deficiency could arise after 23 new primes with two further primes available. A next step is to study that transition, where an unusually large final pair could leave gaps.
