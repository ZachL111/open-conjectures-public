# The remaining angular range, local part

2026-12-15 · The [compact](compact.md), [harmonic](far.md) and [small-tilt](sector.md) arguments bound the remaining integral.

Assume $31\le k\le l$, $m<l$. We retain the notation of [the angular argument](../angular.md) and [U](../../full.md) except that
$$
H=\min(l,M),\quad u=l/M,\quad x=H/M.
$$
Write $\beta=k/M,\gamma=m/M$, $w=M\theta=s/x$. We first discuss $l\ge130$.

## Low coefficients

Use the same tilt $2\mathbb EX=j$ and formulas (1)–(2) of the angular argument. In all cases the factorization
$$
F=G(2m,m)\prod_{v=1}^k
\frac{(1-q^{l+v})(1-q^{m+l+v})}{(1-q^v)(1-q^{m+v})}
$$
shows that the denominator lengths after cancellation have multiplicity at most two. Indeed the factor outside $G(k+l,k)$ has the following lists.

| Case | Denominator | Numerator |
|---|---|---|
| $k\le m$ | $1,\dots,m$ | $m+k+1,\dots,2m$ and $m+l+1,\dots,m+l+k$ |
| $k>m$ | $1,\dots,m$ and $2m+1,\dots,m+k$ | $m+l+1,\dots,m+l+k$ |

Thus $j\le2\pi^2 M^2/3$ by U §2 and $E\le6.6M$ if $u\ge1$. For $M<13$ it suffices to check through 1112. Keep $G(2m,m)^2$ intact in the displayed factorization. Order the four lengths decreasingly in (1). Among those preceding the current term, at most one is below $l$. Remove up to two factors $(1-q)$ as in the previous argument, now using only the denominator lengths from 1 through 31 twice. With $p(a)=[q^a]\prod_{b=2}^{31}(1-q^b)^{-2}$, the script `inner.py` checks
$$
p(a)\ge4\sum_{v>130}p(a-v)+2\max_{0\le b\le a-130}p(b)\qquad(130\le a\le1112).
$$
When an index below zero is used its value is zero. The maximum handles the restricted two-color partition counts without assuming monotonicity. The bound absorbs the four numerator lists in the square and up to two preceding large lengths. The induction in the angular argument proves positivity through the cutoff.

## Local integral

Assume $M\ge13$. The following table has the meaning in the angular argument. All constants are rational bounds. The last column bounds the weighted root mean square of the phases from (1), in units of $s$.

| $u$ | $s_0$ | $c$ | $C$ | $D$ | $E_0$ | phase |
|---|---:|---:|---:|---:|---:|---:|
| $(0,1]$ | 1 | .40 | .62 | .50 | 4.65 | 1.35 |
| $[1,1.25]$ | .80 | .37 | .53 | .41 | 4.65 | 1.60 |
| $[1.25,1.5]$ | .75 | .30 | .53 | .53 | 7 | 1.60 |
| $[1.5,2]$ | .60 | .23 | .56 | .82 | 10 | 1.60 |
| $[2,2.5]$ | .45 | .23 | .55 | 1.10 | 13 | 1.60 |
| $[2.5,3]$ | .40 | .19 | .55 | 1.35 | 17 | 1.60 |
| $[3,\infty)$ | .40 | .25 | .75 | 1.60 | 17 | 1.60 |

Through $u=3$ the inequalities for $c,C,D$ are the pair estimates of U §4 with the updated boxes in `inner.py`. Pair the $G(2m,m)$ lengths and each of the two sets of $k$ ratios in the displayed factorization. Denote the latter two sets together by $S$. For $f$ as in U §3 let $d_u(b)=f(b)-f(b+u)$. Its value divided by $x^2$ is the contribution to $E$ of the pair with denominator length $bM$ in $S$.

### Variance

For $u\le1$ one has $d_u(b)\ge.075u^2$ on $[0,2u]$. Indeed $-f'(y)/y$ is bounded below by $.150,.139,.112,.065$ through $1,1.25,2,3$, respectively. For $b\le u/4$ the integral of $-f'$ over $[b,b+u]$ is at least its integral over $[0,u]$, since the removed interval has integrand at most $u/24$ and the added one at least $.139u$. Up to $b=u$ after that, use $.112u(b+u/2)$. For $u\le b\le2u$ use $.065u(b+u/2)$. These derivative bounds are checked by `variance.py` using $-f'(y)/y=B/A^2$ in U §4.

