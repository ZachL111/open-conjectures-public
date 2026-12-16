# From six to seven prime bases

**15 December 2026.** This folder studies unrestricted exponents on seven primes, using the [six-base result](../README.md). The odd weird number question remains open. The statements here are candidate partial results with a computational proof. No external review or formal verification is claimed.

## Why the reduction helps

For an odd weird number $n$, write $E(n)=\sigma(n)-2n$. At seven prime bases the large ranges occur near deficient five-base prefixes whose abundancy is extremely close to two. Enumerating the last two primes directly can leave intervals of length above $10^{13}$. The proposed reduction uses interval transfer on a short initial segment and sharp small-deficiency bounds on *future* segments. We then solve the surviving small excess equations independently.

I first checked the provisional case of seven bases with $3\nmid n$. Its support is easy to restrict directly since the product of $p/(p-1)$ over the first six primes at least five is below $39/20$. Extending this approach to nine bases uses the same persistence conditions as the main calculation. For numbers divisible by three, the early failure was a loss at the fourth base when $G=3$. A deficiency of 18 alone is just too small for the transfer inequality. The revised fourth-base table shows that 18 can occur only at a single prefix, which may be excluded if the current seed does not divide it. This change collapsed the list of certificate seeds from many thousands to a few hundred.

## Auxiliary deficiency bounds

