# Erdős 470(i) · Odd weird numbers

**Research guide · 17 December 2026 · Zachary J. Lewis**

[Part I](https://www.erdosproblems.com/470) asks whether any odd weird number exists. This collection gives necessary conditions and several equations whose solutions would settle existence. It supplies neither an odd example nor a general exclusion. The preprints are AI-assisted and unrefereed. Each directory includes the source, verification instructions and limits of the checks.

Write $\sigma(n)$ for the sum of all positive divisors and $E(n)=\sigma(n)-2n$. An abundant integer has $E(n)>0$. It is weird when no subset of the distinct proper positive divisors sums to $n$. Complementing a subset shows that the missing target can equivalently be taken to be $E(n)$. Any representation of a divisor by its proper divisors scales to its multiples. A least nondeficient divisor of a weird number is therefore weird, with every proper divisor deficient.

## Results that apply without a size limit

| Question | Proposed result | Paper and verification |
|---|---|---|
| How large can the excess be? | $0<E(n)/n<19902/4998799<0.004$ for every odd weird number. | [Prime pairs](packing/), improving the [one percent bound](abundancy/) |
| How large must the three largest distinct primes be? | In decreasing order, at least 101, 67 and 31. If the third is 31 there are only two possible lists through 31. | [Three largest prime factors, version 2](largest/) |
| What if the number is squarefree? | At least eleven distinct primes, or at least seventeen if 3 is absent. | [Squarefree case](squarefree/) |
| Can a new prime power keep changing weirdness? | For $c>0$ and prime $q\nmid c$, the answer for $cq^a$ is constant once $a\ge\lfloor(\sigma(c)-1)/(q-1)\rfloor$. | [Stabilization](carries/) · [Lean theorem](carries/lean/) |
| What if the least prime $P$ grows? | $\log(n/E)\ge(2^{0.5606}-o(1))P^2$ as $P\to\infty$. The coefficient is about 1.47488. | [Asymptotic bound](pressure/) and [shifted-prime certificate](shift/) |
| How frequent can small excess be? | For every fixed $K$, the sum of $1/\sqrt n$ over weird numbers with $E(n)\le (\log n)^K$ converges. | [Counting theorem](balancing/) |

## Ways to search for an example

**Excess two.** Any odd solution of $\sigma(n)=2n+2$ is weird. The only odd positive divisor below 2 is 1, which may be used only once. Such a solution would have at least twelve prime factors counted with multiplicity and its third largest distinct prime would be at least 37. The [multiplicity bounds](multiplicity/) also treat deficiency two. See the [earlier distinct-prime restrictions](bridges/).

**Eight-prime squares.** Every odd weird square on at most eight distinct primes must be divisible by 15. For a primitive example with exactly eight primes the [four-row reduction](squares/), [excess-five exclusion](five/) and [excess-fifteen exclusion](fifteen/) leave two rows. The exclusions have no bound on the size of the integer. All exponents in the table are even and positive.

| Excess | Initial primes | Possible third primes |
|---|---|---|
| 7 | 3, 5 | 11, 17, 19, 23 or 29 |
| 11 | 3, 5 | 17, 19, 23 or 29 |

For a number with exactly eight prime factors counted without multiplicity, either row together with its stated excess suffices. At excess 7 the only available proper divisors up to 7 are 1, 3 and 5. At excess 11 the list is 1, 3, 5 and 9. Neither list pays the excess.

**Almost-perfect bases.** If $\sigma(m)=2m-1$, a [prime-pair test](windows/) gives sufficient conditions for $mpq$ to be primitive weird. For all but $O_\varepsilon(X^{0.13+\varepsilon})$ square parameters $m\in[X,2X)$, the number of pairs passing the test has order $X/\log X$. The estimate counts all square parameters. Whether any odd almost-perfect $m>1$ exists and passes the test remains unknown.

**Third largest prime 31.** The [boundary theorem](largest/) gives two possible sets of small primes. If the least prime is 5, the excess must be 10. A solution of that equation on the indicated support would be weird because the only divisors at most 10 are 1, 5 and 7. If the least prime is 3, a minimal example has excess 6 or 18 or a deficiency between 1 and 10 after the full power of the largest prime is removed. For the excess equations, the only available divisors through 18 lie in $\{1,3,9,11,13\}$. None of their subset sums is 6 or 18. The deficiency alternative alone is insufficient.

## How to check the arguments

The [repository verification guide](../../VERIFICATION.md) distinguishes six Lean projects here. The [stabilization theorem](carries/lean/) is formalized in full. The [interval](largest/lean/), [pairing](packing/lean/), [square](squares/lean/), [last prime](fifteen/lean/) and [prime costs](pressure/lean/) projects cover specific steps. The unrestricted index estimate uses [grp06's arguments and code](https://github.com/grp06/erdos-470/tree/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound). The large square computation uses an AVX-512F filter with explicit rounding margins and integer checks.

Earlier methods in this collection include the [six-prime](arithmetic/) and [seven-prime](arithmetic/seven/) searches, [divisor cutoffs](columns/), [common divisors](structure/gcd/), [new primes](structure/three/), [offsets](structure/cluster/), [least-prime bounds](rough/) and special multiples [of three starting numbers](structure/), [with ten or more primes](structure/nine/) and [with an odd exponent at 13](odd-thirteen/).

For prior work, [Andrew Regnier's repository](https://github.com/AndrewRegnier/erdos-470/tree/7580fedcdc31c770290b30ea3fc725aba17452ee) already reported a seven-prime exclusion before our first public papers on that question. [Adrian Tušar's preprint](https://aixiv.online/abs/2612.03764) gives the earlier eight-prime minimum for excess five. The individual bibliographies describe the comparisons. No priority claim is made.
