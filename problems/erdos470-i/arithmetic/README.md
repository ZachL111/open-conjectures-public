# Six prime bases in the odd weird number problem

[Paper](arithmetic.pdf) · [LaTeX](main.tex) · [First search](six.py) · [Second search](audit.py)

**15 December 2026 · Candidate partial theorem.** No odd weird number has at most six distinct prime factors. Exponents, the size of the number and its excess are unrestricted. This leaves the existence question in [Erdős 470(i)](https://www.erdosproblems.com/470) open. The proof below includes a deterministic finite calculation. Its mathematical reduction awaits review.

The proposed step is an interval certificate that survives arbitrary exponent increases and then the introduction of several new prime bases. This lets us check only small missing excesses on most branches. The margins in the certificate use three much smaller searches for *deficient* numbers.

## Reduction to minimality

Write $S(m)=\sigma(m)$, $L(m)=S(m)-m$, $D(m)=2m-S(m)$ and $H(m)=S(m)/m$. Use $\mathcal P(m)$ for the subset sums of the distinct proper positive divisors, including zero. For abundant $n$ the excess $E=-D(n)$ is positive. Complementing the chosen subset shows $n\in\mathcal P(n)$ precisely when $E\in\mathcal P(n)$.

Assume there is an odd weird number with at most six prime bases and choose the least such $n$. Its proper divisors are strictly deficient. Indeed a perfect or pseudoperfect divisor supplies a representation after scaling, and any other nondeficient proper divisor would be a smaller example. Our search can consequently discard a box once a nondeficient divisor is forced, after checking that divisor itself if it could be the target.

## Gaps and transfer

Let $G(m)$ be the largest difference between consecutive elements of $\mathcal P(m)$ for $m>1$. With a list of weights, an upper bound for this gap starts at zero and, on adjoining weight $x$ to a list of total $T$, becomes $\max(G,x-T)$. This follows by taking the union of the sums and their translate by $x$. All lists used below are sorted increasingly. If sums include $[B,T-B]$ and $x\le T-2B+1$, the two intervals meet or touch, giving $[B,T+x-B]$.

Put $T_B(m)=L(m)-2B+1$ and suppose $[B,L(m)-B]\subseteq\mathcal P(m)$ with $2T_B(m)\ge m$ and $B\ge1$. Write $m=p^a A$ with $p\nmid A$, allowing $a=0$. Assume

$$
 p^{a+1}G(A)\le T_B(m),\qquad 2pL(A)\ge A.
$$

Then $[B,L(mp)-B]\subseteq\mathcal P(mp)$. Indeed the new proper divisors are $p^{a+1}$ times all proper divisors of $A$, and $m$ itself. Translating the old interval by the first block of subset sums gives one interval with the same edge loss $B$ by the first inequality. It now has at least $T_B(m)+p^{a+1}L(A)\ge m$ integer points. Adding $m$ finishes the claim. Moreover $G(mp)\le G(m)$ since the old sums up to $B$ remain available, the central interval is full, and reflection controls the other end.

The ratio $T_B(m)/m=H(m)-1-(2B-1)/m$ never decreases along multiples. For an old base $p$, the first displayed condition is $pG(A)/A\le T_B(m)/m$. If $A$ is multiplied by $t$ prime and $tL(A)\ge A$, then $G(tA)\le tG(A)$. In fact $t\mathcal P(A)$ comes from the proper divisors divisible by $t$, and each remaining divisor is at most $A$, the maximal length it must fit into. The hypothesis ensures the sums already span at least $A$. Thus neither transfer inequality gets weaker under further powers of any base once $L(A)/A\ge1/3$ for $p\ne3$ or $L(A)/A\ge1/5$ for $p=3$. In the latter case all primes multiplying $A$ are at least five.

There is a simple way to introduce a new prime without knowing it. Suppose a current prefix $c\mid n$ contains the complete powers of the smallest $k$ bases, and $j$ primes remain, starting at $q$. Then

$$
 2 < H(n) < H(c)(1-1/q)^{-j},\qquad
 qD(c)<2jc.
$$

The second inequality follows from $(1-1/q)^j\ge 1-j/q$. At this step $A=c$, so that the second transfer condition is automatic. If the starting certificate was at $m\mid c$ with $G(m)\le G$ and $D(c)\ge d_k$, it suffices to check

$$
 T_B(m)d_k\ge2jGm.
$$

This ensures $qG(c)/c\le T_B(c)/c$. Further powers of $q$ obey the preceding paragraph.

In summary, the search first checks the two inequalities for every base of $m$ whose exponent may still grow, together with the relevant $1/3$ or $1/5$ hypothesis. It checks the new prime condition for each later prefix size. For a hypothetical $n$ in this box, raise the current powers to their final exponents, then introduce each remaining prime in order and raise it to its final exponent. The interval transfers all the way to $n$. The only possible excesses for a weird $n$ are therefore the unrepresented positive integers below $B$. Indeed $L(n)-E=n\ge B$, and all sums below $B$ already made at $m$ remain available.

## Small deficiencies used in the test

The first three calls to `verify` establish these bounds for odd strictly deficient $c$ with $k$ distinct primes.

| $k$ | General lower bound on $D(c)$ | Exceptions |
|---:|---:|---|
| 3 | 18 | $315$ has deficiency 6 |
| 4 | 18 | $1155$ has deficiency 6 |
| 5 | 30 | None |

A listed exception need only be allowed if divisible by the current $m$. The proof of the bounds uses no interval or deficiency certificates. Its arithmetic sieve is described below with $K$ equal to 17, 17 and 29 respectively.

## Arithmetic sieve

A node specifies primes in increasing order. For each there is a power $z=p^a$ with either exact exponent $a$ or arbitrary exponent at least $a$. The latter is called an active power. The product of these lower powers is $m$ with $s=S(m)$ and $d=D(m)$. For the selected bases the abundancy ranges between $s/m$ and $h/g$, where each exact exponent contributes $S(z)/z$ to the upper endpoint and each active one contributes $p/(p-1)$. Put $D=2g-h$. An active exponent splits disjointly into its lower value and the active range starting one higher. The choice of when to split only affects runtime.

The deficit search seeks $1\le D(n)\le K$. The weird search uses $K=0$ and needs strict abundance. With $r>0$ bases still missing and next prime $q$,

$$
 2-\frac K{mq}\le H(n)\le\frac hg(1-1/q)^{-r}.
$$

The left side increases and the right decreases with $q$, so violation terminates a prime range. When $D>0$ this also gives $qD\le 2gr+Kg/m$. To see this, multiply through by $(1-1/q)^r$ and apply the same Bernoulli inequality as above to the positive term $2(1-1/q)^r$. If $D\le0$, split an active power before introducing a new base. When $r=0$ the corresponding upper endpoint rules out the deficient search if $Dm>Kg$ and rules out abundance if $D\ge0$.

For a deficient lower endpoint $m$, the extension $mq$ is nondeficient precisely for $q\le s/d$. Strict deficiency of proper divisors therefore permits the recursive loop to start above this threshold. In the weird search with one new prime left, $mq$ itself must first be checked for $q<s/d$. Equality is perfect. If an interval certificate is present, `endings` uses $E=s-dq$ to reconstruct $q$ from each remaining even hole. Otherwise it visits the entire range. At a nondeficient lower endpoint with no further prime required, the same check applies directly to $m$. The least-counterexample condition rules out all strictly larger multiples in the box.

If an interval certificate is available, additional necessary conditions restrict its bit mask of possible excesses.

* Let $F$ be the product of the divisor sums of exact powers. Then $\gcd(m,F)\mid E$. An even $F$ forces an even excess, and $4\mid F$ forces $E\equiv2\pmod4$.
* Odd $E$ requires $n$ to be a square, by parity of the geometric sums. For every odd prime $\ell\mid F$, the identity $-2E\equiv4n\pmod\ell$ forces a quadratic residue or zero. The code tests selected small factors by Euler's criterion. If only odd excesses remain, the minimum of any active odd exponent can be raised by one.

The small-prime table is the sieve of Eratosthenes. Any range exceeding its limit is visited as a superset of all odd primes in the range. Only actual prime paths matter to the proof. For every remaining direct check, `representation` forms the exact union of attainable integer intervals by adjoining one weight at a time, discarding sums larger than the requested positive excess.

The computation stops without an exponent cutoff. For instance, in a putative infinite branch with no more new bases, the powers tending to infinity yield a limiting ratio in which those primes contribute $p/(p-1)$. A limit exceeding two is incompatible with continued deficiency. A limit below two makes the upper endpoint eventually exclude continuation, or bounds the next prime range and triggers its enumeration under the split heuristic. Equality is impossible because the largest unbounded prime divides the numerator and none of the denominators. Termination also follows directly by running the finite recursion to completion.

## Reproduction and provenance

From this folder, run `python3 -IB six.py` with Python 3.9 or later. The code uses arbitrary-precision integers and the standard library. Every surviving direct check must exhibit representability or an assertion fails. The search includes excess two internally.

I consulted these sources on 15 December 2026.

* [Bloom's statement](https://www.erdosproblems.com/470), [Liddy's thesis abstract](https://ideaexchange.uakron.edu/honors_research_projects/728/) and [OEIS A303933](https://oeis.org/A303933) give context on the five-base exclusion and the provisional scale of enumerating the six-base primitive numbers. [Amato, Hasler, Melfi and Parton](https://arxiv.org/abs/1802.07178) discuss Dickson's finiteness theorem, the excess criterion and computational searches.
* A [squarefree result](https://isitsolved.com/journal/2611.00114/erdos-problem-470-odd-weird-numbers-literature-synthesis) uses complementary sums and last-prime gap tests. [ProofAtlas](https://www.proofatlas.ai/collaboration/odd-weird-numbers/) describes small excesses and gaps in deficient cores. [Fang](https://arxiv.org/abs/2207.12906) gives a height-based search. The [grp06 repository](https://github.com/grp06/erdos-470) reports a larger height search, [interval growth in a different abundancy bound](https://github.com/grp06/erdos-470/tree/main/index-bound) and [active exponent splitting for a specific equation](https://github.com/grp06/erdos-470/tree/main/excess630). Those techniques inform this approach. The abundance-gap transfer with separate old and new base tests and the resulting six-base certificate are proposed here.
* The [parallel offsets project](../bridges/) also uses exact exponent splitting. I inspected its arithmetic tests and the use of a fixed sieve with a safe superset at large endpoints while developing the calculation. The separate Erdős 470(ii) infinitude draft was withdrawn prior to public release.
* Searches for stronger odd weird prime-support results and equivalent formulations found the above partial reports. I did not find an earlier exclusion with six unrestricted bases. Priority remains uncertain.

## Cross-check and large example

[The draft](main.tex) presents the argument and two calculations. Run `./verify.sh` to compare both programs with their saved transcripts. In the six-base search `six.py` visited 42,150,471 states and made 1,131 direct checks. `audit.py` visited 31,129,537 states and made 1,119 direct checks. The audit uses full interval unions at its starting certificates and a descending inclusion-exclusion search for the remaining representations. It uses different split thresholds, reconstructs the last prime from intervals and omits the odd-excess quadratic residue test. Both implementations completed with no counterexample. They share the lemmas and were written in the same investigation. No independent review or formal verification has taken place.

A height search through $10^{32}$ cannot alone enumerate all primitive six-base cases. A $58$-digit example is

$$
 3^{20}5^{14}17^8\,257^4\,65537^2\cdot2698867637.
$$

I chose high powers of the first five Fermat primes to make the abundance ratio close to two and looked just under the crossing threshold for the last prime. The function `example` in [audit.py](audit.py) checks trial division and strict deficiency after every prime deletion. Its certificate for $3825$ leaves only $2,7,11$ as possible weird excesses, so the example's much larger excess is represented. The example is primitive abundant and pseudoperfect.

The next target is to extend the transfer argument to seven unrestricted prime bases. The immediate computational obstacle is the size of the penultimate prime intervals near an almost perfectly abundant five-base prefix.