The program `low6.py` gives $815634435$ as the only odd integer with six distinct prime factors and deficiency from one to nine. Its deficiency is six. This integer is already listed on [OEIS A141548](https://oeis.org/A141548). The new claim concerns completeness for a fixed prime count. I also consulted the report on [odd almost perfect numbers](https://ai.vixra.org/pdf/2610.0070v1.pdf), which discusses deficiency one. The calculation here uses exact arithmetic without relying on that report.

The sieve follows the [preceding paper](../main.tex), bounding the next prime $q$ by $qD\le 2gr+Kg/m$ in that notation. It uses the divisibility $\gcd(m,F)\mid D(n)$ for the product $F$ of the fixed divisor sums. For the sole remaining active power $p^a$ on a fixed cofactor $b$, test each intended deficiency $t$ by solving

$$
 [2b(p-1)-p\sigma(b)]p^a=t(p-1)-\sigma(b).
$$

The coefficient cannot vanish on a prime path by reduction modulo $p$. Test divisibility and verify that the quotient is a power of $p$ at least as large as the active minimum. This exact last-power equation is the deficiency analogue of the signed computation in the [companion project](../../bridges/). Discarding composite candidates failing the Fermat test to base two is safe. Fixed bit-length and range assertions are runtime checks. Any violation aborts the calculation.

The program `certify.py` gives the sharpened lower bounds below. Each listed exception is used only if divisible by the seed $m$.

| Distinct primes | General lower bound for positive deficiency | Exceptions $(n,D(n))$ |
|---:|---:|---|
| 3 | 42 | $(105,18),(315,6)$ |
| 4 | 30 | $(1155,6),(33705,18)$ |
| 5 | 70 | $(449295,30)$ |
| 6 | 10 | $(815634435,6)$ |

When neither five nor seven divides the seed, and at least three initial bases have appeared, neither can be introduced later. For these inputs we check that the five- and six-base bounds can be increased to 1001. The [structure paper](../../structure/) supplies the exclusions at multiples of $315$, $1155$ and $1365$. This is the only external mathematical shortcut in the seven-base calculation beyond the previous six-base paper.

In the last-prime case, if $2g>h$ we may directly test $q_{\max}G\le T(m)$ for $q_{\max}=\lfloor(2g-1)/(2g-h)\rfloor$, keeping the old prime tests unchanged. Indeed $q\le q_{\max}$ by strict abundance, and $T(c)\ge T(m)$ at the completed prefix. This treats seeds for which a deficiency bound independent of the last prime would be wasteful.

## Avoiding a minimality ambiguity

The transfer test controls a hypothetical minimal odd weird number $n$ on seven prime bases. It supplies a central interval $[B,L(n)-B]$ with $B<10000$ containing all corresponding subset sums in the sense that every integer in the interval is attained. The inventory computation restricts the excess to $E(n)\le108$. Every odd weird number on seven bases would itself be minimal. To see this, for $p\mid n$ write $A=n/p^{v_p(n)}$. This proper divisor is strictly deficient and has six distinct odd prime divisors, so $A\ge255255$. Then

$$
 E(np)=pE(n)+\sigma(A)>255255,\qquad
 E(np)<(108/255255+2/3)n.
$$

This lies in the interval at $n$. A representation of that excess uses proper divisors of $np$, proving $np$ pseudoperfect. All multiples of $np$ inherit a representation. The preceding six-base exclusion ensures that a minimal weird divisor of any seven-base example has all seven bases, proving the claim.

## Source trail

The [problem statement](https://www.erdosproblems.com/470), earlier work on heights, prime counts, interval and last-prime tests and the origin of the range-splitting device are recorded with the [first paper](../README.md). [Adrian Tušar's report](https://aixiv.online/abs/2612.03764) already gives the eight-base lower bound for excess five. That individual case carries no priority claim here. The current calculations were written as extensions of the local six-base proof. I discussed exceptional large prime-pair intervals and exact versus active exponent bounds with the companion offsets project (`problems/erdos470-i/bridges/`). Its pair algorithm is a prospective tool for the remaining excesses.

## Pruning the first excess inventory

The inventory in `certify.txt` used 701 states. All unexcluded branches ended at an interval certificate. The mask of positive sums still missing below its edge loss is an overestimate. The routine records the initial list before setting that branch aside. The largest initial possible excess was 108.

The program `prune.py` sets aside $2,6,7,11,14,18,22,26$ and eliminates the remaining values. For each $e$, the odd part of $gcd(e,F)$ divides $n$ since it divides $2n$. Its least common multiple with the required prefix $m$ gives additional available small divisors. The program takes exact subset sums on those through 108. When $e$ is odd the square condition gives a Jacobi test. For a fixed $p^a$ and $t\mid a+1$ the integer $(p^t-1)/(p-1)$ divides the full divisor sum. Strip the prime factors shared with $e$ by repeated greatest common divisors. The remaining odd integer is coprime to $2e$, and $-2e\equiv4n$ is a nonzero quadratic residue at each of its prime divisors. Its Jacobi symbol must be one. The calculation uses quadratic reciprocity. The resulting 17,915,077 states eliminated all the unreserved values.

For excesses 26 and 14 the program `targets.py` starts below the same initial certificates, separately for each prescribed value. If a single new prime $q$ remains, allow $q\ge\lceil(s-e)/d\rceil$ since a smaller prime makes $mq$ nondeficient with the wrong excess. Where the next-prime upper bound exceeds the sieve, narrow intervals use necessary small-prime divisibility checks and long intervals use a segmented sieve. Assertions enforce all range requirements. An exact match when the lower endpoint has all bases present would trigger an assertion. The first pass is deliberately kept in standard Python.

## Away from three

The scripts `cop3.py` and `check3.py` adapt the two six-base implementations. Positive deficiencies on seven and eight bases are checked through 100 excluding the prime three. The product bound on abundancy at six bases is $39/20$, giving a lower bound of $1616615/20$ on deficiency there. At three through five bases the first run uses the previous paper's table. The second uses the product bound at each separate support size. The weird search found no candidate through nine bases. At nine the traversals visited 72,471,343 and 78,755,983 states respectively.

A second search, dated 15 December 2026, for prime-support results away from three, seven-base excess reductions and completeness on deficiency six found no earlier proof of the combined claim. Priority remains uncertain.

Both final searches passed. At 26 the search entered eight seeds and made 45,288,576 calls with one base remaining. At 14 it entered 73 seeds and made 358,646,550 such calls. Taken together the calculations give the six surviving values 2, 6, 7, 11, 18 and 22. No claim is made that these values occur.

The standard reproduction script uses the unaccelerated arithmetic search. A separate experimental two-base test is being investigated for the surviving values. It plays no role in this argument.
