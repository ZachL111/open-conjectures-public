# Large angular frequencies, $M\theta\ge16$

2026-12-15 · Continuation of [the large-index argument](README.md). Use the parameters of [inner.md](inner.md), $q=e^{-1/M}$, $z=qe^{i\theta}$, $w=M\theta$, $\beta=k/M$, $\gamma=m/M$. Here $u=l/M\ge1$, $16\le w\le\pi M$, $M\ge13$, $k\ge31$, $m<l$ and $l\ge130$.

## Harmonic bounds

For a polynomial $P$ write $A(P)=\log(P(q)/|P(z)|)$. Put $K=\min(k,M)$ and $V_0=\operatorname{Var}_1(F)/l^2$, using the variance of the coefficients at 1. The estimates in this section are as follows.

1. For $\beta\ge.4$, $A(F)\ge.35K$ if $M\ge31$, or $.56K$ otherwise. Also when $M=l$ we have $A(F)-V_0/2\ge.42k$.
2. For $G=G(p+a,p)$ put $b=p/M$ and $v=a/M$. If $.16\le b\le.826$, $v\ge.992-b/2$ and $M\ge77$, then
$$
A(G)\ge.40 M\min(b,.413),
$$
with $.59$ replacing $.40$ if $M\ge130$.

Here are the details of the integer certificate `harmonic.cpp`. It follows the harmonic method of [U §6](../../full.md). Put $J(y)=\int_0^y-\log(1-e^{-t})\,dt$. Using the length lists in [inner.md](inner.md) we have
$$
\begin{aligned}
\frac{\log F(q)}M\ge{}&
J(\beta)+J(u)-J(\beta+u)+J(\gamma)-J(2\gamma)\\
&{}+J(\beta+\gamma)+J(u+\gamma)-J(\beta+\gamma+u)-2e_M,\\
\frac{\log G(q)}M\ge{}&
J(b)+J(v)-J(b+v)-e_M,\qquad
e_M=\frac{1.08+.5\log M}{M}.
\end{aligned}
$$
A prefix of denominator lengths costs $e_M$ by the same trapezoid argument as in U, since $\log(1+1/M)\le.08$. A subtracted interval, such as the gap $m+1,\ldots,2m$ when $k\ge m$, costs no error by monotonicity. Each three-term expression $J(b)+J(v)-J(b+v)$ increases in either argument. The expression for $F$ before the error also increases in $u$ and $\beta$ separately, by grouping the terms involving $\gamma$ as $2J(\gamma)-J(2\gamma)$ plus a double increment, or by differentiation.

For the complex upper bounds, use $\log |P(z)|=\sum_{h\ge1}\Re S_h/h$ where $S_h$ sums $z^{hd}$ over denominator lengths $d$ minus the analogous numerator sum. For $F$ the absolute multiplicity at a length is at most two. For $G$ it is at most one. Thus $|S_h|/(Mh)$ is bounded by $2/h^2$ or $1/h^2$ respectively. For $G$ one can also use
$$
\frac{(1-e^{-hb})(1+e^{-hv})}{h^2}
$$
by summing absolute values of the two geometric lists. A different upper bound for $|S_h|/(Mh)$ is $C_h/(2Mh|\sin(h\theta/2)|)$, where
$$
C_h=\begin{cases}
4+2(e^{-h\beta}+e^{-hu}+e^{-h(\beta+u)})&P=F,\\
(1+e^{-hb})(1+e^{-hv})&P=G.
\end{cases}
$$
This follows by geometric summation and $|z^{-h}-1|\ge2|\sin(h\theta/2)|$. In the first case the constant 4 covers the constant 2 and the endpoints $m,2m$. The remaining paired endpoints differ by $m$.

Take the smaller bounds term by term through $h=80$, and use $2/80$ or $1/80$ for the normalized tail. The angular parameter $t=\theta/(2\pi)$ satisfies $Mt\ge16/6.29$. For $t\le1/160$ use $2\sin(\pi ht)\ge ht(6.28-10.4(ht)^2)$. Otherwise, on intervals of length $1/12000$ up through $1/2$, bound the distance of $ht$ from an integer below by its value at the left endpoint minus $h/12000$, clipped at zero. For a positive bound $a$ use the smaller of $x(6.28-10.4x^2)$ at $a$ and $1/2$ by concavity. The denominator estimate uses both the minimum $M$ and the bound on $Mt$.

