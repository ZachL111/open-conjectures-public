# Erdős 470(i) · Odd weird numbers

**Research guide · 17 December 2026 · Zachary J. Lewis**

[Part I](https://www.erdosproblems.com/470) asks whether any odd weird number exists. This collection gives necessary conditions and several equations whose solutions would settle existence. It supplies neither an odd example nor a general exclusion. The preprints are AI-assisted and unrefereed. Each directory includes the source, verification instructions and limits of the checks.

Write $\sigma(n)$ for the sum of all positive divisors and $E(n)=\sigma(n)-2n$. An abundant integer has $E(n)>0$. It is weird when no subset of the distinct proper positive divisors sums to $n$. Complementing a subset shows that the missing target can equivalently be taken to be $E(n)$. Any representation of a divisor by its proper divisors scales to its multiples. A least nondeficient divisor of a weird number is therefore weird, with every proper divisor deficient.

## Results that apply without a size limit

| Question | Proposed result | Paper and verification |
|---|---|---|
| How large can the excess be? | $0<E(n)/n<19902/4998799<0.004$ for every odd weird number. | [Prime pairs](packing/), improving the [one percent bound](abundancy/) |
| Can a large example produce a smaller one? | Yes for a sufficiently large primitive weird $n$ with $\log(2n/E)=O(\sqrt{\log n\log\log n})$. One can keep its parity and the exponents at any fixed finite set of primes. | [Descent and a converse](descent/) |
| What if the number is primitive? | With $L=\log(2n/E)$ and $d=\omega(n)$, one has $d\log d\le(2+o(1))L$ and $\log n\le(1+o(1))L^2/\log L$. The least prime may stay fixed. | [Excess and distinct prime factors](excess/). The [descent theorem](descent/) also gives $L>\sqrt{2\log n\log\log n}$ for sufficiently large $n$. |
| How large must the three largest distinct primes be? | In decreasing order, at least 101, 67 and 37. There is no restriction on the exponents. | [Three largest prime factors, version 2](largest/) and [exclusion of 31](boundary/) |
| What if $\sigma(n)$ has at most one odd prime factor? | An odd weird $n$ in this class must be squarefree and divisible by 3, with $\sigma(n)=2^A3^B$ and $B\ge2$. | [One odd prime in the divisor sum](single/) |
| What if every prime factor occurs at least twice? | An odd weird number of this type requires at least three distinct odd primes in $\sigma(n)$. In particular every odd square with at most two distinct prime factors in its divisor sum is deficient. | [Odd powerful numbers](powerful/) |
| What if the number is squarefree? | At least eleven distinct primes, or at least seventeen if 3 is absent. | [Squarefree case](squarefree/) |
| Can a new prime power keep changing weirdness? | For $c>0$ and prime $q\nmid c$, the answer for $cq^a$ is constant once $a\ge\lfloor(\sigma(c)-1)/(q-1)\rfloor$. | [Stabilization](carries/) · [Lean theorem](carries/lean/) |
| What if the least prime $P$ grows? | $\log(n/E)\ge(2^{0.5606}-o(1))P^2$ as $P\to\infty$. The coefficient is about 1.47488. | [Asymptotic bound](pressure/) and [shifted-prime certificate](shift/) |
| How common is weirdness among primitive abundant numbers? | The proportion tends to zero. The result holds for both parities together, the odd numbers alone, and the odd squarefree numbers alone. | [Relative frequency](relative/) |
| How frequent can small excess be? | For $T=(\log X (\log\log X)^2)^{1/3}$ and some $\delta>0$, at most $\sqrt{X}\exp(-\delta T)$ weird numbers through $X$ have excess at most $\exp(\delta T)$. | [Thin rectangles on modular hyperbolas](inversebox/), extending [the earlier counting theorem](balancing/) |

## When the least prime is large

Let $B$ be a lower bound on the prime factors of $n$. These results hold for sufficiently large $B$. They give no numerical starting value.

- Write one vector of prime exponents for each local divisor sum $\sigma(p^a)$, with $p^a$ the exact power in $n$. For any fixed prime $\ell$, their rank modulo $\ell$ divided by $\log B$ tends to infinity, even for abundant numbers in general. The [rank theorem](localrank/) also bounds geometric sums of varying length in a coset modulo cubes.
- If every positive prime exponent is odd, then $\log(n/E(n))>B^{2.0308}$. This applies to squarefree numbers. If the inequality fails, [odd exponents and large supports](oddpowers/) forces a positive lower bound on the reciprocal sum of primes having positive even exponent in a specified interval.
- A [list of at most 25 divisors](cover/) covers every such weird number with $\log(n/E(n))\le 2B^2$. Each divisor is at least $\exp(1.47487 B^2)$. For the two equations $\sigma(n)=2n\pm2$ there are at most 25 solutions in total with $\log n\le2B^2$.
- When $\log(n/E(n))\le1.703B^2$, one common divisor suffices. A [shared factor of the divisor sums](shared/) also gives a uniqueness theorem for the ratio $\sigma(n)/n$ near 2 and a variant with prescribed small prime powers.

## Ways to search for an example

**Three new primes.** Let $m$ be odd and deficient, $d=2m-\sigma(m)$ and $h(v)$ the sum of its positive divisors strictly below $v$. For sufficiently large $m$, the inequality $d+3h(v)<v$ at an integer $1\le v\le m^{1/10000}$ suffices to make $mpqr$ primitive weird for some distinct new odd primes. In particular, a least prime factor at least $d+4$ suffices. The [three-prime theorem](ternary/) also handles unequal cutoffs and proves a converse for its certificate. The prime existence step is unconditional. Finding an odd base that works remains open.

**A converse for large excess.** Let $Z(n)=\sqrt{\log n\log\log n}$. The [descent theorem](descent/) characterizes when there are arbitrarily large odd primitive weird $n$ satisfying $\log(2n/E)=O(Z(n))$. This happens exactly when there are arbitrarily large odd deficient integers $u=vb$ with $b>1$, $2u-\sigma(u)=O(v)$ and least prime factor of $b$ at least $c v\log u/\log\log u$ for a fixed $c>0$. The theorem also shows that $\log(2n/E)\le2Z(n)$ forces a growing odd almost-perfect square divisor. No such family is produced here.

**Excess two.** Any odd solution of $\sigma(n)=2n+2$ is weird. The only odd positive divisor below 2 is 1, which may be used only once. Such a solution would have at least twelve prime factors counted with multiplicity and its third largest distinct prime would be at least 37. The [multiplicity bounds](multiplicity/) also treat deficiency two. For either sign in $\sigma(n)=2n\pm2$, every odd solution $n>3$ needs [at least two distinct odd primes in the divisor sum](single/). See the [earlier distinct-prime restrictions](bridges/).

**Squares on at most eight primes.** Any odd weird square in this range has exactly eight distinct prime factors and exceeds $10^{90}$. Its two smallest primes are 3 and 5. The [four-row reduction](squares/), [excess-five exclusion](five/), [excess-fifteen exclusion](fifteen/), [height bounds](height/), [third-prime search](third/) and [sixth-prime computation](ninety/) give the following remaining cases.

| Excess | Initial primes | Possible third primes | Necessary size |
|---|---|---|---|
| 7 | 3, 5 | 11, 17 or 19 | $n>10^{90}$ |
| 11 | 3, 5 | 17 or 19 | $n>10^{90}$ |

The third-prime exclusions have no size cutoff. When the third prime is 11, the exponent of 3 is exactly two, both 5 and 11 have exponents at least ten, and the fourth prime is between 149 and 701. In the other cases the exponent of 3 is at least twelve for excess 7 and at least sixteen for excess 11.

An odd number with exactly eight distinct prime factors satisfying either row would be an example. At excess 7 the only available proper divisors through 7 are 1, 3 and 5. At excess 11 the list is 1, 3, 5 and 9. Neither list pays the excess. The seven-prime and almost-perfect exclusions needed to reach these two rows were checked without a size cutoff. The bounds in the last column concern eight-prime squares only.

**Almost-perfect bases.** If $\sigma(m)=2m-1$, a [prime-pair test](windows/) gives sufficient conditions for $mpq$ to be primitive weird. For all but $O_\varepsilon(X^{0.13+\varepsilon})$ square parameters $m\in[X,2X)$, the number of pairs passing the test has order $X/\log X$. The estimate counts all square parameters. Whether any odd almost-perfect $m>1$ exists and passes the test remains unknown.

## How to check the arguments

The [repository verification guide](../../VERIFICATION.md) distinguishes eleven Lean projects here. The [weighted height lemma](single/lean/) takes the cited cyclic inequality as an explicit input. The [three-prime certificate](ternary/lean/) proves the integer test, leaving the analytic prime estimates to the paper. The [stabilization theorem](carries/lean/) is formalized in full. The [interval](largest/lean/), [pairing](packing/lean/), [square](squares/lean/), [last prime](fifteen/lean/), [prime costs](pressure/lean/), [unrestricted last exponents](boundary/lean/), [common factors](shared/lean/) and [rounded upper bounds](third/lean/) projects cover specific steps. The unrestricted index estimate uses [grp06's arguments and code](https://github.com/grp06/erdos-470/tree/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound). The large square computation uses an AVX-512F filter with explicit rounding margins and integer checks.

Earlier methods in this collection include the [six-prime](arithmetic/) and [seven-prime](arithmetic/seven/) searches, [divisor cutoffs](columns/), [common divisors](structure/gcd/), [new primes](structure/three/), [offsets](structure/cluster/), [least-prime bounds](rough/) and special multiples [of three starting numbers](structure/), [with ten or more primes](structure/nine/) and [with an odd exponent at 13](odd-thirteen/).

For prior work, [Andrew Regnier's repository](https://github.com/AndrewRegnier/erdos-470/tree/7580fedcdc31c770290b30ea3fc725aba17452ee) already reported a seven-prime exclusion before our first public papers on that question. [Adrian Tušar's preprint](https://aixiv.online/abs/2612.03764) gives the earlier eight-prime minimum for excess five. The individual bibliographies describe the comparisons. No priority claim is made.
