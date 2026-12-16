# Small tilt, $0<u\le1$

2026-12-15 · The last range of the candidate proof. Use the notation of [the local analysis](inner.md), with $H=l\ge130$, $k\ge31$, $k\le l$, $m<l$, $q=e^{-u/l}$, $s=l\theta$, $E=\operatorname{Var}_q(F)/l^2$. Here we also use $V_0=\operatorname{Var}_1(F)/l^2\ge E$ by [U §3](../../full.md). In this file $\beta=k/l$, $\gamma=m/l$ regardless of the tilt.

## First interval after the local region

On $1\le s\le1.8$ the pair estimates of U §4 give $|\phi|\le e^{-c E s^2}$ with the following rows, using $0\le y\le3$ and $0\le t\le3b$ in that section.

| $a$ | $b$ | $c$ |
|---:|---:|---:|
| 1 | 1.25 | .35 |
| 1.25 | 1.50 | .27 |
| 1.50 | 1.65 | .20 |
| 1.65 | 1.80 | .13 |

Put $H_b=(1-(2.01b)^2/24)^{-1}$. As in the local analysis, the geometric and truncated exponential bounds give
$$
|L_\delta(z)/L_\delta(q)|\le H_b\exp(3bH_b/(2l)).
$$
Indeed $(m+l+1)\theta\le2.01b$. The geometric characteristic function after centering has real part at least $1/H_b$. The truncated exponential characteristic function has the same lower bound along each endpoint increment, so its log modulus changes by at most $b H_b/(2l)$ in that increment. Thus the absolute contribution from the four intervals is bounded by
$$
\sum_{a,b}(b-a)H_b e^{3bH_b/260}\sqrt{2E_0} e^{-2c E_0 a^2}<.14,\qquad E_0=4.65.
$$
The maximum in $E$ is at $E_0$ since $4ca^2 E_0>1$. See `scalars.py` for the pair and scalar checks.

## A weighted annular bound

Use $P=F^2$, $Q=F_-F_+$, $R=Q/P$, $d=m^2+2kl$, $r=0,4$. Define
$$
D_r(z)=z^{-d}(P(z)-z^rQ(z)),\qquad W(z)=l^2z^{-1}(1-z)^2,
\qquad q_1=e^{-1/l},\quad B=1-R(q_1).
$$
On the annular sector
$$
|\log |z||\le1/l,\qquad 1.8/l\le\arg z\le2\pi-1.8/l
$$
we claim that
$$
\frac{\sqrt{2V_0}\,|W(z)D_r(z)|}{F(1)^2B}\le.14. \tag{6}
$$
This is the modification of the annular method of [Qin, §§2–3](https://arxiv.org/pdf/2611.38062) and U §7 needed for unbounded $l/k$. The weight makes the eventual integral converge uniformly in $l$. Both Laurent polynomials are holomorphic away from zero. Reversal gives $D_r(1/z)=D_{4-r}(z)$ and $W(1/z)=W(z)$. Conjugation preserves moduli. It suffices by maximum modulus to treat the circle $|z|=q_1$, $1.8\le s\le\pi l$, and the radius $s=1.8$, $q_1\le |z|\le1$.

To see why this suffices, $1-r_a(q)=q^a/[a+1]_q$ increases in $q>0$, so
$$
1-q^rR(q)\ge B\ge q_1^k/[k+1]_{q_1}\ge e^{-1}/(k+1).
$$
Also $q^{-d}P(q)\ge F(1)^2$ by symmetry and positivity. Thus the absolute integrand of (2), including $\sqrt{2E}$, is at most
$$
\frac{\sqrt{2E}\,|D_r(z)|}{q^{-d}P(q)(1-q^rR(q))}\le.14/|W(z)|.
$$
Here $|W(z)|=2l^2(\cosh(u/l)-\cos\theta)$ lies between $4s^2/\pi^2$ and $\min(1.01+s^2,4.01l^2)$. Therefore the remaining integral costs at most $.14\pi^2/7.2<.20$.

## The circular boundary through $s=16$

On this circle write
$$
A_c(F)=\log\frac{F(1)}{q_1^{-d/2}|F(q_1 e^{i\theta})|}.
$$
The estimate used here is $A_c(F)\ge hk+.1 V_0$, with $h=.14,.19,.26$ on $[1.8,2],[2,2.5],[2.5,16]$ respectively. Here is a proof by integer enclosures.

For each pair of lengths a denominator term contributes $C(v)$ to $A_c(F)-.1V_0$, a numerator term $-C(v)$, where $v$ is the length divided by $l$ and
$$
C(v)=g_s(v)+\log\left(\frac{\sinh(v/2)}{v/2}\right)+v^2/120.
$$
This follows from the pair formula for the variance at 1 and the effect of centering on each factor $1-z^a$. In `sector.cpp` we use the enclosures of [the compact calculation](compact.md) with $c=0$ for $g_s$. For the additional terms use monotonicity on $[0,3]$ and evaluate at the grid endpoints of spacing $.001$. The hyperbolic table represents values between 1 and 1.42, hence the log calculation by the same atanh series applies. Its sensitivity to the table error is at most 1, since the log derivative is at most 1 on this range. A guard of 10,000 scaled units covers the errors described there and a final floor for the square term.

For each frequency cell with upper endpoint $s_+$ put $b_0=\min(.400,\lfloor1450/s_+\rfloor/1000)$. When $\beta,\gamma\le b_0$, use the three paired lists in the first formula of [inner.md](inner.md). For $G(2m,m)$ the contribution is nonnegative since $C$ decreases on $[0,2b_0]$. Indeed $v\le.8$, $sv\le2.9$, so U §4 gives $-g_s'(v)\ge.40s^2(-f'(v))\ge.40\cdot1.8^2\cdot.15v$ by `variance.py`. The other two derivatives sum to at most $v/12+v/60=v/10$. For the two lists of length $k$, each a shift by one, the code checks $C(v)-C(v+1)\ge h/2$ over $[0,2b_0]$.