For the real lower bounds, the following rows specify the lower endpoints and the upper bounds on $e_M$. The last column is the claimed loss divided by $K$. When $M=l$ subtract the extra $V_0/2$ before dividing. The rows overlap intentionally.

| $M_{\min}$ | $u_{\min}$ | $\beta_{\min}$ | $e_M\le$ | loss |
|---:|---:|---:|---:|---:|
| 130 | 1 | .4 | .028 | .42 for $M=l$ |
| 100 | 1 | .4 | .034 | .35 |
| 65 | 1.3 | .4 | .049 | .35 |
| 32 | 2 | .4 | .088 | .35 |
| 31 | 4 | .4 | .091 | .35 |
| 13 | 4 | 1 | .182 | .56 |

These cover the range by $Ml/M=l\ge130$, $k\ge31$. Use a $.002$ grid in $\beta$ up to 1 and monotonicity thereafter for the uncentered estimates. In $\gamma$ use the same grid to 8, then a single interval to infinity. Bound positive occurrences of $J$ at the left endpoints and negative occurrences involving $\gamma$ at the right (or infinity). For the first row $\gamma\le1$ and the extra cost after normalization by $M=l$ is
$$
\frac{V_0}{2l}=\frac{\beta(1+\beta+\gamma+1/l)}{12}
 +\frac{\gamma^2(2\gamma+1/l)}{24}
$$
by the pair variances at 1. Use upper endpoints and $1/l\le.008$. For the Gaussian bounds check the two rows $(M_{\min},e_M)=(130,.028),(77,.043)$ on the $.002$ mesh in $b$ from $.16$ through $.826$. Use $v\ge.992-b/2$ evaluated at each right endpoint and the appropriate endpoints of $b$ in each bound.

The scale is $10^{12}$. Bracket $e^{-.001}$ by $.999000499833$ and $.999000499834$ and multiply with directed rounding on the mesh through 24. Beyond 24 use zero as a lower bound and the upper bound at 24. The formula $J(x)=\pi^2/6-\sum_{h\ge1} e^{-hx}/h^2$ uses 1,000 terms and tail at most $e^{-1000x}/1000$. The adjacent scaled integers bracketing $\pi^2/6$ are 1644934066848 and 1644934066849. The script `scalars.py` checks these constants. Positive slack in every row of [the log](outer.log) explicitly checks the inequalities.

## Gaussian bound for small $b$

Let $p\ge30$, $b=p/M\le.16$ and $v\ge.992-b/2\ge.912$. The exact angular formula for $G(p+a,p)$ is
$$
A(G)=\sum_{j=1}^p \big(g_w(j/M)-g_w(v+j/M)\big).
$$
If $p\theta<\pi$ this gives $A(G)\ge p\log(w/4)$ directly, using $\sin(j\theta/2)\ge j\theta/\pi$, $\sinh(t/2)/(t/2)\le1.002$ through $t=.16$, and $g_w(y)\le\log\coth(y/2)$.

If $p\theta\ge\pi$, we claim
$$
A(G)\ge p\big(.59+.40\log(.16/b)\big). \tag{5}
$$
Put $s_j=\sin^2(j\theta/2)$ and $S_i=\sum_{j=1}^i s_j$. By concavity of the logarithm,
$$
g_w(j/M)\ge s_j\log\coth(j/(2M))\ge s_j\log(2M/j).
$$
For the numerator terms Jensen's inequality bounds their average above by
$$
\tfrac12\log\big(1+\eta/\sinh^2(.456)\big),\qquad
\eta=\tfrac12+1/(2p\sin(\theta/2)).
$$
Indeed this $\eta$ bounds the average of $p$ successive squared sines by the geometric sum.

Use $S_i=i/2+1/4-\sin((i+1/2)\theta)/(4\sin(\theta/2))$.
If $p\theta\ge2\pi$ then $p\sin(\theta/2)\ge3.13$ and $S_p/p\ge.420$, $\eta\le.66$. If $\pi\le p\theta\le2\pi$, then $p\sin(\theta/2)\ge1.56$ and $S_p/p\ge.491$, $\eta\le.821$. For the stronger second bound on $S_p$, use $\sin((p+1/2)\theta)\le\sin(\theta/2)$ in that range. In both cases
$$
\frac1p\sum_{j=1}^p s_j\log(p/j)
=\frac1p\int_1^p S_{\lfloor y\rfloor}\frac{dy}{y}
\ge .5-\delta-\delta\log(1/(2\delta)),
$$
where $\delta=.09$ in the first case and $.17$ in the second. Indeed $S_{\lfloor y\rfloor}\ge y/2-\delta p$, and integrate only from $2\delta p$. Combining the bounds at $b=.16$ gives (5), and the coefficient of the added logarithm for smaller $b$ is at least $.40$.

