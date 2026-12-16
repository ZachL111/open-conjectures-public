# Large prime powers in odd primitive nondeficient integers

Write $\sigma(n)=\sum_{d\mid n}d$, $I(n)=\sigma(n)/n$ and $\tau(n)=\sum_{d\mid n}1$, throughout for positive integers. Nondeficient means $I(n)\ge2$. A nondeficient integer is primitive nondeficient if every proper divisor has index less than two. We call $N$ semiperfect if it is a sum of distinct positive proper divisors. It is abundant if $I(N)>2$, perfect if $I(N)=2$, and weird if it is abundant but not semiperfect. The notation $p^a\parallel N$ means that $p^a$ divides $N$ and $p^{a+1}$ does not.

**Theorem.** Suppose $N$ is odd and primitive nondeficient, $p$ is prime, $p^a\parallel N$ with $a\ge1$, $M=N/p^a$ and

$$
3(a+1)\ge2\tau(M).
$$

Then $p=3$ and the pair $(N,a)$ is one of the following fifteen. Every listed pair occurs and every listed integer is abundant and semiperfect.

| $N$ | $a$ | $\tau(M)$ |
|---:|---:|---:|
|945|3|4|
|7425|3|6|
|78975|5|6|
|392445|5|8|
|458055|5|8|
|628155|5|8|
|1468935|6|8|
|6375105|7|8|
|117759015|7|12|
|21873816315|10|16|
|122824577205|10|16|
|123207805215|10|16|
|371922783705|11|16|
|1429674513582825|15|24|
|5402867452610143734405|21|32|

In particular, Wallisch's question [1, §7] about semiperfection in the case $a+1=\tau(M)$ has a positive answer. The ties are exactly $945$, $78975$ and $6375105$, the three examples in that paper. Moreover if $N$ is a least odd weird number then every prime power $p^a\parallel N$ satisfies $3(a+1)^2<2\tau(N)$. Indeed, any nondeficient proper divisor would be perfect or abundant. A perfect divisor is a sum of all its proper divisors. An abundant divisor is semiperfect by minimality. Either representation scales to one of $N$, which is impossible. Thus $N$ is primitive nondeficient, so the theorem applies if $3(a+1)\ge2\tau(M)$. Finally $\tau(N)=(a+1)\tau(M)$.

The same strict inequality holds for an odd perfect number. If $n\mid N$ is proper, then $I(n)=\sum_{d\mid n}1/d<I(N)$, so perfection implies primitive nondeficiency. No number in the table is perfect.

Our starting point is the comparison method of Wallisch [1, §§4–5] and the reduced numerators used in [2]. Its key bound on a reduced numerator can be used successively on products of the smallest remaining prime powers. This forces fast growth of the primes by position, even with unknown exponents. Summing the resulting reciprocal bounds lets one exclude an entire infinite continuation at once.

## 1. Numerators of partial products

For each divisor $F$ of $M$ put

$$
v(F)=\frac{p\,\sigma(F)}{2(p-1)F}=\frac AB,
\qquad \gcd(A,B)=1.
$$

We use $d=\tau(F)$. Since $p$ is odd and coprime to $F$, reduction modulo $p$ shows $A\ne B$. Nondeficiency gives $v(M)(1-p^{-(a+1)})\ge1$, in particular $v(M)>1$. For each $F\mid M$, the proper divisor $p^{a-1}F$ gives

$$
(1-p^{-a})v(F)<1. \tag{1}
$$

Here we used $\sigma(xy)=\sigma(x)\sigma(y)$ for coprime factors, by decomposing divisors into the two independent factors. In particular $A>B$ implies $p^a<A/(A-B)\le A$.

Suppose $F$ is unitary in $M$, meaning that $\gcd(F,M/F)=1$, and let $t=\tau(M/F)$. Then

$$
 A+1>p^{a/t}\ge p^{2d/3-1/t}. \tag{2}
$$

