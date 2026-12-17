# The sharp inverse-root correction in Tusnády’s binomial coupling

**Unrefereed candidate proof · 17 December 2026**

[Original question, equation (1)](https://arxiv.org/pdf/1110.3627#page=2) · [Integer verifier](verify.py) · [Expected output](verify.txt) · [Sources and priority](sources.md)

Reiczigel, Rejtő and Tusnády proposed a remarkably narrow interval for the location of every jump of the symmetric binomial quantile transform in a nonlinear Gaussian coordinate. They predicted the worst case at ten trials and ten successes. We give a candidate proof of the sharp statement, using the centering from their numerical program. We extend the result to odd sample sizes and give a uniform limit for the curves in their Figure 2. The argument uses an exact beta integral in log odds. A first-moment comparison controls one side of the jump. For the other side we bound the normal tail after a small translation and certify the remaining small sizes by integer arithmetic.

## 1. The statement

Let $B_n$ have the $\operatorname{Bin}(n,1/2)$ law, $Q$ be the standard normal upper tail and

$$
 I(u)=\tfrac12\big((1+u)\log(1+u)+(1-u)\log(1-u)\big),\quad
 w(u)=\sqrt{2I(u)},\quad
 q_n(t)=Q\big(\sqrt n\,w(t/n)\big)
$$

for $0\le u\le1$, $0\le t\le n$, with $0\log 0=0$. Given integers $n\ge1$ and $n/2<k\le n$, put

$$
 p=\Pr(B_n\ge k),\qquad v=2k-1-n,\qquad
 b_{n,k}=n\,w^{-1}\big(Q^{-1}(p)/\sqrt n\big).
$$

The bounds proved below ensure that this inverse is defined. Put $\Delta_{n,k}=v-b_{n,k}$.

**Theorem.** At $v=0$ we have $\Delta_{n,k}=0$. For every $v>0$ except $(n,k)=(10,10)$,

$$
 0<\Delta_{n,k}<0.10355.
$$

The exception is the unique maximizer and satisfies

$$
 0.1035972832220<\Delta_{10,10}<0.1035972832222.
$$

Indeed $q_n$ is strictly decreasing. It suffices outside the exception to prove

$$
 q_n(v)<p<q_n(v-c),\qquad c=0.10355=\frac{2071}{20000}. \tag{1}
$$

At the center, $n$ is odd, $k=(n+1)/2$ and $p=1/2$ by symmetry. The original paper restricts to even sizes. All those cases have $v>0$.

**A correction to the question.** The [printed equation (1)](https://arxiv.org/html/1110.3627v3#S1.E1) uses $2(k-1)-n/2$ before adding $0.8964$ and $1$. Taken literally that fails at $n=k=10$, where even the lower bound exceeds $n$, the largest possible inverse coordinate. The [authors’ R program, Section 4](https://arxiv.org/html/1110.3627v3#S4) computes ten times $n-2i-1-b_{n,n-i}$ for upper tails indexed by $i=n-k$. Its centering gives $2(k-1)-n$ before adding the two offsets. Thus the interval implied by the code and the claimed coupling application is $v-0.1036<b_{n,k}<v$. Our theorem proves this interpretation and identifies the exact worst case. We use the odd, clipped inverse in the coupling to cover Gaussian inputs of either sign and arbitrarily large magnitude.

**Coupling consequence.** For real $y$ let $H_n(y)$ be the inverse of the odd extension of $t\mapsto\sqrt n\, w(t/n)$ on $[-n,n]$, extended by $\pm n$ beyond its range. For standard normal $Y$, let $R_n(Y)$ be the left quantile of $2B_n-n$ at percentile $\Phi(Y)$. Then, uniformly in $n$,

$$
 |R_n(Y)-H_n(Y)|\le1+\Delta_{10,10}<1.1036.
$$

The first constant is optimal, even for an almost-sure bound. In fact the boundary between atoms $2k-n-2$ and $2k-n$ has Gaussian coordinate $Q^{-1}(p)$ and inverse coordinate $v-\Delta_{n,k}$. Its distances from the two atoms are $1-\Delta_{n,k}$ and $1+\Delta_{n,k}$. All remaining boundaries follow by reflection. On any single quantile cell monotonicity of $H_n$ reduces the maximum error to the endpoints, including the constant extension on the extreme cells. Approaching the boundary at $(10,10)$ from the side of atom $10$ shows sharpness.

## 2. A beta integral and its normalizing constant

Write $u=v/n$ and, for $a\ge0$, define

$$
 M(a)=\int_0^\infty e^{-at}\operatorname{sech}^{n+1}t\,dt,\qquad
 L(a)=\int_0^\infty e^{-at-nt^2/2}\,dt.
$$

The binomial tail equals the integral of the $\operatorname{Beta}(k,n+1-k)$ density up to $1/2$. This follows by differentiating the binomial upper tail in the success probability, giving [Carter and Pollard, equation (2)](https://arxiv.org/pdf/math/0508606#page=2). Substitute $t=\tfrac12\log(x/(1-x))$ in that beta integral. The resulting density is proportional to $e^{vt}\operatorname{sech}^{n+1}t$ on the line. Hence

$$
 p=\frac{M(v)}{Z(v)},\qquad
 Z(v)=\int_{\mathbb R}e^{vt}\operatorname{sech}^{n+1}t\,dt
 =\frac{2^n\Gamma(A+1/2)\Gamma(B+1/2)}{\Gamma(n+1)},
 \qquad A=\frac{n+v}2,\quad B=\frac{n-v}2.
$$

Use the normalization

$$
 C(v)=\sqrt{\frac n{2\pi}}e^{-nI(u)}Z(v).
$$

Translating the normal tail integral gives the exact comparison

$$
 \frac{p}{q_n(v)}=\frac{M(v)}{C(v)L(nw(u))}. \tag{2}
$$

We claim

$$
 \exp\left(-\frac1{6n(1-u^2)}-\frac1{12n}\right)
 \le C(v)\le C(0)<1. \tag{3}
$$

To see this, put

$$
 \rho(x)=\log\Gamma(x+\tfrac12)-x\log x+x-\tfrac12\log(2\pi),
 \qquad
 r_n=\log(n!)-(n+\tfrac12)\log n+n-\tfrac12\log(2\pi).
$$

Direct substitution yields $\log C(v)=\rho(A)+\rho(B)-r_n$. We use $0<r_n<1/(12n)$ from Robbins’s factorial bounds. The function $\rho$ is strictly concave for $x>0$, since the classical trigamma series and the midpoint bound for the strictly convex reciprocal square give

$$
 \rho''(x)=\sum_{j=0}^\infty\frac1{(x+j+1/2)^2}-\frac1x
 <\int_0^\infty\frac{dt}{(x+t)^2}-\frac1x=0.
$$

Further, $-1/(24x)\le\rho(x)<0$. Indeed, writing $s=1/(2x+1)$, the gamma recurrence gives

$$
 \rho(x)-\rho(x+1)
 =\int_x^{x+1}\log t\,dt-\log(x+\tfrac12)
 =-\sum_{j\ge1}\frac{s^{2j}}{2j(2j+1)}
 \ge -\frac{s^2}{6(1-s^2)}
 =-\frac1{24x(x+1)}.
$$

The difference is negative. Sum forward and use $\rho(x+j)\to0$ by Stirling’s formula. Concavity at the midpoint $(A+B)/2=n/2$ and $1/A+1/B=4/(n(1-u^2))$ now prove (3).

## 3. A comparison by two crossings

For $n\ge3$ and $v>0$ we show

$$
 C(0)L(v)<M(v)<L(v). \tag{4}
$$

Compare the unweighted integrands at $v=0$ using

$$
 R(t)=e^{nt^2/2}\operatorname{sech}^{n+1}t,\qquad
 (\log R)'(t)=nt-(n+1)\tanh t.
$$

The ratio $\tanh(t)/t$ decreases strictly from one to zero on $(0,\infty)$, since $\tanh t$ is strictly concave there and vanishes at zero. Thus $R$ starts at one, decreases to one minimum and then increases to infinity. Since $M(0)/L(0)=C(0)<1$, the difference between the two unweighted integrands has negative integral. It changes sign only from negative to positive on the positive half-line. Multiplying by the decreasing weight $e^{-vt}$ preserves negativity of the integral, by comparison with the weight at the crossing. This proves the upper bound.

For the lower bound set

$$
 f(t)=\operatorname{sech}^{n+1}t-C(0)e^{-nt^2/2}.
$$

Its integral vanishes and its signs are $+,-,+$ on intervals separated by two positive roots. We need the sign of its first moment. For $t\ge0$,

$$
 t\le\frac{2\sinh t+\tanh t}{3}
$$

because the derivative of the right side is $(2\cosh t+\operatorname{sech}^2 t)/3\ge1$ by the arithmetic-geometric mean inequality. Consequently

$$
 \int_0^\infty t\,\operatorname{sech}^{n+1}t\,dt
 \le\frac{2}{3n}+\frac1{3(n+1)}
 =\frac1n\left(1-\frac1{3(n+1)}\right)
 \le\frac1n\left(1-\frac1{4n}\right)<\frac{C(0)}n
$$

by (3) and $n\ge3$. The last quantity is the first moment of $C(0)e^{-nt^2/2}$ on the positive half-line. Hence $\int t f(t)\,dt<0$.

Let $\ell$ be the straight line through the values of $e^{-vt}$ at the two roots of $f$. Strict convexity gives $(e^{-vt}-\ell(t))f(t)\ge0$. The slope of $\ell$ is negative, $\int f=0$ and $\int t f<0$. Thus $\int e^{-vt}f(t)\,dt\ge\int\ell(t)f(t)\,dt>0$, proving (4).

Now $I'(u)=\operatorname{arctanh}u>u$ for $0<u<1$, so $w(u)>u$. By (2)–(4), $p>q_n(v)$. Conversely $aL(a)$ is increasing for $a>0$, as seen by substituting $s=at$. We obtain

$$
 \log\frac{p}{q_n(v)}
 < \log\frac{w(u)}u+\frac1{6n(1-u^2)}+\frac1{12n}. \tag{5}
$$

## 4. Translating the normal tail

Here $n\ge100$ and $v\ge1$. Write $a(u)=\operatorname{arctanh}u$. We use

$$
 \log\frac{w(u)}u\le \frac{u a(u)}{12},\qquad
 \log\frac{w(u)}u<\frac16. \tag{6}
$$

For the first, compare the coefficients of

$$
 \frac{w(u)^2}{u^2}=\sum_{j\ge0}\frac{u^{2j}}{(j+1)(2j+1)}
 \quad\text{and}\quad \exp\left(\frac{u a(u)}6\right).
$$

The coefficients match through degree two. At degrees four and six the exponential coefficients are at least $1/18+1/72$ and $1/30+1/108$, respectively, exceeding $1/15$ and $1/28$. For $j\ge4$, the linear term in the exponential series alone contributes $1/[6(2j-1)]\ge1/[(j+1)(2j+1)]$. For the second inequality, the positive series gives $w(u)^2/u^2\le2\log 2<e^{1/3}$, using the limit at $u=1$.

Put $T=\log(q_n(v-c)/q_n(v))$. The normal hazard $\phi(z)/Q(z)$ is at least both $z$ and $\sqrt{2/\pi}$ for $z\ge0$. Indeed $Q(z)/\phi(z)=\int_0^\infty e^{-zt-t^2/2}\,dt$ decreases from $\sqrt{\pi/2}$ and is at most $1/z$ when $z>0$. Integrating the first hazard bound and using $I'=a$ gives

$$
 T\ge n\big(I(u)-I(u-c/n)\big)
 \ge c\,a(u-c/n)\ge c\,a(u)-\frac{c^2}{n(1-u^2)}. \tag{7}
$$

Also $w'(u)=a(u)/w(u)\ge1$ since $(a^2-w^2)'=2a(a'-1)\ge0$ and both vanish at zero. Thus the second hazard bound yields $T\ge c\sqrt{2/(\pi n)}$.

We check that $T$ exceeds (5) in every case.

**Small positive $v$.** If $1\le v\le5$ then $u\le1/2$. Since $a(u)\le u/(1-u^2)$, the right side of (5) is at most $25/(9n^2)+11/(36n)<0.34/n$. The second hazard bound gives $T>0.7/n$ for $n\ge100$.

**Middle range.** By (5)–(7) it suffices that

$$
 (c-u/12)a(u)>
 \frac{0.178}{n(1-u^2)}+\frac1{12n}, \tag{8}
$$

since $1/6+c^2<0.178$. For $v\ge6$ and $u\le1/2$, the left side is at least $(c-1/24)6/n>0.37/n$, while the right side is below $0.321/n$.

For $u\ge1/2$ and $n-v\ge5$, the left side is at least $(c-u/12)(u+u^3/3)$. This polynomial is concave on $[1/2,1]$ since its second derivative is $2cu-1/6-u^2/3<0$. Its endpoint values both exceed $0.026$. The right side is at most $0.178/(5\cdot1.5)+1/1200<0.025$.

**Extreme tails.** The remaining values of $j=n-v=2(n-k)+1$ are $1,3$. For $j=1$ the right side of (5) is less than $1/6+1/(6\cdot1.99)+1/1200<0.252$. For $j=3$ it is less than $1/6+1/(18\cdot1.97)+1/1200<0.196$. Meanwhile (7) gives

$$
 T\ge\frac c2\log\left(\frac{2n}{j+c}-1\right).
$$

For $j=1$ this exceeds $5c/2$, and for $j=3$ it exceeds $2c$, using $n\ge100$ and $e<11/4$. These comparisons finish (1) for $n\ge100$.

## 5. Finite integer certificate

The remaining off-center cases are $2\le n\le99$ and $(n+1)/2<k\le n$. There are $\sum_{n=2}^{99}\lfloor n/2\rfloor=2450$ of them. The following verification is part of the proof. With Python 3.9 or newer and only the standard library, run

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

[verify.py](verify.py) sums binomial coefficients exactly. It compares the resulting tail with outward-rounded intervals for $q_n(v)$ and $q_n(v-c)$. At $(10,10)$ it instead checks

$$
 q_{10}(9-0.1035972832220)<2^{-10}<
 q_{10}(9-0.1035972832222).
$$

Since $q_n$ decreases, this proves the claimed exceptional bracket. The [recorded run](verify.txt) passed every comparison.

Here are the details justifying the intervals. The program works at scale $S=2^{288}$ and represents translations in units of $1/M$, $M=10^{13}$. With $x=nM$, $y=Mv-\mathrm{shift}$ and $f(t)=t\log t$, it forms

$$
 D=\frac{f(x+y)+f(x-y)-2f(x)}{2M}=nI(y/x),\qquad
 q_n(y/M)=\frac12-\sqrt{D/\pi}\int_0^1 e^{-Dt^2}\,dt .
$$

- Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ uses 100 alternating terms per arctangent. Each floor costs less than one scale unit, and the positive remainder is bounded by $5^{-201}/201<1/S$.
- For logarithms, extracting powers of two reduces the argument to $[1,2]$. The first 100 odd terms in $2\operatorname{arctanh}z$, $0\le z\le1/3$, give the logarithm with omitted tail at most $2\cdot3^{-201}/(1-1/9)<1/S$. Again 101 scale units suffice for all term roundings and the tail.
- Each integral is evaluated at the two bounding values of $D$, reversing their order since the integral decreases. Taylor's theorem bounds the integrand below at odd order 319 and above at even order 320. Term magnitudes are rounded in both directions by integer division. Integration of each monomial supplies the divisor $2j+1$.
- Integer square roots bound $\sqrt{D/\pi}$, adding one unit to the upper value. The lower bound for the integral is checked positive before multiplication. The program uses integer cross-comparisons and verifies the expected case counts.

The interval routines adapt those in the [two-by-two tables verifier](../hypergeometric-intersection/verify.py), with a different scale, truncation orders and argument reduction for rational translations. The analytic arguments are independent of the table manuscript. See the [source review](sources.md) for prior results and limitations of the novelty search.


## 6. Uniform limit for the error curves

[Section 3 of the source](https://arxiv.org/html/1110.3627v3#S3) asks about convergence of the curves in Figure 2. Define

$$
 d(u)=\frac{\log(w(u)/u)}{a(u)}\quad(0<u<1),\qquad d(0)=d(1)=0.
$$

By (6) this defines a continuous function. Then

$$
 \max_{n/2<k\le n}|\Delta_{n,k}-d((2k-1-n)/n)|\longrightarrow0.
$$

To prove this, take any sequence with $n\to\infty$ and $u=v/n\to u_0$. It suffices to show $\Delta_{n,k}\to d(u_0)$ in each such case by compactness. Write $\delta=\Delta_{n,k}\le0.1036$ and

$$
 H=\log(p/q_n(v))=\log(q_n(v-\delta)/q_n(v)).
$$

If $0<u_0<1$, (3)–(4) imply $C(v)\to1$ and $M(v)/L(v)\to1$. Whenever $t/n$ tends to a strictly positive constant, $tL(t)\to1$ by dominated convergence after scaling the integration variable by $t$. Thus (2) gives $H\to\log(w(u_0)/u_0)$. On the other hand, the same normal tail representation gives

$$
 H=n\big(I(u)-I(u-\delta/n)\big)
   +\log\frac{L(nw(u-\delta/n))}{L(nw(u))}=\delta a(u_0)+o(1),
$$

by the mean value theorem and boundedness of $\delta$.

If $u_0=1$, the upper bound (5) is bounded since $n-v\ge1$. Applying (7) with $\delta$ in place of $c$ gives $H\ge \delta a(u-\delta/n)$, so $\delta\to0$. If $u_0=0$, exclude the trivial cases $v=0$. Now (5)–(6) give $H=O(u^2+1/n)$. The same two hazard bounds used in (7) yield

$$
 H\ge\delta\max\big((1-0.1036)u,\sqrt{2/(\pi n)}\big)
$$

because $v\ge1$. Again $\delta\to0$.

The horizontal coordinate in Figure 2 is $Q^{-1}(p)/\sqrt n=w((v-\delta)/n)$, uniformly close to $w(u)$ by uniform continuity. The plotted heights are $10\delta$. The points therefore converge uniformly to the graph of $10d(w^{-1}(x))$ on $[0,\sqrt{2\log2}]$. More precisely the maximum vertical discrepancy at the plotted abscissae tends to zero, and those abscissae become dense with mesh tending to zero since the $u$ grid has spacing $2/n$. Linear interpolation with constant extension to the endpoints converges uniformly as well.

The interior profile agrees with the correction of [Györfi, Harremoës and Tusnády, pp. 5–6](https://arxiv.org/pdf/1205.1005#page=6) after changing from Bernoulli to Rademacher units. We give the full-range argument here to cover the two endpoints and all intermediate sequences.
