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

## Three ways to search for an example

**Excess two.** Any odd solution of $\sigma(n)=2n+2$ is weird. The only odd positive divisor below 2 is 1, which may be used only once. Such a solution would have at least twelve prime factors counted with multiplicity and its third largest distinct prime would be at least 37. The [multiplicity bounds](multiplicity/) also treat deficiency two. See the [earlier distinct-prime restrictions](bridges/).

**Eight-prime squares.** For a primitive odd weird square, no proper divisor is weird. On exactly eight primes the [four-row reduction](squares/) and the [excess-five exclusion](five/) leave the following necessary conditions. In this table primes are in increasing order. All exponents are positive and even.

| Excess | Initial primes | Further restrictions |
|---|---|---|
| 7 | 3, 5 | The third is 11, 17, 19, 23 or 29. |
| 11 | 3, 5 | The third is 17, 19, 23 or 29. |
| 15 | 3, 7, 17, 19, 53 | The first five exponents are 10, at least 10, 2, at least 10 and at least 6. The sixth prime lies in $[1777902,5338516]$ and $n>10^{120}$. |

For excess 15, a further exact test is available. Put $m$ equal to the product of the first five complete powers and write $n=mx^2$. Multiplicativity forces $2mx^2\equiv-15\pmod{\sigma(m)}$. If the sixth prime is $q$ and $q^b$ is its exact power in $x$, the modulus strengthens to $\sigma(m)\sigma(q^{2b})$. The [height verifier](five/height.py) uses these conditions. The bound on $n$ is specific to this row.

**Third largest prime 31.** The [boundary theorem](largest/) gives two possible sets of small primes. If the least prime is 5, the excess must be 10. A solution of that equation on the indicated support would be weird because the only divisors at most 10 are 1, 5 and 7. If the least prime is 3, a minimal example has excess 6 or 18 or a deficiency between 1 and 10 after the full power of the largest prime is removed. For the excess equations, the only available divisors through 18 lie in $\{1,3,9,11,13\}$. None of their subset sums is 6 or 18. The deficiency alternative alone is insufficient.

## How to check the arguments

The [repository verification guide](../../VERIFICATION.md) distinguishes four Lean projects. The [stabilization theorem](carries/lean/) is formalized in full. The [interval](largest/lean/), [pairing](packing/lean/) and [square](squares/lean/) projects cover specific steps. The unrestricted index estimate uses [grp06's arguments and code](https://github.com/grp06/erdos-470/tree/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound). The large square computation uses an AVX-512F filter with explicit rounding margins and integer checks.

Earlier methods in this collection include the [six-prime](arithmetic/) and [seven-prime](arithmetic/seven/) searches, [divisor cutoffs](columns/), [common divisors](structure/gcd/), [new primes](structure/three/), [offsets](structure/cluster/), [least-prime bounds](rough/) and special multiples [of three starting numbers](structure/), [with ten or more primes](structure/nine/) and [with an odd exponent at 13](odd-thirteen/).

For prior work, [Andrew Regnier's repository](https://github.com/AndrewRegnier/erdos-470/tree/7580fedcdc31c770290b30ea3fc725aba17452ee) already reported a seven-prime exclusion before our first public papers on that question. [Adrian Tušar's preprint](https://aixiv.online/abs/2612.03764) gives the earlier eight-prime minimum for excess five. The individual bibliographies describe the comparisons. No priority claim is made.