If $A>B$ this follows from (1). Otherwise use the first crossing bound of Wallisch [1, Theorem 4.1, (7)]. Its inputs are the positive integers $A<B$ and a nonempty list of pairs $(x_i,b_i)$ of positive integers in slope order, with $\prod_{i<m} I_{b_i}(x_i)< B/A\le \prod_{i\le m}I_{b_i}(x_i)$. Here $S_b(x)=1+x+\cdots+x^b$ and $I_b(x)=S_b(x)/x^b$. The slope is the derivative of $\log I_b(x)$ with respect to $\log S_b(x)$, evaluated at $x$, and the list is sorted by nondecreasing slope. We give a proof below of the strict bound we need, namely

$$
 A\prod_{i=1}^m S_{b_i}(x_i)<(A+1)^{\prod_{i=1}^m(b_i+1)}.
$$

Take the exact prime powers of $M/F$, sorted by slope, truncated at the first crossing of $B/A$. There is a crossing since $v(M)>1$. If $R$ is the product of this initial segment, then $v(FR)>1$ by the impossibility of equality. The reduced numerator at $FR$ is at most $A\sigma(R)$, so (1) and the bound just quoted imply $p^a<A\sigma(R)<(A+1)^{\tau(R)}\le(A+1)^t$. This proves (2) since $\tau(M)=dt$. The slope order was used solely for (2). All subsequent steps order primes by magnitude.

### Proof of the input used in (2)

For completeness we give the needed strict bound, following [1, Lemma 2.1 and Theorem 4.1]. Fix $b\ge1$, write $s=\log x$, and set $J(s)=\log S_b(\exp s)$. The derivative $J'$ is the mean of $0,\ldots,b$ with probabilities proportional to $\exp(js)$ at $j$, and $J''$ is the variance, by differentiating the finite sums. Thus $0<J'<b$ and $J''>0$. As a function of $u=J(s)$, the quantity $\log I_b(x)=u-bs$ has derivative $1-b/J'<0$ and second derivative $bJ''/(J')^3>0$.

For any comparison bases $y_i\ge1$, put $T_j=\sum_{i\le j}\log(S_{b_i}(x_i)/S_{b_i}(y_i))$, with $T_0=0$. The tangent inequality at the actual bases, with slopes $s_i$ in nondecreasing order, gives

$$
\sum_{i=1}^m\log\frac{I_{b_i}(x_i)}{I_{b_i}(y_i)}
\le\sum_{i=1}^m s_i(T_i-T_{i-1})
=s_mT_m+\sum_{i<m}(s_i-s_{i+1})T_i .
$$

In particular, if every $T_i$ is nonnegative, the comparison index product dominates the actual one.

To prove the strict bound inductively, set $u=A+1$, $D_0=1$, $D_j=\prod_{i\le j}(b_i+1)$ and choose $y_i=u^{D_{i-1}}$. The geometric sum formula telescopes, giving

$$
 A\prod_{i\le j} S_{b_i}(y_i)=u^{D_j}-1,\qquad
 \prod_{i\le j}I_{b_i}(y_i)=\frac{u}{A}(1-u^{-D_j}).
$$

The second product at $j=m$ is strictly smaller than $B/A$, since $u\le B$. Thus some $T_j<0$. If $j=m$ we have the required bound, covering in particular the one-factor case. Otherwise the positive integers $A'=A\prod_{i\le j} S_{b_i}(x_i)$ and $B'=B\prod_{i\le j} x_i^{b_i}$ satisfy $A'<B'$ by first crossing. Also $A'+1<u^{D_j}$ by integrality and $T_j<0$. The suffix retains slope order and first reaches $B'/A'$ at its end. Applying induction to it bounds the full product times $A$ by strictly less than $(A'+1)^{D_m/D_j}<u^{D_m}$. This proves exactly the input used above.

## 2. Growth of the remaining primes

Let $F$ be unitary, with exact prime powers $q_j^{e_j}$ remaining in $M/F$ and $q_1<q_2<\cdots$. Set

$$
 z=p^{2d/3},\quad H=p(A+1),\quad W_i=(z^{2^i}/H)^{1/i}.
$$

By (2), $H>z$. For every position present,

$$
 q_i+1>W_i. \tag{3}
$$

