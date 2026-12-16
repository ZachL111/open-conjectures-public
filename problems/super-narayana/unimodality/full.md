# Unimodality within a super q-Narayana entry

2026-12-15 · **Candidate solution of Conjecture 1.** The following argument uses exact finite computations. It has not received independent review or formal verification. Numerical constants given as decimals are rational bounds.

See also the [strict version](strict.md), its single exceptional triple and the accompanying [interval checks](analytic.log).

## Statement, prior work and strategy

Let $[j]=1+q+\cdots+q^{j-1}$, $[j]!=\prod_{a=1}^j[a]$, and $G(L,K)=[L]!/([K]![L-K]!)$, zero for $K$ outside $[0,L]$. For integers $m,k,l\ge0$, put $r=k+l$ and $n=m+r$. We claim the coefficients of

$$
F=F(k,l;m)=\frac{[2m]![r]![n]!}{[m]![k]![l]![m+k]![m+l]!}
$$

are unimodal. Equivalently, $[q^j](1-q)F\ge0$ for $1\le j\le\lfloor d/2\rfloor$ where $d=m^2+2kl$. The polynomial and its symmetry are [Rodelet–Causse and Tevlin, equation (87), Proposition 15 and §6.4](https://arxiv.org/pdf/2505.09821#page=18), hereafter RT. This is their first conjecture.

[Qin's proof for the super Catalan polynomials](https://arxiv.org/pdf/2611.38062), especially §§2–3, motivated the use of a tilted Fourier integral for adjacent coefficients, an annular maximum-modulus argument, and exact checks below a threshold. We use [Warnaar and Zudilin, Proposition 2](https://arxiv.org/pdf/1003.1999#page=4) for nonnegative coefficients of the super Catalan factors. Our argument does not require their unimodality. The reductions and estimates below were derived for this problem. The key combination is the common center in RT (110), the transfer of Fourier bounds via RT (117), and estimates of the local phase relative to the actual variance. This keeps the remaining finite computation within a three-parameter range that can be checked directly.

## 1. Reductions

For $k\ge m$, [RT, Proposition 14, (110)](https://arxiv.org/pdf/2505.09821#page=21) gives

$$
F(k,l;m)=\sum_{s=0}^{k-m}q^{s(s+m)}F(s,k-m-s;m)\,G(2k+l-s,2k).
$$

Terms with $s>l$ vanish. The degree of the unshifted product plus twice the shift equals

$$
m^2+2s(k-m-s)+2k(l-s)+2s(s+m)=d.
$$

Thus these summands are centered at $d/2$. Nonnegative symmetric unimodal polynomials are closed under multiplication, by writing each as a nonnegative sum of shifted intervals $[a]$ with common midpoint and convolving intervals. Gaussian unimodality is classical, for instance [O'Hara (1990)](https://doi.org/10.1016/0097-3165(90)90018-R). By symmetry and induction on $n$ we only need

$$
1\le k\le l<m.
$$

Indeed zero indices give $G(2m,m)$, and otherwise the new total parameter $k$ in the identity is strictly less than $n$.

Write $T_i=[2m]![2i]!/([m]![i]![m+i]!)$. In the reduced range, [RT, Proposition 16, (117)](https://arxiv.org/pdf/2505.09821#page=23) gives

$$
F=\sum_{i=0}^k q^{i(i+m)} T_i G(r,2i)G(r-2i,k-i).
$$

All factors have nonnegative coefficients. For $q>0$ and $|z|=q$ it follows by the triangle inequality that

$$
\frac{|F(z)|}{F(q)}\le\max_{0\le i\le m}\frac{|T_i(z)|}{T_i(q)}. \tag{1}
$$

For $m<200$ the exact computation in §8 checks the reduced range. Assume $m\ge200$ below.

## 2. The midpoint tilt

Let $a_j=[q^j]F$. At $q=e^{-\lambda}$ put probability $a_jq^j/F(q)$ on $j$ and denote the resulting random variable by $X$. The mean decreases continuously from $d/2$ to zero as $\lambda$ goes from 0 to infinity, with derivative $-\operatorname{Var}X<0$. For each target $j$ choose $\lambda>0$ with $\mathbb EX=j-1/2$. Use

$$
M=1/\lambda,\quad u=m/M,\quad H=\min(m,M),\quad x=\lambda H,\quad E=\operatorname{Var}X/H^2.
$$

We may assume $M\ge25$. In fact a useful factorization is

$$
F=G(r,k)\frac{\prod_{a=m+k+1}^{2m}(1-q^a)\prod_{a=m+l+1}^{n}(1-q^a)}
{\prod_{b=1}^m(1-q^b)}. \tag{2}
$$

After writing $G(r,k)$ as a ratio, the two denominator lists give $\mathbb EX\le2\sum_{b\ge1} b/(e^{b/M}-1)\le (\pi^2/3)M^2$ by decreasing-function integration. For $M<25$ it suffices to treat $j\le2057$. Let $p(t)$ be the partition numbers, zero for negative arguments. The coefficients of $\prod_{b\ge2}(1-q^b)^{-1}$ are $p(t)-p(t-1)$. Multiplying by the factors $(1-q^a)$ for $a>m$ needed to get $(1-q)F/G(r,k)$ removes at most $3\sum_{a>m}(p(t-a)-p(t-a-1))=3p(t-m-1)$ from coefficient $t$, since each length occurs at most three times. This follows inductively through the stated cutoff, as each intermediate coefficient remains between zero and its starting value whenever this cumulative bound holds. The routine **low** in **core.py** checks $p(t)-p(t-1)\ge3p(t-201)$ through 2057. Multiplication by $G(r,k)$ preserves nonnegativity there.

Set $\theta=s/H$ and $\phi=\mathbb E e^{i\theta(X-\mathbb EX)}$. By coefficient extraction the sign of $a_j-a_{j-1}$ is the sign of

$$
I=\sqrt E\int_0^{\pi H}
\left(\cos(\theta/2)\Re\phi+\coth(\lambda/2)\sin(\theta/2)\Im\phi\right)\,ds. \tag{3}
$$

Indeed the extra multiplier is $(1-q e^{i\theta})e^{-i\theta/2}/(1-q)$. We have $(\lambda/2)\coth(\lambda/2)\le1.01$ since $M\ge25$. The absolute integrand before the factor $\sqrt E$ is at most $(1+1.01s/x)|\phi|$, or $\sqrt{1+(1.01s/x)^2}|\phi|$.

## 3. Variance bounds

Put

$$
h(y)=\tfrac y2\coth(y/2),\qquad f(y)=\left(\frac{y}{2\sinh(y/2)}\right)^2
$$

with their continuous values at zero. For a pair $(1-q^a)/(1-q^b)$ with $a\ge b>0$, its contribution to $E$ is $(f(b/M)-f(a/M))/x^2$ by logarithmic differentiation. We use

$$
0\le-f'(y)=2f(y)(h(y)-1)/y\le y/6,\quad
1-y^2/12\le f(y)\le1-y^2/12+y^4/240.
$$

Here $h(y)\le1+y^2/12$ follows by multiplying by $\sinh(y/2)$ and comparing Taylor coefficients. Integrate the derivative bound for the lower estimate. For the upper estimate multiply by $2(\cosh y-1)/y^2$ and compare even coefficients, which are nonnegative beyond the constant term. Hence the variance is bounded above by its untilted value for each such pair.

We can pair the factors in $F$ as $T_0$, $G(r,k)$ and $k$ additional ratios $(1-q^{m+l+i})/(1-q^{m+i})$ for $1\le i\le k$, using (2). In particular its variance dominates that of $T_0$. At zero tilt each pair contributes $(a^2-b^2)/12$. The first two blocks each contribute at most $m^2(2m+1)/12$, the third at most $8m^3/12$. Thus the variance is at most $1.01m^3$ and, if $H=m$, the tilt satisfies $x\ge1/(2.02m^2)$ by the mean displacement of at least $1/2$. For $H=M$ we also use $E\le 2\sum_{b\ge1}f(b/M)\le6.6M$, by (2) and $\int_0^\infty f(y)\,dy=\pi^2/3$.

For $T_i$ pair lengths $b=1,\ldots,m$ with $a=i+b$ if $b\le i$ and $a=m+b$ otherwise. Its untilted variance divided by $m^3$, with $z=i/m$, equals

$$
(2+2z^3-z-z^2)/12+(1+z^2-z)/(12m),
$$

between $.12$ and $.168$ by elementary differentiation. For $u\le1$, its tilted variance divided by $m^3$ drops by at most

$$
u^2\sum_{a=m+1}^{2m}a^4/(240m^5)<.027u^2
$$

since the numerator lengths are distinct and at most $2m$ (use $((2+1/m)^5-1)/1200$). The latter expression is less than $.0262$ for $m\ge200$. Consequently $E\ge .14m$ for $F$ by using $i=0$. The corresponding $E$ for $T_i$ is at least $.09m$, or $.10m$ if $u\le.75$.

For $u\ge1$ write $J_2(v)=\int_0^v f(y)\,dy$ and $K(v)=2J_2(v)-J_2(2v)$. The $T_0$ bound gives $E\ge MK(u)-2$ by monotonicity of $f$. The function $K$ is increasing. The following lower bounds follow from

$$
\pi^2/3-J_2(v)=\sum_{b\ge1} e^{-bv}(v^2+2v/b+2/b^2)
$$

by integrating the geometric series for $f$. Keeping 30 terms at these arguments bounds the remainder by $(v^2+2v+2)e^{-31v}/(1-e^{-v})$.

| $v$ | 1 | 1.04 | 1.15 | 1.4 | 2 | 2.5 | 3 | 4 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| lower bound for $K(v)$ | .144 | .160 | .210 | .348 | .796 | 1.23 | 1.65 | 2.35 | 3.04 |

Using $M\ge\max(25,200/u)$ on the resulting subintervals gives $E\ge25$ on $[1,2]$, $E\ge60$ on $[2,3]$, and $E\ge67$ and $E\ge1.6M$ on $[3,\infty)$.

## 4. A uniform bound near zero

Use the continuous phase of $\phi$ starting at zero. In each row we prove, for $0\le s\le s_0$,

$$
e^{-CEs^2}\le|\phi|\le e^{-cEs^2},\qquad
|\arg\phi|\le D x E s^3.
$$

| $u$ | $s_0$ | $c$ | $C$ | $D$ | $E_0$ used as lower bound for $E$ |
|---|---:|---:|---:|---:|---:|
| $(0,1]$ | 1 | .40 | .62 | .50 | 28 |
| $[1,2]$ | .60 | .23 | .56 | .82 | 25 |
| $[2,3]$ | .35 | .18 | .56 | 1.35 | 60 |
| $[3,\infty)$ | .30 | .27 | .73 | 2.10 | 67 |

### Pair estimates in the first three rows

Write $v$ for a length divided by $H$, $y=xv$, $t=sv$. Put $g(z)=\log(\sinh(z/2)/(z/2))$ with branch continuous along the segments used below. For each pair $a\ge b$ integrate in $v$ from $b/H$ to $a/H$. The negative log modulus, centered phase up to sign, and variance parameter of this pair are increments of

$$
g(y)-\Re g(y+it),\quad \Im g(y+it)-t g'(y),\quad -f(y)/x^2.
$$

This follows by writing $1-e^{-z}=ze^{-z/2}\exp(g(z))$ and canceling the common factors and the mean. Divide the derivative of the first quantity by the derivative of the third times $s^2$, and the derivative of the second by the derivative of the third times $xs^3$. The resulting ratios are

$$
\begin{aligned}
R_c &=\frac{A(y^2 B U+t^2 A R)}{B(y^2 A+t^2 U)},\\
R_d &=\frac{v^2 A(y^2 L U+t^2 A Z)}{B(y^2 A+t^2 U)} .
\end{aligned}
$$

In these formulas $A,B,L$ are the following series evaluated at $Y=y^2$, and $U,R,Z$ are the same three series at $Y=-t^2$, respectively.

$$
\sum_{j\ge0}\frac{Y^j}{(2j+2)!},\qquad
\sum_{j\ge0}\frac{(j+1)Y^j}{(2j+4)!},\qquad
\sum_{j\ge0}\frac{(j+1)Y^j}{3(2j+5)!}.
$$

To check the simplification, $z g'(z)=h(z)-1$, $f(y)=1/(2A)$, $h(y)-1=y^2 B/A$, $1/6-h'(y)/y=y^2 L/A$ and $\cosh y-\cos t=y^2 A+t^2 U$. The derivative numerators after multiplication by $v$ are $h(y)-\Re h(y+it)$ and $\Im h(y+it)-t h'(y)$. Substitution gives the displayed ratios. They extend by limits on the relevant boundaries.

The integer interval routine **local.py** verifies $c\le R_c\le C$ and $0\le R_d\le D$ in the first three rows. In row one $0\le y,t\le3$, $v\le3$. In rows two and three $v=y\le6,9$ respectively and $t=ys$ with $s\le615/1024,359/1024$ respectively. In the latter cases cancel $y^2$ first. Integration against the nonnegative derivative $-f'(y)/x$ in $v$ gives the pair estimates, and summation gives the assertion.

For use away from zero, the same computation gives the following additional inequalities. Here $H=m$.

* For $u\le1/4$, $v\le3$ and $s\le1.5$ we may use $c=.42$, $D=1.50$ ($y\le1,t\le4.5$).
* For $T_i$ with $u\le1$, $v\le2$, we may use $c=.45$ through $s=1.5$ and $.30$ through $s=2.5$. For $u\le.75$ the latter bound improves to $.42$.

For reproducibility, the program evaluates the three series to term 40 with exact rational arguments before rounding outwards at scale $10^{14}$. At arguments of absolute value at most 10 before squaring, twice the magnitude of term 41 is less than $10^{-14}$ for each series and later ratios are below $1/2$. The positive series are increasing. For the alternating series, write

$$
U(t)=\int_0^1(1-z)\cos(tz)\,dz,\quad
R(t)=\tfrac12\int_0^1(1-z)z^2\operatorname{sinc}(tz)\,dz,\quad
Z(t)=\tfrac13\int_0^1 z^4 R(tz)\,dz
$$

with $\operatorname{sinc}(t)=\sin(t)/t$. These give derivative bounds $1/6,1/80,1/1440$, using $|\operatorname{sinc}'|\le1/2$. The code takes both endpoints and adds half the width times the derivative bound. Nonnegative lower bounds used in interval multiplication are valid since $U\ge0$, $R=-U'/(2t)\ge0$ through $2\pi$ by monotonicity of $\operatorname{sinc}(t/2)$ there, and $Z\ge0$. At a box containing the origin, use instead the convex combinations with weights proportional to $y^2 A,t^2 U$. For $R_c$ the entries are $U,A^2R/(BU)$, and for $R_d$ they are $v^2 LU/B,v^2 A^2Z/(BU)$. Boxes are bisected until the inequalities hold or the routine reports a failure.

### The last row

For $u\ge3$ use the two lists of numerator and denominator lengths in (2) after expanding $G(r,k)$. Each list has multiplicity at most two. For a single length with $y=a/M$, expand $\log(1-e^{-y+iys})$ as a series. The log modulus change is between $s^2f(y)/2-s^4 f_4(y)/24$ and $s^2f(y)/2$. The phase change after subtracting the linear term lies between zero and $s^3 f_3(y)/6$. Here

$$
f_j(y)=y^j\sum_{b\ge1} b^{j-1}e^{-by},\quad f_2=f.
$$

These bounds are the elementary sine and cosine Taylor inequalities term by term. In the difference of the two lists the error in either direction is bounded by the larger of the two one-sided errors. Now $f_3$ decreases because $3\sinh y\le y(\cosh y+2)$ by power series. Its integral is $6\zeta(2)$, giving the phase bound $2M\zeta(2)s^3\le2.10 E s^3$. Also $f_4=6f^2+y^2 f$. The integral of $y^2 f$ is $24\zeta(4)<26$ and it is unimodal by the logarithmic derivative $(4-2h(y))/y$. Its maximum is below 20, using $f\le1$ up to 4 and $y^4e^{-y}/(1-e^{-4})^2$ beyond. Thus $\sum_{a\ge1} f_4(a/M)\le(6\pi^2/3+26)M+20<46.6M$. Since $E\ge1.6M$ and $s\le.30$, the log modulus error is at most $.23 E s^2$.

### Integrating the bounds

Use $\tau=s\sqrt E$ in (3). The real bracket there is at least $|\phi|$ times

$$
P(\tau)=.999-\frac{D^2\tau^6}{2E_0}-\frac{1.01 D\tau^4}{E_0}.
$$

This uses $\cos(\theta/2)\ge.999$ locally and $x\le1$. When $P\ge0$ use $e^{-C\tau^2}P$, and when negative use $e^{-c\tau^2}P$. In the negative case we can improve the lower bound by replacing $P$ by the larger of $P$ and $-1-1.01D\tau^4/E_0$ in row one, or $-1-1.01\cdot .51\tau^2/E_0$ in other rows. The latter uses $\sqrt{1+(1.01s)^2}\le1+1.01\cdot .51s^2$.

The routine **local** in **core.py** integrates these lower bounds on intervals of width $.01$ up to 12. It counts positive terms only up to 2, which is below $s_0\sqrt{E_0}$ in all cases, and extends the negative envelope even beyond the local interval. Beyond 12 the loss is below $10^{-6}$ by integrating $(1+\tau^4)e^{-.18\tau^2}$, for example using $\tau^2\ge144+24(\tau-12)$. The exponential bounds use $(1-z/4096)^{4096}\le e^{-z}\le(1+z/4096)^{-4096}$ with directed integer rounding. The four resulting lower bounds exceed $.96,.67,.55,.59$, respectively. In particular the local contribution is greater than $.54$.

## 5. Compact frequencies

For this and the next section use $w=M\theta$, including when $u<1$. The log modulus change of $1-q^a$ on rotation through $\theta$ in $q$ is

$$
g_w(a/M),\quad
g_w(z)=\tfrac12\log\left(1+\frac{\sin^2(wz/2)}{\sinh^2(z/2)}\right),\qquad g_w(0)=\tfrac12\log(1+w^2).
$$

Let $A_i=\log T_i(q)-\log|T_i(qe^{i\theta})|$. The following are lower bounds for $A_i/m$ uniform in $i$. They suffice for $F$ by (1).

| Range of $u$ | Range of $w$ | Lower bound |
|---|---|---:|
| $.75$ to 1 | 2.5 to 3.3 | $.150$ |
| $.75$ to 1 | 3.3 to 16 | $.205$ |
| 1 to 2 | $.60$ to 1 | $.038 w^2$ |
| 2 to 3 | $.35$ to 1 | $.100 w^2$ |
| 3 to 4 | $.30$ to $.65$ | $.140 w^2$ |
| 3 to 4 | $.65$ to 1 | $.108 w^2$ |
| 1 to 4 | 1 to 1.5 | $.043$ |
| 1 to 4 | 1.5 to 16 | $.080$ |

Here is a finite certificate of this table. For $p=i/M$ and $L(v)=\int_0^v g_w(z)\,dz$,

$$
A_i\ge M\left(L(u)-[L(2p)-L(p)]-[L(2u)-L(u+p)]\right)-\operatorname{TV}(g_w).
$$

Indeed the low sum over $1,\ldots,m$ can undershoot its integral by at most the total decreases of $g_w$. The disjoint upper sums over $i+1,\ldots,2i$ and $m+i+1,\ldots,2m$ can overshoot their integrals by at most the total increases. On the first lobe $g_w$ decreases, since $\sin z/z$ decreases through $\pi$ while $\sinh z/z$ increases. Each later lobe has a single maximum. The derivative of the logarithm of $|\sin(wz/2)|/\sinh(z/2)$ is strictly decreasing within each lobe by $w\sinh(z/2)>|\sin(wz/2)|$. Each maximum on a lobe starting at $2\pi j/w$ is bounded by $\log\coth(\pi j/w)$. Thus

$$
\operatorname{TV}(g_w)\le g_w(0)+2\sum_{j\ge1}\log\coth(\pi j/w)
\le g_w(0)+\pi w/4
$$

by decreasing-function integration and $\int_0^\infty\log\coth z\,dz=\pi^2/8$, from the odd powers in the logarithmic series. For $w\le1$ the sum including the factor two is less than $.01$ by comparison with $4\sum_{j\ge1}e^{-2\pi j}/(1-e^{-4\pi j})$.

The script **compact.py** encloses the continuous integrals using rational rectangles of width $1/400$ in $z$ through 8, and adaptively bisects $w$ in units of $.001$. It verifies the displayed inequality suffices on boxes $a\le u\le b$, $c\le p\le d$, $p\le u$ using the lower sum up to $a$ and upper sums over $[c,2d]$, $[a+c,2b]$. When these enlarged intervals overlap the upper sums are both counted. It compares to $b$ times the proposed bound plus $b\,\operatorname{TV}/200$, as $m\ge200$.

To make the elementary function arithmetic reproducible, the script uses only integers scaled by $10^{10}$. For $wz/2\le3$ it uses the monotonicity of $\operatorname{sinc}$ and $\sinh z/z$ with arguments rounded outwards. Otherwise it bounds the sine by its absolute value at the midpoint, plus or minus the distance from the midpoint. Midpoints are rounded down on a grid of $1/20000$. Reduction by multiples of $\pi$ uses $|\pi\cdot20000-62832|<1$. The nonnegative ratio inside the square in $g_w$ is rounded out to a mesh of $.0001$ before the increasing log function is applied. The logarithm uses powers of two and $\log a=2\operatorname{atanh}((a-1)/(a+1))$ for $1\le a\le2$.

For the guard of 5,000 scaled units, the series for $\operatorname{sinc}$ and $\sinh z/z$ use 21 terms for arguments of magnitude at most 4. Twice the next term is under one unit. In the recurrence the first multiplier is at most $16/6$, subsequent ones at most $.8$, so carrying a unit of rounding error per step changes the sum by under 110 units. The atanh series has ratio at most $1/9$ and the same tail bound. Its error is below 26 units including the last multiplication. The logarithm requires fewer than 16 powers of two here, so the accumulated error is still below the guard. Thus each bound is directed, including the absolute sine after multiplication by an angle at most $\pi/2+.001$. All interval comparisons in the script are exact integer comparisons.

### Larger u at compact frequencies

For $u\ge4$ use (2) directly. The Gaussian factor has normalized modulus at most one. The two numerator sums cost at most twice the tail past $m$. Extending the denominator sum to infinity costs this tail once more. It follows that

$$
\begin{aligned}
\log\frac{F(q)}{|F(qe^{i\theta})|}\ge{}&
 M\frac{\pi^2 w^2}{6(1+w^2)}-g_w(0)-\pi w/8\\
 &-M\min\left(\frac{6e^{-u}}{1-e^{-2u}},\ \frac{3w^2}2\int_u^\infty f(y)\,dy\right).
\end{aligned}
$$

The integral of $g_w$ on the positive line follows by expanding the two logarithms as $\sum_{b\ge1} e^{-bz}(1-\cos(bwz))/b$ and integrating. Only total decreases matter for the denominator. The tail uses $g_w(z)\le\log\coth(z/2)\le2e^{-z}/(1-e^{-2z})$ and $g_w(z)\le w^2 f(z)/2$. The two bounds decrease with $z$. Using $\int_4^\infty f<.484$ and $\int_5^\infty f<.251$ from §3 gives the following lower bounds after dividing by $M$.

| Range of $w$ | Lower bound |
|---|---:|
| $.30$ to $.50$ | $.54w^2$ for $4\le u\le5$ and $.86w^2$ for $u\ge5$ |
| $.50$ to 1 | $.18$ |
| 1 to 2 | $.64$ |
| 2 to 16 | $.83$ |

Here $M\ge40$ up to $u=5$ and $M\ge25$ always. On the first interval use $g_w(0)\le w^2/2$. On the other intervals use the left endpoint for $w^2/(1+w^2)$ and the right endpoint for the variation error.

## 6. Frequencies w at least 16

We establish bounds for $\log T_i(q)$ from below and $\log|T_i(qe^{i\theta})|$ from above, separately. In the table the first two numerical columns are in units of $M$.

| $u$ range | Integral lower bound | Harmonics upper bound | Lower bound for $A_i/M$ |
|---|---:|---:|---:|
| $.75$ to 1 | .620 | .456 | .145 |
| 1 to 2 | .750 | .480 | .23 |
| 2 to 4 | 1.080 | .520 | .49 |
| 4 or more | 1.250 | .590 | .55 |

Put $J(v)=\int_0^v-\log(1-e^{-y})\,dy=\pi^2/6-\sum_{b\ge1}e^{-bv}/b^2$. For $p=i/M$ we have

$$
\log T_i(q)\ge M[J(u)-J(2p)+J(p)-J(2u)+J(u+p)]-1.04-\tfrac12\log M.
$$

Indeed for the increasing-index denominator sum of the decreasing convex integrand, the trapezoid rule from $1/M$ through $u$ recovers at least half the first summand beyond the integral. The missing first interval in units of $M$ costs at most $1+\log(M+1)$, using $1-e^{-y}\ge y/(1+y)$. The first summand is at least $\log M$. The subtracted numerator sums are bounded above by their integrals. This proves the stated error for $M\ge25$.

The bracket increases with $u$ at fixed $p\le u$ by monotonicity of $J'$. At $u=p$ it equals $2J(p)-J(2p)$, also increasing. Thus for each row with lower endpoint $u_0$ it suffices to test $u=u_0$ and $0\le p\le u_0$. The routine **check_integral** in **far.py** bounds each $J$ by monotonicity on a mesh of $.001$. It uses $1.6449<\pi^2/6<1.645$ and 400 terms, with tail at most $1/400$. For the exponential at the first mesh point use the lower Taylor sum through order 7 and iterate powers rounded down with scale $10^{12}$. A mesh value misses by at most 8,001 units. In the second power series the error at power $b$ is at most $8002b$ units. Thus the weighted error including final floors is less than $10^6$ units.

For the harmonic bound put $z=e^{-1/M+i\theta}$ and

$$
S_b=\sum_{j=1}^m z^{bj}-\sum_{j=i+1}^{2i} z^{bj}-\sum_{j=m+i+1}^{2m}z^{bj}.
$$

Then $\log|T_i(z)|=\sum_{b\ge1}\Re S_b/b$. After canceling overlap, each length has multiplicity at most one in absolute value, so $|S_b|\le1/(e^{b/M}-1)\le M/b$. Geometric summation also gives

$$
|S_b|\le\frac{3+2e^{-bu}+e^{-2bu}}{2|\sin(b\theta/2)|}.
$$

The numerator bound follows by taking absolute values at endpoints $0,m,i,2i,m+i,2m$ with the denominator $|z^{-b}-1|$. Sum the smaller bound for $b=1,\ldots,25$ and use $M/25$ for the rest.

The routine **arc** in **far.py** implements this last step. It uses upper bounds $.50,.37,.14,.02$ on $e^{-u}$ respectively. Put $t=\theta/(2\pi)$. For $t\le1/50$ we have $Mt\ge16/6.29$ and $2\sin(\pi bt)\ge bt(6.28-10.4(b/50)^2)$ by the cubic Taylor bound. Otherwise split $t\le1/2$ into intervals of length $1/12000$. Use the distance of $bt$ to the nearest integer at the right endpoint minus $b/12000$, clipped below by zero, as a lower bound $a$. For the sine denominator use the minimum of $v(6.28-10.4v^2)$ at $a$ and $1/2$ by concavity. At zero only the first bound for $S_b$ is used. The script uses both the row minimum for $M$ and $Mt\ge16/6.29$. This proves the second column of estimates. Subtracting these bounds and the trapezoid error, with $M\ge200,100,50,25$ respectively, gives the last column.

## 7. Bounding the rest of the integral

We collect absolute bounds for (3) outside the local interval. To keep the calculation explicit, write $B_*(s)=1+1.01s/x$, so the absolute integrand is bounded by $\sqrt E B_*(s)|\phi|$. We use $\int_a^\infty e^{-b s^2}\,ds\le e^{-b a^2}/(2ba)$ for $a,b>0$.

### Small tilt, u at most 1

For $s=m\theta\ge2.5$ we have

$$
|\phi|\le e^{-.142m}.
$$

For $.75\le u\le1$ this is immediate from §§5–6 since $w=s/u$ and $M\ge m$. For smaller $u$ use the centered polynomial $z^{-d_i/2}T_i(z)$ where $d_i=m^2+i^2-mi$, on the sector

$$
|\log |z||\le.75/m,\qquad 2.5/m\le\arg z\le 2\pi-2.5/m.
$$

A branch exists since the sector excludes the positive ray. On either circular arc $w\ge10/3$ with the angle reflected into $[0,\pi]$. Symmetry and §§5–6 give a normalized modulus bound of $\exp(-\min(.205,.145/.75)m)$. On the radial segments the last pair estimate in §4 with $s=2.5$ gives the normalized bound $\exp(-.42\cdot .10\cdot2.5^2m)$, including zero tilt by continuity. Here normalization divides by the centered value at the positive radius. By §3 this value lies between $T_i(1)$ and $T_i(1)\exp(.168\cdot.75^2 m/2)$, integrating the variance bound twice from zero. The maximum modulus principle thus gives the claimed bound on the entire sector, using (1).

The contribution from $s\ge2.5$ is therefore bounded by $12m^{9/2}e^{-.142m}<.13$ using $x\ge1/(2.02m^2)$ and $E\le1.01m$. For $1\le s\le2.5$ we separate two cases.

* If $x\ge1/4$, use (1) and §4. On $[1,1.5]$ the exponent loss is at least $.45\cdot.09m$. On $[1.5,2.5]$ it is at least $.30\cdot.09\cdot1.5^2m$. Bounding $B_*$ by its right endpoint on each interval gives total contribution below $.02$.
* If $x\le1/4$, on $[1,1.5]$ the extended §4 estimate bounds the absolute integral by $\int_{\sqrt{28}}^\infty(1+1.515\tau^4/28)e^{-.42\tau^2}\,d\tau<.002$, using the phase to cancel $1/x$. On $[1.5,2.5]$ use the $T_i$ bound with loss $.42\cdot.10\cdot1.5^2m$ and $B_*(2.5)\le1+1.01\cdot2.5\cdot2.02m^2$, giving less than $.02$.

Here and below bounds of the form $v^a e^{-bv}$ are evaluated at the stated minimum of $v$ when $a/b$ is smaller than that minimum.

### Tilt u at least 1

Now $H=M$ and $s=w$. For $s\ge16$, §6 bounds the contribution by $5.2\sqrt{6.6M}\, M^2 e^{-cM}$ with $c=.23,.49,.55$ in the three applicable rows, by integration up to $\pi M$. This gives less than $.001,.001,.045$, respectively.

For $1\le u\le4$, use §5 on $[s_0,16]$. The bounds on $\sqrt E$ are $29,26,21$ times $\sqrt{m/200}$ for the three respective $u$ ranges $[1,2],[2,3],[3,4]$, by §3 and $\operatorname{Var}X\le1.01m^3$. For the part through 1 with lower bound $c m s^2$ for the log loss starting at $s=a$, use

$$
2.01\sqrt E\,\frac{e^{-cma^2}}{2cma}.
$$

Use $(a,c)=(.60,.038)$ in the first row, $(.35,.10)$ in the second, and both $(.30,.14),(.65,.108)$ in the third. For the remaining two intervals use

$$
\sqrt E\left(.5\cdot2.515\, e^{-.043m}+14.5\cdot17.16\,e^{-.080m}\right).
$$

Together these give less than $.43,.34,.22$ respectively.

For $u\ge4$ the first interval $[.30,.50]$ contributes at most

$$
1.51\sqrt{6.6M}\frac{e^{-.09cM}}{.60cM}<.28
$$

using $c=.54,M\ge40$ or $c=.86,M\ge25$. For the other intervals $[a,b]$ in the last table of §5, use $(b-a)\sqrt{6.6M}(1+1.01 b)e^{-cM}$ with the corresponding constant $c$. These three bounds total less than $.15$.

In every case the sum of the absolute bounds outside the local interval is less than $.54$. This proves $I>0$ and completes the analytic part.

## 8. Finite core and reproduction

The program **finite.cpp** covers every $1\le k\le l<m<200$. For each $m$ it forms $(1-q)G(2m,m)$ by the product $\prod_{j=1}^m(1-q^{m+j})/(1-q^j)$, truncated through degree $m^2+1$. Each numerator factor is applied from high index to low and each denominator from low to high. For fixed $l$ it then computes $D_k=(1-q)F(k,l;m)$ by

$$
(1-q^k)(1-q^{m+k})D_k=(1-q^r)(1-q^n)D_{k-1}.
$$

This uses unit-constant denominators. It computes through $\lfloor(d+1)/2\rfloor$, including the central zero when $d$ is odd. The needed upper tail of the previous polynomial is recovered by antisymmetry in its reference degree $m^2+2(k-1)l+1$. The new upper index is smaller than this old degree since $l<m$. The three arrays use zero prefixes longer than every backward offset.

The arithmetic is exact modulo $2^{64L}$ using the least $L\ge1$ with $64L\ge5m+2$. In the sum of four digits minus three digits, complementing the three subtrahends and starting the carry at 3 implements subtraction in this ring. A 128-bit unsigned temporary holds the entire digit sum. Since RT gives nonnegative coefficients, each signed difference has magnitude at most

$$
F(1)=\binom{2m}m\binom rk\prod_{i=1}^k\frac{m+l+i}{m+i}\le2^{2m+r+k}\le2^{5m}.
$$

Consequently the top bit detects the sign unambiguously. The program accumulates these bits by OR and aborts on a negative. For the strict version it tests all limbs for zero at indices satisfying $2i<d+1$ and permits exactly the tie at $(m,k,l,i)=(3,1,1,5)$, which it also requires. The 199 lines of **finite.log** record 1,313,400 triples in a successful run, sorted by $m$.

Run from this directory using Python 3.9 or newer and a C++17 compiler supporting unsigned 128-bit integers. The optional thread count in the last command can be reduced.

```sh
python3 core.py
python3 local.py
python3 compact.py
python3 far.py
python3 bounds.py
python3 strict.py
clang++ -O3 -std=c++17 -pthread finite.cpp -o finite
./finite 1 199 3
```

The analytic and finite checks were run here on 2026-12-15. The files contain newly written code. These checks cover explicit finite claims and interval bounds. The mathematical reductions and the correspondence of the code with the inequalities still require review.

For the complete check, run `./verify.sh` from this folder. Set `JOBS` to a thread count from 1 to 6 or `CXX` to a C++17 compiler if needed. The script compares [analytic.log](analytic.log) and [finite.log](finite.log) and builds in a temporary directory. The supplementary [bounds.py](bounds.py) evaluates the scalar estimates in §§3–7 with rational enclosures. It uses Machin’s formula for $\pi$, range reduction with alternating series for exponentials, the positive atanh expansion for logarithms with a geometric tail, and integer square roots. It is a second calculation of inequalities in this note. It does not check their analytic derivations.

## Research record

On 2026-12-15 the edge arguments led to a length-12 recursion for [the second index](README.md). Its dependence on the small cyclotomic factors of $D$ made direct generalization unattractive. I next tested centered hypergeometric expansions. Observing the common centers of RT (110) restricted the difficult range to $k,l<m$. This makes the largest parameter of each super Catalan factor in RT (117) the same. I then studied Qin's Fourier method and derived the estimates here, using the common scale to transfer bounds to all the terms at once. The harmonic estimate in §6 exploits cancellation of the two lists of lengths before bounding the harmonics. The interval reductions in §§4–5 and the exact recurrence in §8 were developed here. No numerical observations are used as an asymptotic assumption.

Searches on 2026-12-15 included the authors' names with “super q-Narayana”, “unimodality”, “coefficients”, “Fourier”, “saddle point”, “Conjecture 1”, “q-factorial ratios”, “proof” and “erratum”. [Tevlin, §6](https://arxiv.org/pdf/2611.15811#page=15) concerns comparisons across $k$. [Qin](https://arxiv.org/abs/2611.38062) concerns $T_i$. Neither supplied the statement proved here. No prior solution of the full claim was located. Priority is uncertain, particularly for recent or unindexed work.