Otherwise let $L,R_*$ be the primitives starting at zero of piecewise constant lower and upper bounds for $C(v+t)$ for $0\le t\le.008$ and $v+t\le3$. The script takes the minimum lower bound and maximum upper bound over the current and following eight mesh cells, clipped at 3. Since $1/l\le.008$, the difference of either primitive at two lattice points bounds the intervening right-endpoint sum divided by $l$ in the respective direction. The length lists in [inner.md](inner.md) thus give the sufficient test
$$
L(\beta)+R_*(1)-R_*(1+\beta)
+L(\gamma)+R_*(1+\gamma)-R_*(1+\beta+\gamma)
+J(\beta+\gamma)-J(2\gamma)-h\beta\ge0.
$$
Here $J=L$ if $\gamma<\beta$ (extra denominator interval) and $J=R_*$ otherwise. This continuous function is piecewise affine, with possible breaks at mesh values of $\beta,\gamma,2\gamma,\beta+\gamma$ and where $\gamma=\beta$. Their intersections in the square and with the region boundaries all have coordinates on the half mesh $.0005$. The program checks every such grid point with $\max(\beta,\gamma)\ge b_0$. This proves the stated attenuation.

Now $(1-q_1^rR(q_1))/B\le1+4/(lB)<12$. By the truncated exponential ratio bound of [inner.md](inner.md) the multiplier $|1-z^r R(z)|/B$ is at most
$$
12\sqrt{1+s^2}\exp(3s\sqrt{1+s^2}/(2l)).
$$
This is below $55,40,3840$ on the three respective intervals. Since $\sqrt{2V_0} e^{-.2 V_0}\le\sqrt{5/e}<1.36$, it remains to multiply each bound by $1.36(1.01+s^2)e^{-2hk}$, giving less than $.14$ in each case at $k\ge31$.

## Radial boundary

At $s=1.8$ the modulus $q^{-d/2}|F(z)|$ increases with $u$ on $[0,1]$. To see this, the derivative in $u$ of $\log|\sinh((u-is)v/2)|$ is
$$
\frac{(uv/2)\coth(uv/2)}
{u(1+\sin^2(sv/2)/\sinh^2(uv/2))}.
$$
It increases with $v$ since $sv\le5.4$ and $\sin t/t$ decreases through $t=2.7$. Apply this observation to every pair and take the limiting value at $u=0$. Thus the first circular attenuation estimate still applies. Also $1-r_a(q)\le1/(k+1)$, so
$$
(1-q^rR(q))/B\le(4/(k+1)+4/l)/B<23.
$$
The multiplier estimate in the first section at $b=1.8$ is below $2.35$, yielding a combined bound below 55 as required.

## Circular boundary above $s=16$

Here $M=l$, $w=s$. For $\beta\ge.4$, the [harmonic bound](far.md) gives $A_c(F)\ge.42k$, since
$$
\log(q_1^{-d/2}F(q_1)/F(1))\le V_0/2
$$
by integrating the variance bound of U §3 twice. We have $2V_0\le4k$ by the formula in [far.md](far.md) with $\gamma\le1$, $\beta\ge.4$. The multiplier bound $|1-z^r R(z)|/B\le12\cdot56\cdot3.15l$ follows as in that section. Thus the left side of (6) is at most
$$
\sqrt{4k}\,4.01l^2\cdot12\cdot56\cdot3.15l\,e^{-.84k}<.14,
$$
using $l\le k/.4$ and $k\ge52$.