Indeed for $R=\prod_{j\le i}q_j^{e_j}$, $T=\prod_{j\le i}(e_j+1)$ and $C=\sum_{j\le i}e_j$, (2) at $FR$ gives

$$
 z^T<p(A\sigma(R)+1)\le H(q_i+1)^C.
$$

The last inequality uses $S_e(q)\le(q+1)^e$ by the binomial theorem. We have $T-1\ge C(2^i-1)/i$. To prove this start with every $e_j=1$, giving equality. Each increment of any $e_j$ increases $T$ by at least $2^{i-1}$, which is at least $(2^i-1)/i$ since $i=1$ gives equality and $i\ge2$ gives $i2^{i-1}\ge2^i$. Thus

$$
 q_i+1>z^{(T-1)/C}(z/H)^{1/C}
 \ge z^{(2^i-1)/i}(z/H)^{1/i}=W_i
$$

by $C\ge i$ and $z/H<1$. This includes the case of a single repeated prime.

For $i\ge3$,

$$
 W_{i+1}/W_i
 =z^{2^i(i-1)/(i(i+1))}H^{1/(i(i+1))}>2.
$$

The exponent of $z$ starts at $4/3$ and increases, since the quotient at the next index is $2i^2/((i+2)(i-1))>1$. Also $z\ge3^{2/3}$ and $3^{8/9}>2$. Hence if $y\le W_i$ is an integer with $y>3$, the sum of $1/q_j$ over $j\ge i$ is at most $2/(y-1)$ since $q_{i+j}>2^jy-1\ge2^j(y-1)$ at every position present, and $\sum_{j\ge0}2^{-j}=2$. For an upper bound $u/v$ on the index ratio after accounting for positions before $i$, the test

$$
 u(y-1)\le v(y-3) \tag{4}
$$

therefore rules out every continuation. Indeed the missing factors can multiply the ratio by at most $\prod(1-1/q_j)^{-1}\le(1-\sum 1/q_j)^{-1}$. The product inequality follows by induction from $(1-x)(1-y)\ge1-x-y$ for nonnegative $x,y\le1$. If some of the earlier positions do not exist, inserting their upper bounds (each at least one) is harmless. For any known lower bound $r\ge2$ for a prime $q$ we use $I(q^e)<q/(q-1)\le r/(r-1)$ by the geometric series. A ratio at most one contradicts $v(M)>1$.

### 2.1. Simultaneous bounds for ranges of bases and exponents

Suppose the next prime $q$ lies in $[L,U]$ with $3\le L\le U$ and its exponent $s$ is at least $b\ge1$. For the enlarged prefix $Fq^s$ we have the bounds

$$
 v(Fq^s)\le \frac{AL}{B(L-1)},\quad
 z_{\rm new}=z^{s+1},\quad
 H_{\rm new}\le p(A+1)\frac{U^{s+1}}{U-1}.
$$

The new reduced numerator is at most $A S_s(q)$. The last bound follows by first estimating $H_{\rm new}\le p(A+1)S_s(q)$ and then replacing $q$ by $U$. Consequently whenever $z^{2^i}\ge U$,

$$
 W_{i,\rm new}^i
 \ge \left(\frac{z^{2^i}}{U}\right)^{b+1}
       \frac{U-1}{p(A+1)}. \tag{5}
$$

Monotonicity of the power in $s$ justifies using the first allowed exponent. When the base is smaller than one, we impose no restriction from (5) at that position. The geometric tail calculation in (4) uses growth of the actual $W_{i,\rm new}$, so a single valid lower bound at the first position of that tail suffices.

## 3. Reducing the possible distinguished primes

If $p\ge5$ and $3\nmid M$, apply §2 with $F=1$, so $A=p$, $B=2(p-1)$ and $d=1$. Here $W_4^4=p^{29/3}/(p+1)$, increasing with $p$. It exceeds $30^4$ for $p=5$ and $50^4$ for $p\ge7$, as is checked by cubing. When $p=5$ the first primes are at least $7,11,13$. Otherwise they are at least $5,7,11$. The two estimates

$$
 \frac67\frac{10}{11}\frac{12}{13}\frac{27}{29}>\frac58,\qquad
 \frac45\frac67\frac{10}{11}\frac{47}{49}>\frac7{12}
