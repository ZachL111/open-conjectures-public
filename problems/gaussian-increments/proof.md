# When do Gaussian increments order binomial and Poisson probabilities?

**Unrefereed preprint · 17 December 2026 · Candidate disproof and sharp replacement**

[Harremoës and Tusnády, Conjecture 7, p. 5](https://arxiv.org/pdf/1202.1125#page=5)
predict an increasing and a decreasing ratio. As printed, *both claims
fail for binomials*. The decreasing-ratio claim also fails for Poisson.
We locate all indices where a failure is possible and prove strict
monotonicity at all others. We also classify the comparisons that
survive for sums of independent Bernoulli variables with unequal
success probabilities. The interior proof is analytic. One boundary
comparison uses an [integer interval calculation](verify.py).

## 1. Definitions and result

Write $p_k$ for the masses of $\mathrm{Bin}(n,p)$ with $0<p<1$ or
$\mathrm{Pois}(\lambda)$ with $\lambda>0$. For a real argument $x$ in
the support interval put

$$
D(x)=
\begin{cases}
x\log\frac{x}{np}+(n-x)\log\frac{n-x}{n(1-p)}, &\text{binomial},\\
x\log(x/\lambda)+\lambda-x,&\text{Poisson}.
\end{cases}
$$

Zero times its logarithm means zero. Let $G(x)$ be the square root of
$2D(x)$ with the sign of $x$ minus the mean. Define $F_k=\Phi(G(k))$
using the standard normal distribution function. Use $F_{-1}=0$ and
$F_{n+1}=1$ for the binomial right endpoint, as in
[the source, p. 3](https://arxiv.org/pdf/1202.1125#page=3).
Put $\Delta_k=F_{k+1}-F_k$ and

$$
 A_k=\frac{\Delta_k}{p_k},\qquad B_k=\frac{\Delta_{k-1}}{p_k}.
$$

The conjecture says $1/A_k$ increases and $1/B_k$ decreases.

**Proposed theorem.** At every adjacent pair $i,i+1$ of support points,

* $A_i>A_{i+1}$ for Poisson, and also for binomial except possibly $i=n-2$.
* $B_i<B_{i+1}$ for both distributions except possibly $i=1$.

Each exception is necessary for every binomial size $n\ge2$, and the
second also for Poisson. For $n=1$ the two strict comparisons hold.

**Corollary.** For $2\le i\le n-3$ in the binomial case and $i\ge2$
in the Poisson case, the probabilities assigned by the normal law to
consecutive signed-root intervals satisfy

$$
 \frac{\Delta_{i+1}}{\Delta_i}<\frac{p_{i+1}}{p_i}<\frac{\Delta_i}{\Delta_{i-1}}.
$$

In particular these normal interval probabilities are strictly log-concave
at every such index. This follows by rearranging the two comparisons.

**Counterexample.** Let $s$ be the Poisson mean or the binomial success
probability with $n\ge2$ fixed. As $s\downarrow0$, $D(0)\to0$,
$D(1)=\log(1/s)+O(1)$, and $\Delta_0\to1/2$. The normal tail bound gives

$$
 0<\Delta_1<1-F_1\le\frac{e^{-D(1)}}{\sqrt{4\pi D(1)}}=o(s).
$$

But $p_2/p_1$ is asymptotic to a positive multiple of $s$.
Consequently $B_2/B_1\to0$. For binomials, complementing all trials
gives $A_i(p)=B_{n-i}(1-p)$ and so also reverses the proposed
$A_{n-2},A_{n-1}$ comparison near $p=1$. These failures are consistent
with the weaker Gaussian intersection inequalities.

For instance, in **both** families one may take $p_1/p_0=z=2^{-100}$.
Indeed $D(1)=D(0)-\log z-a$, with $a=(n-1)\log(n/(n-1))\le1$ or $a=1$
for Poisson. Thus $D(1)>67$, $1-F_1<z/10$ and $\Delta_0>2/5$.
Since $p_2/p_1\ge z/4$, this gives $B_2<B_1$.

## 2. A differential estimate in the interior

Take real $x,y=n-x>0$. In the Poisson case use the convention
$1/y=0$ and drop terms involving a second margin. Write $L=D'(x)$,
so $L'=1/x+1/y$. Define

$$
 e(L)=\frac1L-\frac1{e^L-1},\qquad
 c=\frac{1-e(L)}2,\qquad
 d=\begin{cases}1/3,&L\ge0,\\1/2,&L<0.\end{cases}
$$

We use continuous limits at zero for all removable singularities.
In particular $e(0)=1/2$.

**Lemma.** For $f(x)=\Phi(G(x))'$,

$$
 -(\log f)'=L+Q,\qquad
 Q=\frac{L}{2D}-\frac{L'}L\ \ge\ \frac{c}{x}-\frac{d}{y}.
 \tag{1}
$$

The identity follows from $G'=L/G$. Taylor expansion gives smoothness
at the mean since $D''>0$. For the inequality put $s=x/n$ and
$V=xy/n$. In the Poisson case use $s=0,V=x$. With $h>0$ and
$J(h)=h-1+e^{-h}$, direct substitution gives

$$
 D/V=I_s(L)=
 \int_0^L \frac{1-e^{-u}}{1-s+s e^{-u}}\,du.
$$

For each nonzero $L$, $1/I_s(L)$ is concave in $s\in[0,1]$.
Indeed after reversing the integral for $L<0$ the numerator is positive
and the denominator affine positive. Differentiating twice gives
$2(I_s')^2\le I_s I_s''$ by Cauchy–Schwarz.

When $L=h>0$, bounding the reciprocal below by its chord gives

$$
 Q\ge \frac{h/(2J(h))-1/h}{x}
       -\frac{1/h-h/(2J(-h))}{y}.
$$

The first numerator is at least $(1-e(h))/2$ because
$(1-e^{-h})^2\ge h^2 e^{-h}$, a consequence of
$2\sinh(h/2)\ge h$. The second is at most $1/3$ by
$2(3-h)(e^h-1-h)\le 3h^2$, which follows by series expansion.

When $L=-h<0$, use the upper tangent at $s=1$ for the reciprocal.
Here $I_1(-h)=J(h)$ and $I'_1(-h)=\int_0^{-h}(e^u-1)^2\,du=-J(h)+(1-e^{-h})^2/2$. It follows that

$$
 Q\ge \frac{1/h-h(1-e^{-h})^2/(4J(h)^2)}{x}
       -\frac{h/(2J(h))-1/h}{y}.
$$

The second numerator is at most $1/2$ by $2\tanh(h/2)\le h$.
The first is at least $e(h)/2=(1-e(-h))/2$. For this last fact clear
denominators and set $X=e^h$. The desired inequality is

$$
 2((h-1)X+1)^2(X-1+h)-h^2(X-1)^3\ge0.
$$

The coefficients of $h^j/j!$ vanish through degree five, then for
$j=6,\ldots,11$ they are $60,560,3416,17472,81540,359568$.
For $j\ge12$ the three exponential terms have nonnegative coefficients
separately, as seen from the expansion

$$
 (h^2-4h+2)X^3+(2h^3-3h^2+10h-6)X^2
 +(h^2-8h+6)X+h^2+2h-2.
$$

This proves (1).

## 3. Comparing a moving unit interval

For real $m\ge1$ with $\ell=n-m\ge2$, write $x=m+t$, $y=\ell-t$
for $0\le t\le1$. Continue to omit the second margin in the Poisson
case. The quantity to control is $M(m)=\int_0^1 f(m+t)\,dt$.
Write $e=e(L)$ and put

$$
 U(t,L)=\frac1L\left(t-\frac{e^{Lt}-1}{e^L-1}\right).
$$

Then $U(0,L)=U(1,L)=0$ and $\partial_t U-LU=e-t$ at fixed $L$.
We will need the bounds

$$
 0\le U\le \min(1/4,et),\qquad U_L\ge -U/4.
 \tag{2}
$$

Indeed let $R$ have density proportional to $\exp(Lr)$ on $[0,1]$.
Then $e=\mathbb E(1-R)$ and direct integration gives
$U=\mathbb E[\min(t,R)-tR]$, which proves the first bounds.
The weight $(\min(t,r)-tr)/(1-r)$ increases weakly in $r$, so the
mean of $R$ under weighting by $\min(t,R)-tR$ is at least its mean
under weighting by $1-R$. This follows by nonnegative covariance.
Since differentiating in $L$ centers $R$, this gives
$U_L\ge-U\operatorname{Var}(R)/e$.

To see $4\operatorname{Var}(R)\le e$, it suffices by reflection to
consider $L>0$, where $e\le1/2$. Use
$\operatorname{Var}(R)=1/L^2-e^L/(e^L-1)^2$.
Multiplying the difference by $L^2(e^L-1)^2$ gives

$$
 (L-4)e^{2L}+(3L^2-2L+8)e^L+L^2+L-4.
$$

Coefficients vanish through degree three and those of $L^j/j!$
for $j\ge4$ are $2^{j-1}(j-8)+3j^2-5j+8>0$.

Define $H=(1/(2m)+1/(4\ell))U(t,L)$, where $L$ now depends on $t$.
By (2), $0\le H<1$. Because the derivative of $Hf$ integrates to zero,

$$
 -\frac{M'(m)}{M(m)}
 =\frac1{M(m)}\int_0^1 f(m+t)\big[(1-H)(L+Q)+H'\big]\,dt.
$$

Use $L=\log x-\log y-\theta$ with $\theta=\log(p/(1-p))$,
or $L=\log x-\theta$ with $\theta=\log\lambda$ for Poisson.
We claim the bracket is strictly greater than

$$
 \log m+\frac1{2m}-\frac3{40m^2}
 -\left(\log\ell+\frac1{2\ell}-\frac1{12\ell^2}\right)-\theta .
 \tag{3}
$$

Insert (1), $H'=(1/(2m)+1/(4\ell))(LU+e-t+U_L(1/x+1/y))$,
and subtract (3). The remainder is bounded below by the sum of

$$
 \log(1+t/m)-\frac{t}{2m}-\frac{t}{2mx}+\frac3{40m^2}
 +\frac{2et-(1-e)U+2U_L}{4mx}
 \tag{4}
$$

and, for the binomial,

$$
 \log(\ell/y)-\frac{t}{2\ell y}-\frac1{12\ell^2}
 +\frac{1/2-d}{y}(1-H)
 +\frac{e-t-cU/x+U_L/x}{4\ell}
 +\left(\frac1{2m}+\frac1{4\ell}\right)\frac{U/2+U_L}{y}.
 \tag{5}
$$

By (2), the last numerator in (4) is at least
$2et-(3/2-e)et\ge0$. Thus (4) exceeds or equals

$$
 \log(1+z)-\frac z2-\frac{z}{2m(1+z)}+\frac3{40m^2},\qquad z=t/m.
$$

Its minimum occurs at an endpoint since the derivative in $z$
has the sign of $1-z^2-1/m$. At zero the expression is positive.
At $z=1/m$ it is a strictly concave function of $z$ on $[0,1]$,
vanishing at zero and positive at one since $\log2>0.69$.

In (5), the first two terms sum to at least $t/(2\ell)$ since $y\ge1$.
The last term is nonnegative. The numerator in the penultimate term
is at least $e-7t/4$ by (2) and $x\ge1$.
If $L<0$, use $e\ge1/2$ to absorb $1/(12\ell^2)$.
If $L\ge0$, use $(1/2-d)(1-H)/y\ge1/(12\ell)$ instead.
Thus (5) is strictly positive, with an excess at least $1/(24\ell)$
in both cases.

Integrate from $m=i$ to $m=i+1$, where $i\ge1$ and in the
binomial case $i+1\le n-2$. For $b\ge1$,

$$
 \frac3{40b(b+1)}
 < \int_b^{b+1}(\log z+1/(2z))\,dz-\log(b+1)
 <\frac1{12b(b+1)}.
$$

Indeed the middle expression equals
$\sum_{r\ge1} u^{2r}/(2r+1)$ for $u=1/(2b+1)\le1/3$.
The first two terms suffice below and geometric summation above.
Hence the integral of (3) is at least
$\log(i+1)-\log(n-i)-\theta=\log(p_i/p_{i+1})$,
with the usual omission in the Poisson case.
This proves $A_i>A_{i+1}$ in the indicated range. For binomials it
also gives $A_i/A_{i+1}\ge\exp(1/(24(n-i)))$ by the excess in (5).
Reflection gives $B_i<B_{i+1}$ for $2\le i\le n-2$.
At a fixed such $i$, let $n\to\infty$ with $p=\lambda/n$.
The masses and signed roots converge to their Poisson counterparts.
The reflected factor is at least $\exp(1/(24(i+1)))$, so strictness survives.

## 4. Boundary comparisons

Write $z=p_1/p_0$, so $z=np/(1-p)$ or $z=\lambda$.
For $n\ge2$ or Poisson put $a=(n-1)\log(n/(n-1))$ or $a=1$.
Then $D(1)-D(0)=-\log z-a$ and $\log2\le a\le1$.

First, $B_0<B_1$ is equivalent to $F_1>(1+z)F_0$. When
$G(1)\ge0$ this follows from $F_0<e^{-D(0)}/2=p_0/2$.
When $G(1)<0$, we have $z>1$ and
$F_1/F_0>\exp(D(0)-D(1))\ge 2z>1+z$.
Here we used the strict decrease of
$T(D)=e^D\Phi(-\sqrt{2D})$ on $D\ge0$, immediate from
$T(D)=\int_0^\infty e^{-u}/\sqrt{4\pi(D+u)}\,du$.
Reflection handles $A_{n-1}>A_n$. For $n=1$, $F_1>1/2$ and
$F_0<p_0/2$ suffice for both claims by reflection.

It remains to prove $A_0>A_1$ for binomials with $n\ge3$ and
for Poisson, equivalently

$$
 (1+z)F_1> F_2+zF_0. \tag{6}
$$

For $z\le1/64$, $G(1)>0$ and $D(1)\ge-\log z-1>3$.
Thus $1-F_1<e z/\sqrt{12\pi}<0.46z$. Using
$F_2\le1$ and $F_0<1/2$ proves (6).

For the rest, put $r=1/n$ or $r=0$ for Poisson. For $0\le r\le1/3$
and $i=0,1,2$ define

$$
 D_i=\frac{\log(1+rz)}r+i\log(i/z)+(1/r-i)\log(1-ri)
$$

using limits at $r=0$. Use the sign of $i-z/(1+rz)$ to form
$G(i)$ and $F_i$. Each $F_i$ increases weakly in $r$ and decreases
weakly in $z$. In fact for $b=z/(1+rz)$ and
$h(v)=-v-\log(1-v)$,

$$
 z\partial_z D_i=b-i,\qquad
 r^2\partial_r D_i=h(ri)-h(rb).
$$

The signs and continuity at zero divergence give both assertions.

**Large parameters.** For $z\ge16$ all three signed roots are negative.
We have $D_1-D_2=\log z-C$, where, writing $k=n-1$,

$$
 C=2\log 2-1+\log(1+1/k)+1-(k-1)\log(k/(k-1)).
$$

The Poisson value is $2\log2-1$. For $k\ge2$,
$\log(1+1/k)\ge3/(4k)$ by the quadratic bound on the logarithm
and $1-(k-1)\log(k/(k-1))\ge1/(2k)$ by expanding $-\log(1-1/k)$.
Consequently $C\ge0.38+1.25/k$ and $C<2$.
For $n=3$, $C=\log3$.

| Range of $n$ | $d$ below $D_2$ at $z=16$ | $c$ below $C$ |
|---|---:|---:|
| 3 | 0.27 | 1.09 |
| 4 | 0.89 | 0.79 |
| 5–6 | 1.48 | 0.63 |
| 7–10 | 2.48 | 0.51 |
| 11 and above, also Poisson | 3.90 | 0.38 |

The table uses the smallest $n=N$ in each group to lower-bound
$D_2$, by the derivative formula above. In each row,

$$
 (16/(1+16/N)-2)(2.77-c)>d,\qquad
 e^{-2c}\left(1+\frac{2.78-c}{d}\right)<(19/20)^2.
$$

The [verifier](verify.py) bounds the logarithms in these checks
by series and uses the first twelve terms for $\exp(2c)$.
Since $\log16$ lies between $2.77$ and $2.78$ and
$\partial D_2/\partial\log z=b-2\ge16/(1+16/N)-2$, it follows that
$(\log z-C)/D_2\le(2.78-c)/d$ on the whole ray.
The integral for $T$ above implies
$T(D_2)/T(D_1)\le\sqrt{D_1/D_2}$. Thus

$$
 F_2/F_1\le z e^{-C}\sqrt{D_1/D_2}<19z/20,
 \qquad z F_0/F_1<e^{-a}\le1/2,
$$

which proves (6) there.

**Compact parameters.** The remaining calculation covers every real
pair $(r,z)\in[0,1/3]\times[1/64,16]$. On a rectangle
$[a,b]\times[c,d]$, monotonicity reduces (6) to the sufficient condition

$$
 (1+c)F_1(a,d)>F_2(b,c)+dF_0(b,c).
$$

The function `cells` in [verify.py](verify.py) checks this condition by
lower and upper integer bounds. Starting from ten dyadic strips in $z$,
it bisects any inconclusive rectangle in one coordinate and checks both
closed halves. The output records 2,293 successful rectangles, maximum
depth 14. This is a covering argument, so no interpolation from a grid
of sample points is required.

All directed bounds use scale $2^{150}$. After range reduction by powers
of two the logarithm series is $2\sum_{j\text{ odd}} v^j/j$ for
$0\le v\le1/3$. The tail starting at exponent 111 is less than one
unit at this scale by geometric summation. Machin's identity and two
55-term alternating arctangent series bound $\pi$, with 55 rounding
units and one tail unit. The identity

$$
 \Phi(\pm\sqrt{2D})=\frac12\pm\sqrt{D/\pi}\int_0^1e^{-Du^2}\,du
$$

allows the use of integer square roots and Taylor polynomials of degrees
109 and 110 in $Du^2$, respectively below and above the exponential by
Taylor's theorem. The integral decreases with $D$, so its bounds use
the opposite ends of the divergence interval from the square root.
Every accepted comparison uses strict separation after rounding.
This completes the proposed proof.

## 5. A classification for unequal Bernoulli trials

After Conjecture 7 the authors consider extending both assertions to
independent Bernoulli sums. Let $n\ge2$ with all probabilities in
$(0,1)$. In this setting **only $B_0<B_1$ and $A_{n-1}>A_n$ hold for
all parameter choices**. Each other adjacent comparison can be reversed,
using parameters that may depend on its index. In particular the
interior theorem for equal trials does not extend to all such sums.

Here $D(k)$ denotes the Cramér transform of the total count $S$ at $k$.
Multiply all success odds $a_j$ by $u>0$. Write $q_k$ for the
probability of $k$ under the tilt giving mean $k$, using limits at
the endpoints. This tilt maximizes the mass there. Indeed the mass
relative to its original value is $u^k/\mathbb E u^S$, whose logarithmic
derivative in $\log u$ is $k$ minus the tilted mean. In particular
$p_k=q_k e^{-D(k)}$.

Write $z=\sum_j a_j=p_1/p_0$. If $\mathbb E S\le 1$ then
$F_1>(1+z)F_0$ as in Section 4. Otherwise the tilt to mean one has
$u<1$, so

$$
 q_1=\frac{zu}{\prod_j(1+u a_j)}
 \le\frac{zu}{1+zu}<\frac{z}{1+z}.
$$

The decrease of $T$ now gives
$F_1/F_0>\exp(D(0)-D(1))=z/q_1>1+z$. This proves the stated
$B$ comparison. Reflection proves the $A$ comparison.

To reverse $A_i>A_{i+1}$ for $1\le i\le n-2$, take $i$ trials with
odds $s$, two with odds $s^2$ and all remaining trials with odds $s^6$
as $s\downarrow0$. The tilt $u=s^{-3/2}$ gives probability tending
to one at $i$, and $u=s^{-4}$ does the same at $i+2$.
Thus $q_i,q_{i+2}\to1$. For mean $i+1$, $s^2 u$ stays bounded above
and away from zero because otherwise a subsequential limiting mean
would be at least $i+2$ or at most $i$. The first group tends to
deterministic success, the last to deterministic failure and the two
middle probabilities tend to $1/2$. Hence $q_{i+1}\to1/2$.

We have $p_i\sim s^i$, $p_{i+1}\sim2s^{i+2}$ and
$p_{i+2}\sim s^{i+4}$. Therefore
$D(i+j)\sim(i+2j)\log(1/s)$ for $j=0,1,2$.
The integral formula for $T$ implies $T(D)\sim1/\sqrt{4\pi D}$.
Consequently $A_k\sim1/(q_k\sqrt{4\pi D(k)})$ for $k=i,i+1$ and

$$
 \frac{A_{i+1}}{A_i}\ \longrightarrow\ 2\sqrt{\frac{i}{i+2}}>1.
$$

For $i=0$ take the strict reversed comparison in Section 1 for two
identical trials near success probability one. If $n>2$, append $n-2$
trials of odds $\epsilon$ and let $\epsilon\downarrow0$. The first
three masses converge to the two-trial values, as do the corresponding
$q_k$. Indeed $q_0=1$, the mean-one tilt converges by continuity and
strict monotonicity, and $u=\epsilon^{-1/2}$ gives mass tending to
one at two. The signed roots converge since the limiting mean is
strictly between one and two. Thus the reversal persists. Reflecting
these examples proves the assertion for each remaining $B$ comparison.