For $1\le u\le3$, `variance.py` certifies lower bounds for $d_u$ by monotonicity in $u$ and a mesh of $1/200$ in $b$, enclosing the two occurrences of $f$ separately. Each pair of bounds in the following table applies to $0\le b\le u$ and $0\le b\le2u$ respectively.

| $u$ | First | Second |
|---|---:|---:|
| $[1,1.25]$ | .075 | .075 |
| $[1.25,1.5]$ | .113 | .113 |
| $[1.5,2]$ | .162 | .162 |
| $[2,2.25]$ | .270 | .15 |
| $[2.25,2.5]$ | .31 | .12 |
| $[2.5,3]$ | .365 | .07 |

Multiply the sum of the two applicable bounds by $k\ge31$. In the last row, if $\gamma\le1$, then $b\le4$ gives $.22$ in place of $.07$. Otherwise add the $G(2m,m)$ variance contribution, at least $.144M-2$ by U §3, using $M\ge130/3$.

For $u\ge3$ and $M\ge31$ the first 31 terms in the first list give at least $.50$ each. If $\gamma\le1$ the first 31 terms in the second list give at least $.40$ each. If $\gamma\ge1$ add $.144M-2$. For $18\le M\le31$ the first 31 terms of the first list have $u\ge4,b\le1.75$ giving $.60$ each. For $13\le M\le18$ they have $u\ge7,b\le2.40$ also giving $.60$ each.

### Local estimates at high tilt

For $u\ge3$ use U §4 through $s=.40$ on $G(2m,m)$ if $\gamma\le3$, with $c=.30,C=.56,D=.82$ by `variance.py`. For $\gamma\ge3$ its variance contribution is at least $1.65M-2\ge1.49M$ by U §3. The single-list estimates of U §4 with $\sum f_4\le48M$ and $\sum f_3\le6\zeta(2)M$ suffice since $48\cdot.40^2/(24\cdot1.49)<.25$.

For the two lists in $S$, we show each of the numerator and denominator sums of $f_3$ is at most $9.6\sum_b d_u(b)$ and each sum of $f_4$ at most $37.5\sum_b d_u(b)$. These imply $D=9.6/6$ and the error in the log modulus bound is at most $37.5\cdot.40^2/24=.25$ in the units of U §4.

Use $f_3(y)=y\coth(y/2)f(y)$, $f_4(y)=6f(y)^2+y^2 f(y)$. The ratio $f(y+3)/f(y)$ decreases by logarithmic concavity (differentiate twice). It is at most $.50,.19,.15$ starting at $0,3,5$. For the denominator term at $b$ the deficits $f_3(b)-9.6d_u(b)$ and $f_4(b)-37.5d_u(b)$ are nonpositive through 7 and 5 respectively. Indeed, $y\coth(y/2)$ is at most $3.32$ through 3 and $7.02$ through 7. Also $6f(y)+y^2$ is at most 15 through 3 and 28 through 5. For $b\le1$ the deficits are at most $-2.8$ and $-11.75$ by $d_u(b)\ge.50$.

The $f_3$ numerator needs no separate estimate since $f_3$ decreases. For $f_4$ in the numerator at $a=b+u\ge3$, both $f(a)$ and $a^2 f(a)$ must be accounted for. On $3\le a\le5$ use $f(a)\le.50$, $a^2f(a)\le 4^4e^{-4}/(1-e^{-3})^2<5.3$, giving $f_4(a)<7$. For $a\ge5$ both terms decrease. Thus for $b\le1$ use the same spare $11.75$. For $1\le b\le5$ use $f_4(a)\le7$ and $37.5d_u(b)$, or for $b\ge4$ monotonicity of $f_4$ directly. For $1\le b\le3$, $d_u(b)\ge.5f(3)$, and for $3\le b\le4$ use $.81f(4)$.