$$

give (4) in the respective cases. The right hand sides bound $p/(2(p-1))$ from above. This excludes $3\nmid M$ for $p\ge5$.

Now let $p\ge7$ and $3^b\parallel M$, taking $F=3^b$. We have $I(M)>2(p-1)/p\ge12/7$, so $M\ne F$ and $t=\tau(M/F)\ge2$. If $b=1$ and $t\le3$, at most one other prime appears in $M$ since two would give $t\ge4$, giving $I(M)<(4/3)(5/4)<12/7$. Thus $t\ge4$ if $b=1$. In that case $A=p$ since $v(3)=4p/(6(p-1))$ and $\gcd(4p,6(p-1))=4$. Now (2) would require $p+1>p^{13/12}$, impossible since $7^{13}>8^{12}$ and $p^{1/12}$ increases while $1+1/p$ decreases.

For $b\ge2$ use (2) and $A+1\le p(3^{b+1}-1)/2+1<p3^{b+1}/2$. As $1/t\le1/2$, the lower bound in (2) is at least $p^{2(b+1)/3-1/2}$. Comparing these bounds and taking sixth powers gives

$$
 64p^{4b-5}<3^{6b+6}.
$$

At $b=2$, $64\cdot191^3\ge3^{18}$, and at $b=11$, $64\cdot7^{39}\ge3^{72}$. Since $7^4>3^6$, only $7\le p<191$ and $2\le b\le10$ remain.

If $(p,q)=(3,5)$ or $(5,3)$, then $q^b\parallel M$ with $b\ge4$ precludes any further prime $r\le13$. Indeed, if $r$ exists then $\tau(M)\ge10$, so $a\ge6$. For $F=q^4$, direct substitution gives $p^6(14A-13B)\ge14A$ in both cases. Hence $(1-p^{-a})v(q^4 r)\ge(1-p^{-6})(14/13)A/B\ge1$, contrary to (1).

## 4. Finite certificate

The supplied program [verify.py](verify.py) implements the following exhaustive calculation. A prefix $F$ consists of the exact powers of the first few primes of $M$, with the empty prefix allowed. The root for $p=3$ is $F=1$ with next prime at least five. For $p=5$ test $F=3^b$ for $b=1,2,3$ with next prime at least seven. Applying (4) and (5) with $F=1$, $L=U=3$ and $b=4$, together with the last paragraph of §3, closes all higher exponents. The remaining roots are the finite list from §3 for $p\ge7$. Use the following rules.

1. Reject if $(p(A+1))^3\le p^{2d}$. When $A<B$, the prefix must be proper, so $t\ge2$ and the stronger rejection $(A+1)^6p^3\le p^{4d}$ applies by (2).
2. When $A>B$, determine $k$ by $p^k(A-B)<A\le p^{k+1}(A-B)$. The program verifies both inequalities. By (1), $a\le k$. All such prefixes reached after the preliminary rejection satisfy $3(k+1)<4d$, checked explicitly. Thus $\tau(M)\ge2d$ is impossible and $F=M$. Nondeficiency forces $a=k$. Retain the pair precisely when $3(k+1)\ge2d$.
3. For $A<B$, any next prime $q$ gives $\tau(M)\ge2d$. Put $Z=p^{\lceil4d/3\rceil-1}$. Since $p^a\ge Z$, (1) at $Fq$ implies $(1-1/Z)A(q+1)<Bq$, or $q>A(Z-1)/(Z(B-A)+A)$. Start at the least odd integer satisfying this and the current lower bound.
4. Test the whole remaining prime range using (3)–(4) with the current lower bound. If necessary test the block $[q,2q]$ for $q>100$ by (5) with $b=1$, or test only the base $q$ by (5). A successful block test permits moving to $2q+1$. Otherwise move to $q+2$ after processing the single base. Ignore composite bases, detected by trial division through the integer square root, and the base $p$.
5. For an individual next prime $q$, take $b=1,2,\ldots$ and form $C/D=v(Fq^b)$ in lowest terms. Put $Z_b=p^{\lceil2d(b+1)/3\rceil-1}$. If $Z_b(C-D)\ge C$ then (1) rules out $q^b$ and every higher exponent because $v(Fq^b)$ and $Z_b$ are nondecreasing in $b$. Otherwise try (5) at $L=U=q$ to exclude all exponents from $b$ onward. If neither test works, recurse at the exact exponent $b$ and continue the loop.