For $\beta<.4$ put $k'=k+\sigma$, $l'=l-\sigma$, $F_\sigma=F(k',l';m)$ for $\sigma=-1,0,1$, $d_\sigma=m^2+2k'l'$ and $V_\sigma=\operatorname{Var}_1(F_\sigma)/l^2$. We have
$$
V_\sigma/2=\frac{k'l'(k+l+m+1)}{12l^2}+\frac{m^2(2m+1)}{24l^2}.
$$
Use RT (117) with the two Gaussians rewritten as in [far.md](far.md). Let $A(T_i)$ denote the ordinary loss relative to $T_i(q_1)$. For every index in this expansion we claim
$$
(2V_0)^{1/4}e^{V_\sigma/2-A(T_i)}\le2 k^{1/4}e^{.205k'}. \tag{7}
$$

If $m<52$ or $i>m$, then $\gamma\le.408$ since $i\le k'$, $k'\ge30$, and $k'/l\le.408$. The first variance term is at most $1.008\cdot1.816k'/12<.153k'$. The second term is at most $.408^2\cdot103/24<.024k'$ for $m<52$ and at most $.408^2\cdot2k'/24$ for $m<k'$. This also gives $V_0\le k$ (use $m\le k$ in the latter case), so positivity of $T_i$ suffices.

Otherwise $m\ge52$ and $i\le m$. We establish
$$
A(T_i)\ge\frac{m^2(2m+1)}{24l^2}+.015m\gamma^2. \tag{8}
$$
The right side is below $.100m\gamma^2$.

* If $\gamma\ge.75$, the harmonic calculation of [the angular analysis](../angular.md) with $M=l\ge130$ gives $.125l$. It uses only this minimum $M$ and the ratio $m/M$. For $.65\le\gamma\le.75$ the integral, harmonics and trapezoid bounds in `scalars.py` give $(.556-.467-.028)l=.061l$.
* If $\gamma<.65$ and $m\theta\le2.5$, U §4 gives $.42\cdot.10m^3\theta^2$ since $s\ge16$. For $m\ge52$ the untilted variance of $T_i$ is at most $.169m^3$, and the tilted variance is at least $.10m^3$ through $m/M=.75$ by U §3, since $((2+1/52)^5-1)/1200<.028$.
* If $\gamma<.65$ and $m\theta\ge2.5$, repeat U §7 for $T_i$ with boundary $M'=m/.75\ge69$. At $w'=M'\theta\ge16$, `scalars.py` gives a lower bound $.077M'$ using $.620$ and $.496$ in the harmonic calculation. For $10/3\le w'\le16$, `mini.py` repeats the compact calculation of U §5, with total variation divided by 52 instead of 130 as in `../compact2.py`. This gives $.095m$. On the radial boundary $m\theta=2.5$ the lower bound is $.42\cdot.10\cdot2.5^2m$. The centering cost on either boundary is at most $.169\cdot.75^2m/2$, leaving $.047m$ by maximum modulus, enough for (8).

Now $l'/l\le1.008$, so the first term of $V_\sigma/2$ is at most $1.008\cdot2.408k'/12<.205k'$. Also $2V_0\le.81k+.34m\gamma^2$. Applying $e^{.06m\gamma^2}\ge1+.06m\gamma^2$ proves (7).

For the first Gaussian with $p=k'+i$, $b=p/l$, put
$$
Z=\max\big(\min(1,\beta/.075),16/s\big).
$$
By [far.md](far.md) this Gaussian has loss at least $.59k'+.40k'\log(1/Z)$. Indeed for $b\ge.16$ use $k'/l\le.408$ and $Z=1$. For smaller $b$ and $p\theta\ge\pi$ use (5) and $b\le2(32/31)\beta$. For $p\theta<\pi$ use $p\log(s/4)$. Drop the second Gaussian by positivity. Combining the normalized modulus bound from RT (117), the centering cost $V_\sigma/2$, and (7), gives
$$
(2V_0)^{1/4}\frac{q_1^{-d_\sigma/2}|F_\sigma(z)|}{F_\sigma(1)}
\le 2k^{1/4}e^{-.385k'}Z^{.40k'}.
$$

For the neighbor product use $F_- (1) F_+(1)\le F(1)^2$. Its centered degree shift leaves a factor $|z^{r-2}|\le e^{2/l}$. For either product, $|W|Z^{.80k}\le4.01(k/.075)^2$ by $|W|\le4.01l^2$ for the first alternative and $|W|\le1.01+s^2$ for the second. Therefore (6) follows from
$$
4\sqrt{k}\cdot2.02\cdot e(k+1)\cdot4.01(k/.075)^2 e^{-.77k}<.14
$$
at $k=31$ and by monotonicity thereafter. The rational checks are in `scalars.py` and the output is in [outer.log](outer.log). The resulting total loss after $s=1$ is below $.34$, while the local lower bound exceeds $.57$.