## Contribution for $u\ge1$

For $\beta\ge.4$, bound the multiplier by $177M$, or $15.4M$ if $M<31$. Indeed, the normalized modulus of $h_a$ is at most $\sqrt{1+\pi^2M^2}\le3.15M$. The three earlier ratios in (1) have normalized modulus product at most $\coth(\beta/2)^2\coth(u/2)$, at most 56. If $M<31$ use $\beta\ge1$, $u\ge4$, giving the improvement. For $M\ge31$ the normalized contribution is at most
$$
\sqrt{13.2M}\,177\pi M^2 e^{-.70K}<.041
$$
using $31\le K$, $M\le2.5K$. For $M<31$ use $15.4$ and $e^{-1.12M}$ in place of 177 and $e^{-.70K}$, obtaining less than $.051$ for $M\ge13$.

When $\beta<.4$, write $k'=k+\sigma$, $l'=l-\sigma$, $F_\sigma=F(k',l';m)$ for $\sigma=-1,0,1$. Use the two-product bound of [the angular proof](../angular.md), equation (3), in the form
$$
\left|\phi^2\frac{L_\delta(z)}{L_\delta(q)}\right|
\le 2(k+1)e^{k/M}\max_\sigma\frac{|F_\sigma(z)|^2}{F_\sigma(q)^2}.
$$
The prefactor is at most $3.1k$. Apply RT (117) individually. In each term with index $i$ the two Gaussians can be grouped as $G(l+k,p)G(p,2i)$ with $p=k'+i$. This retains a Gaussian with
$$
k'\le p\le2k',\qquad b=p/M\le.826,\qquad v=l'/M+k'/M-b\ge.992-b/2.
$$
Here $M>77.5$ and $l'/M\ge(l-1)/l$. The normalized modulus of $F_\sigma$ is at most the largest normalized modulus of a summand at positive radius, by positivity. Drop the second Gaussian by the triangle inequality. In the cases $b\ge.16$ and $b<.16,p\theta\ge\pi$ the first Gaussian has loss at least
$$
.40(k-1)\big(1+\max(0,\log(.075/\beta))\big),
$$
using $k'/M\le.413$, $b\le2(32/31)\beta$ and (5). Hence this envelope contributes at most
$$
\sqrt{13.2M}\,3\pi M^2 e^{-.80k}\min(1,\beta/.075)^{.80(k-1)}<.011
$$
since $3.1k e^{.80}\le3M$. For fixed $k$ the bound is maximized at $M=k/.075$ since $.80(k-1)>2.5$.

In the remaining case $b<.16,p\theta<\pi$ retain $T_i$ as well. Then
$$
\sqrt{2E}\, e^{-2A(T_i)}\le10\sqrt{k}.
$$
Indeed $E\le2k+\min(3.3M,.168m^3/M^2)$ for $m\ge130$ by the variance bounds. For $m<130$ use instead $2k+m$ by the single-pair bound $f\le1$ for $G(2m,m)$. These suffice directly if $m<130$ or $m<k'$, the latter also allowing $E\le2k+m$. Otherwise $i\le m$, so the estimates of the [earlier angular proof](../angular.md) apply to $T_i$ (here its scaled parameters are $m/M$ and $m\theta$ if $m\le M$). If $\gamma\ge.75$, use $A(T_i)\ge.125M$ and $E\le6.6M$. If $\gamma<.75$ and $m\theta\ge2.5$ use $.11m$ and $E\le2k+m$. If $m\theta<2.5$ in this last range use $.42\cdot.10m^3\theta^2\ge10m^3/M^2$ and the untilted variance bound. These give the displayed bound directly.

The contribution from this last envelope is bounded by
$$
31 k^{3/2}\int_{16}^\infty (4/w)^{2(k-1)}\,dw
=\frac{31 k^{3/2}\cdot16}{(2k-3)4^{2(k-1)}}<10^{-10}.
$$
We may sum the two upper envelopes since a different summand could attain the maximum at different frequencies. In total the contribution for $w\ge16$ is less than $.051$.