The two tails on the denominator lists cost at most $.53M$ per list for $f_3$ by integrating $y^3e^{-y}(1+e^{-7})/(1-e^{-7})^3$ past 7, allowing a maximum term for the lattice boundary if needed. Beyond 5 the positive part of the $f_4$ deficit is at most $(y^4-25y^2)e^{-y}/(1-e^{-5})^2$ since $6f(5)<1.05$ and $37.5\cdot.85>31$. This is unimodal there by differentiating its logarithm. Its integral times $M$ plus one maximum costs at most $5.2M$ on each list as checked in `variance.py`. For $k\ge M$ the $\lfloor M\rfloor\ge12M/13$ terms with $b\le1$ on the first list absorb all deficits. For $k<M$, at most $k$ terms of the second list can have positive deficits and the indicated integrands have maxima below $2.8,11.75$ respectively.

### Multiplier estimates

Use increasing order in (1). With notation as in the [previous argument](../angular.md), for each normalized summand the modulus lies in $[.95,1.35]$ locally. To sharpen the ratio bounds write
$$
\frac{1-z^a}{1-q^a}=(1-iw)\frac{\int_0^{a/M}e^{-v+iwv}\,dv}{\int_0^{a/M}e^{-v}\,dv}.
$$
The derivative of the quotient of integrals with respect to the endpoint $y$ has modulus at most $w(y-1+e^{-y})/((1-e^{-y})(e^y-1))\le w/2$, by $y\le\sinh y$. The quotient itself has modulus at least $1/\sqrt{1+w^2}$. Thus the log modulus of each normalized $r_a$ is bounded in absolute value by $w\sqrt{1+w^2}/(2M)$. For $u\ge1$ this gives the desired bounds using $M\ge130/3$ through $u=3$, $M\ge13$ and $w\le.40$ thereafter, and $1\le|h_a(z)/h_a(q)|\le\sqrt{1+w^2}$. For $u\le1$ instead bound the quotient of integrals below in modulus by $1-2.01^2/24$ through the local interval. Its squared modulus is the characteristic-function modulus squared of a truncated exponential. Centering and the cosine inequality suffice, as the variance on $[0,y]$ equals $1-f(y)\le y^2/12$. The previous geometric argument bounds normalized $h_a$ by $(1-2.01^2/24)^{-1}$ as well.

The derivative bound for $g(t)=\arg(1-e^{-t+iwt})$ in the previous proof still gives $|g'(t)|\le w/2$. In the case $wt>\pi$ and $w\le.80$, $t>3.9$ suffices for the tail bound there. The $h_a$ phase for $u\ge1$ lies in $[-1.026s,.026s]$, using $e^{-\pi/s}/(1-e^{-\pi/s})\le.026s$.

For $u\le1$ and the direct multiplier, the phase of the monomial times $h_a$ has magnitude bounded by $s\max(1,(a-k)/l)$. Only the largest length can exceed $l+k$, and its convex weight is at most $1/4$ since the weights decrease. The root mean square is at most $s\sqrt{1+3/4}$. Add $1.5\theta$ for ratios. For $u\ge1$, put $v_b=(a_b-k)/M$. In units of $s$ the direct phase is bounded by $\max(1,v_b)+.026+1.5/M$. The weighted mean of $\max(1,v_b)^2$ is at most $2.1$, since the weights divided by the first weight are bounded by $e^{-v_b}$, and
$$
1-2.1+3\sup_{v\ge1}(v^2-2.1)e^{-v}<0
$$
by evaluation at $1+\sqrt{3.1}$. The two resulting bounds are $1.35s$ and $1.60s$. For the reverse multiplier, $3\theta$ bounds the monomial phase, so the same conclusions follow.

The numerical integration in `inner.py` now uses the local bracket
$$
\max\left(-1.35, .95-1.35\frac{(D\tau^3+L\tau)^2}{4E}\right)
$$
with $L$ from the last column. It partitions the allowed $E$ from $E_0$ by factors of $1.1$, leaving the eighteenth interval unbounded. In each interval use the lower endpoint in the bracket and extend negative terms through $s_0\sqrt{2E_{\max}}$, counting positive terms only through 2. The integration rules and truncation are as before. The lower bounds exceed $.57$ in the first two rows and $.35$ in all the others.