For (3) and (5), the function **lower_root** computes an integer $y$ below or equal to the stated bound by cubing the right side of the inequality for $W_i^i$ and taking a floor of the $3i$-th root. The cap at $2^{256}$ can only weaken the bound. The strict inequality $q_i+1>W_i\ge y$ implies $q_i\ge y$. The program further uses oddness and the fact that successive remaining primes differ by at least two. Each step multiplies the ratio bound by $r/(r-1)$ at the resulting lower bound $r$, unless (4) has already closed the tail. Encountering an upper bound at least one simply returns failure of the test. An undecided test after eight positions aborts the calculation. It never discards such a branch. No bound on the total number of prime factors is assumed.

The [output](verification.txt) records 356 prefix visits for $p\ge5$ and 297 for $p=3$. Termination is certified by the completed run. All fifteen outputs have $p=3$. To check each converse the program enumerates every divisor from the prime powers, computes the excess $E=\sigma(N)-2N$ and tests deficiency after deleting one copy of each prime and, separately, on every proper divisor. Every proper divisor divides one of those deletions. It also exhibits a sum of distinct proper divisors equal to $E$. Removing those divisors from the full set of proper divisors leaves a sum of $N$ since the latter set sums to $N+E$. This proves the classification.

### Coverage of the finite calculation

To see explicitly why this calculation exhausts an unbounded set, suppose a qualifying pair has been omitted. Section 3 and the root tests put it at one of the visited prefixes. A rejection by the numerator bound contradicts (2). A prefix above one either records the only possible pair or exhibits an incompatible exponent. At a prefix below one, there is a next prime. The lower endpoint in step 3 does not pass that prime. The prime loop covers consecutive odd bases, skipping an interval only after a proof of exclusion uniform over that interval. Similarly the exponent loop visits consecutive positive integers until it excludes the entire remaining range. The terminal tail tests were successful in the recorded run. Consequently the exact next prime power of the omitted pair would cause a recursive call with a strictly longer prefix. Repeating this argument finitely many times reaches $M$, where $v(M)>1$ forces the pair to be recorded. This is a contradiction.

For illustration, the three ties have excesses
$30=3+27$, $26=1+25$, and $2430=45+2385$, respectively in increasing order of $N$. These representations are in [1, §7]. The classification shows that they exhaust the equality case.

## Verification Scope

The first-crossing inequality is rederived from [1]. The prime growth and tail estimates and the reductions of §3 are analytic. The finite exhaustion in §4 is part of the proof. The Python program uses integer arithmetic and trial division. It checks all proper divisors of the fifteen outputs, as well as the displayed complementary sums. A second [implementation](replay.py) uses rational arithmetic, powers of two as lower bounds on the roots, and bisection of intervals of odd bases. It [returns the same fifteen tuples](replay.txt).

The proof and code have undergone internal adversarial AI review. There has been no independent human peer review or formal proof-assistant verification. The bound for a least odd weird number is necessary. Existence of an odd weird number, [Erdős problem 470(i)](https://www.erdosproblems.com/470), remains unresolved by this argument.

## References

[1] Pascal Wallisch, [Products of Geometric Sums and Prime Exponents in Odd Primitive Nondeficient Numbers](https://arxiv.org/pdf/2612.17714), arXiv:2612.17714v1, December 2026. See Theorem 4.1 on p. 6 and §7 on p. 13.

[2] P. Wallisch, [Every prime-power block of a smallest odd weird number is bounded by the complementary divisor count](https://github.com/Pascallisch/open-math-agents/blob/871e23be25df3b20202dceb6f5db2327a2078fc1/certificates/erdos470-research-program/actual-excess-directive/angular/order/exceptional-three-envelope.md), project notes dated 7 December 2026. See the discussion of a reduced numerator after adjoining a unitary factor.
