# Odd counterexamples to a conjecture of Chung on central binomial gcds

[Paper (PDF)](chung-gcd-band.pdf) · [LaTeX](main.tex) · [Exact checks](verify.py) · [Second implementation](second.py) · [First search](search1.cpp) · [Second search](search2.cpp) · [Lean](lean/) · [Audit](audit.md)

**The smallest odd counterexample and two explicit families.** The counterexample 4782975 is proved by hand in the paper, checked by two separate exact programs and proved in Lean. Its minimality is computed by two separate searches. The infinite family is proved in the paper.

## Question

[Chung, arXiv:2612.11603](https://arxiv.org/abs/2612.11603), Conjecture 5.2 (page 10). For n ≥ 2 let p^e be the largest prime power not exceeding n, let b(n) = n − p^e, and let B₁(n) be the set of binomial coefficients C(n, k) with b(n) < k < n − b(n) and gcd(n, k) = 1. The conjecture says that gcd B₁(n) = n p for every odd n > 2 that is not a prime power. The source checks the conjecture through 20000. It is formalized as `Arxiv.«2612.11603».gcdCoprimeBand_odd` in [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/blob/c11508210912a7984671a77979dfd16aa72e4648/FormalConjectures/Arxiv/2612.11603/CentralBinomialGcd.lean).

## Answer

* For n = 4782975 = 3^14 + 6 = 3 · 5² · 63773 the largest prime power below n is the prime p = 4782971 = 3^14 + 2, and gcd B₁(n) = 3 n p. Every member of B₁(n) is divisible by 9, because n − 1 = 3^14 + 3 + 2 has only twelve digit-dominated indices in base 3 and the three in the band, 5, 6 and 3^14 + 1, share a factor with n.
* 4782975 is the smallest odd counterexample, and the only one up to 10^8 (two separate searches, relying on the reduction proved in the source).
* n = 3^s + 6 is a counterexample whenever s ≥ 2, s ≡ 2 (mod 4), 3^s + 2 is a prime power and 3^s + 4 is not (s = 14 and s = 26 for s ≤ 50).
* n = 3^(r+15) + 3^r + 3 with r ≥ 6 and r ≡ 6 (mod 84) is a counterexample whenever a prime power lies between 3^(r+15) and n. By the prime number theorem this holds for all large r, so there are infinitely many odd counterexamples. Its first member is 10460353935.

## Earlier work

[TrureTuring](https://github.com/the-omega-institute/trureturing/pull/41819) refuted Conjecture 5.2 at 10460353935 on 8 December 2026. This is the case r = 6 above. A [manuscript dated 11 December](https://github.com/FlareZ123/sniper/blob/ec436cd6304a65cf404f0cbc6f7b869e13f1aefb/problems/chung-central-binomial-extra-exponent/im-results/unbounded-every-prime-agent50.md) also reports infinitely many odd counterexamples by another method. A [companion manuscript](https://github.com/FlareZ123/sniper/blob/e40a4532901db769b32147be0b123534153fa885/problems/chung-central-binomial-extra-exponent/im-results/exact-every-prime-agent111.md) claims exact excess valuations. Our proofs do not depend on either manuscript.

## Reproduction

~~~sh
./verify.sh          # Python checks and both searches up to 4782975, under a minute
./verify.sh full     # the searches up to 10^8 as well, a few minutes each
~~~

This needs Python 3.8 or later and clang++ with C++17. The transcripts are [verify.txt](verify.txt), [second.txt](second.txt), [search1.txt](search1.txt) and [search2.txt](search2.txt). See [lean/README.md](lean/README.md) for the formal check and its scope.
