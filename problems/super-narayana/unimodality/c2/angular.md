# Coefficientwise log-concavity when the order dominates both inner indices

2026-12-15 · Partial result. The proof below is a candidate with exact computational components.

## Claim and inputs

Let $F=F(k,l;m)$, $F_-=F(k-1,l+1;m)$, $F_+=F(k+1,l-1;m)$ in the notation of [the first conjecture](../full.md), hereafter U. Put $P=F^2$, $Q=F_-F_+$ and $d=m^2+2kl$. We prove
$$
P\succeq Q \qquad (1\le k\le l\le m).
$$
This is [Rodelet–Causse and Tevlin (RT), §6.4, Conjecture 2](https://arxiv.org/pdf/2505.09821#page=24) in the region $\max(k,l)\le m$ by symmetry. It leaves the region $l>m$ after ordering the indices. We use positivity, symmetry and RT (117), including the positivity of $T_i$ as in U. We reuse the detailed Fourier estimates **proved** in U §§2–7 with adjusted constants below. The underlying strategy is indebted to [Qin, §§2–3](https://arxiv.org/pdf/2611.38062). This argument does not require the conclusion of the first conjecture.

Since $\deg P=2d$ and $\deg Q=2d-4$, the reversal of $P-Q$ in degree $2d$ is $P-q^4Q$. For $a_0,a_1,a_2,a_3$ any ordering of $k,l,m+k,m+l$, write
$$
r_a=\frac{[a]}{[a+1]},\quad h_a=\frac1{[a+1]},\quad R=\frac QP=\prod_{b=0}^3 r_{a_b}.
$$
For $\delta=1$ (direct) or $0$ (reverse) put
$$
L_\delta(q)=q^{-k\delta}(1-q^{4(1-\delta)}R)
 =\sum_{b=0}^3 q^{\delta(a_b-k)+(1-\delta)b} h_{a_b}\prod_{i<b}r_{a_i}. \tag{1}
$$
This telescopes since $1-r_a=q^a h_a$ and $1-qr_a=h_a$. All exponents are nonnegative. We only need the coefficients of $PL_1$ through $d-k$ and of $PL_0$ through $d-1$. Both ranges stop strictly below $d$.

## Low coefficients and contour

For $m\ge130$ use $q=e^{-1/M}$, $M>0$, and the variable $X$ of U §2 with probabilities proportional to the coefficients of $F$ times $q^j$. For a target index $j>0$ in one of the two ranges choose $M$ such that $2\mathbb EX=j$. Existence follows from strict monotonicity and the limits 0 and $d$. As in U (2), $j\le2\pi^2M^2/3$, so for $M<18$ we need only $j\le2132$.

In fact both products in question have nonnegative coefficients through 2132, including index zero. To see this, use **decreasing** order in (1), so at most one earlier $a_i$ is below $m$. Expand $F$ by U (2), valid also for $l=m$. In $P$ retain the Gaussian square, replace $\prod_{a=1}^m(1-q^a)^{-2}$ by its infinite counterpart and include compensating $(1-q^a)^2$ for $a>m$. The factor $h_{a_b}$ supplies one numerator $(1-q)$. A single earlier length $v<m$ supplies at most one further $(1-q)$ upon writing $1-q^v=(1-q)[v]$. All other factors are nonnegative series except the following.

* At each length above $m$ there are at most six numerator factors from the two copies of U (2) and the compensation.
* At most three more numerator factors are at lengths at least $m$ from the earlier ratios.

Thus we may start at $p(j)=[q^j]\prod_{a\ge2}(1-q^a)^{-2}$, taking $p(j)=0$ for $j<0$. The routine `low` in `saddle.py` verifies
$$
p(j)\ge6\sum_{a>130}p(j-a)+3p(j-130)
$$
through 2132. Here $p$ is nondecreasing from index 2, by incrementing a largest part with a fixed tie convention in two-colored partitions. There is a dip at 1. To avoid any reliance on monotonicity at that dip, use the bound $3\max(1,p(j-130))$ in place of the last term for $j\ge130$, also checked by the script. Applying the signed factors one at a time now keeps coefficients through the cutoff between zero and $p(j)$ by induction. All remaining factors preserve nonnegativity.

Assume henceforth $M\ge18$. Adopt the variables of U,
$$
H=\min(m,M),\quad u=m/M,\quad x=H/M,\quad E=\operatorname{Var}X/H^2,\quad \theta=s/H,
\quad z=qe^{i\theta},\quad \phi=\mathbb E e^{i\theta(X-\mathbb EX)}.
$$
By coefficient extraction the sign is the sign of
$$
\sqrt{2E}\int_0^{\pi H}\Re\bigg(\phi^2\frac{L_\delta(z)}{L_\delta(q)}\bigg)\,ds. \tag{2}
$$

## Local estimates

The following table means $e^{-CEs^2}\le|\phi|\le e^{-cEs^2}$ and $|\arg\phi|\le D x E s^3$ through $s_0$ with the continuous phase starting at zero. Also $E\ge E_0$.

| $u$ | $s_0$ | $c$ | $C$ | $D$ | $E_0$ |
|---|---:|---:|---:|---:|---:|
| $(0,1]$ | 1 | .40 | .62 | .50 | 18 |
| $[1,2]$ | .60 | .23 | .56 | .82 | 16 |
| $[2,3]$ | .35 | .18 | .56 | 1.35 | 39 |
| $[3,\infty)$ | .30 | .27 | .73 | 2.10 | 48 |

The pair estimates in U §4 are unchanged. For clarity we give the adjustments to U §§3–4 in detail.

1. The bound $((2+1/m)^5-1)/1200<.0266$ gives $E\ge.14m$ in the first row. For $T_i$ the variance bounds $.09m$ through $u=1$ and $.10m$ through $u=.75$ after scaling by $H^2$ remain valid. The untilted upper bounds $.168m^3$ for $T_i$ and $1.01m^3$ for $F$ still hold.
2. For $u\ge1$ use $E\le6.6M$ and $E\ge MK(u)-2$ in U §3, now with $M\ge\max(18,130/u)$. Use the same subdivisions and additionally $K(3.25)>1.80$ to get the last three $E_0$ values and $E\ge1.6M$ for $u\ge3$. These checks use the series from U in `scalars` in `saddle.py`.
3. For the last row, $\sum_{a\ge1} f_4(a/M)\le(6\pi^2/3+26)M+20<46.9M$ suffices since $2\cdot46.9\cdot.30^2/(24\cdot1.6)<.23$. The $f_3$ estimate is unchanged.

### The new multiplier

Use **increasing** order in (1). The normalized multiplier in (2) is a convex combination of four terms, each divided by its positive real value at $q$. Write $w=M\theta$, $B=\sqrt{1+w^2}$. The modulus of a normalized $h_a$ lies in $[1,B]$, and that of $r_a$ lies in $[1/B,B]$, since
$$
1\le\frac{|1-z^v|}{1-q^v}=\sqrt{1+\frac{\sin^2(v\theta/2)}{\sinh^2(v/(2M))}}\le B,
$$
and $|[a+1]_z|\le[a+1]_q$. This gives the global upper bound $B^4$. On the local intervals each normalized summand has modulus between $b_-$ and $b_+$ given by
$$
(b_-,b_+)=
\begin{cases}
(1,2.10)&u\le1,\\
(1-1.5s^2,(1+s^2)^2)&u\ge1.
\end{cases}
$$
For $u\ge1$ this uses $B^{-3}\ge1-1.5s^2$. For $u\le1$ the displayed square root decreases in $v$ up to $v\theta=2.01$ by monotonicity of $\sin t/t$ and $\sinh t/t$. Hence normalized $r_a$ has modulus at least 1. Its modulus is also bounded by that of normalized $h_a$ by the triangle inequality for $[a]$. By $\cos t\ge1-t^2/2$ applied after centering the characteristic function of $[a+1]$, and the variance bound in U §3 for the single pair $(a+1,1)$, the latter modulus is at most $(1-2.01^2/24)^{-1}$, whose fourth power is below $2.10$.

Here are phase estimates for the summands. Set $g(t)=\arg(1-e^{-t+iwt})$, $t>0$, with values in $(-\pi/2,\pi/2)$. Its derivative is
$$
g'(t)=\frac{e^{-t}(\sin(wt)-w\cos(wt)+we^{-t})}
{(1-e^{-t})^2+2e^{-t}(1-\cos(wt))}.
$$
It is at most $w/2$ by $\sin(wt)\le wt$ and $t\le\sinh t$. When $wt\le\pi$ it is nonnegative. Indeed for $\cos(wt)\le0$ the numerator has nonnegative terms. Otherwise use $\sin(wt)\ge wt\cos(wt)$ and $(t-1)\cos(wt)+e^{-t}\ge0$. For $wt>\pi$ on our local intervals one has $w\le.60$ and $t>5$, so $|g'(t)|\le w e^{-t}(t+1+e^{-t})/(1-e^{-t})^2<w/2$. In particular normalized $r_a$ has phase of absolute value at most $\theta/2$.

For $u\le1$ the $h_a$ phase lies in $[-a\theta/2,0]$ by the same derivative bound. For $u\ge1$ the phase is $g(1/M)-g((a+1)/M)$, with $-\arctan w\le g(1/M)\le0$. When $(a+1)\theta\le\pi$ it lies in $[-s,0]$. Otherwise $|g((a+1)/M)|\le e^{-\pi/s}/(1-e^{-\pi/s})\le.01s$, the last inequality following at $.60$ and then by monotonicity of the quotient by $s$.

The root mean square of the four summand phases with the convex weights is at most $2.10s$. For $u\le1$ the monomial phase is between 0 and $2s$, while the $h_a$ phase has opposite sign and magnitude at most $s$. Add $3\theta/2$ for earlier ratios. For $u\ge1$ and $\delta=0$ the triangle inequality gives $1.01s+4.5\theta$. For $u\ge1$ and $\delta=1$ put $v_b=(a_b-k)/M$. The convex weight of summand $b$ is at most $e^{-v_b}$ by comparison to the first summand at $q$. Thus the weighted mean of $v_b^2$ is at most $3\cdot4e^{-2}$, using $v_0=0$. The phase magnitude of each summand is at most $s(\max(v_b,1)+.01)+3\theta/2$. The weighted root mean square is therefore bounded by $s(\sqrt{1+12e^{-2}}+.01+1.5/18)<2.10s$.

### Local integral

With $\tau=s\sqrt{2E}$, the integrand in (2) after changing variables is at least $|\phi|^2$ times
$$
\max\left(-b_+,\ b_--b_+\frac{(D\tau^3+2.10\tau)^2}{4E_0}\right).
$$
Indeed use $\cos v\ge1-v^2/2$ termwise and the triangle inequality for the weighted root mean square including the phase of $\phi^2$. The routine `local` in `saddle.py` bounds the integral below using intervals of width $.01$ up to 12. Use $s^2\le\min(.36,\tau^2/(2E_0))$ for $u\ge1$. Use $e^{-C\tau^2}$ for positive lower bounds, counting those only through $\tau=2$ inside all four local intervals. Use $e^{-c\tau^2}$ for negative lower bounds, extending those beyond the local interval as needed. The omitted tail beyond 12 costs less than $10^{-6}$ by integrating $2.10e^{-.18\tau^2}$. Exponentials are enclosed as in U §4. The resulting four lower bounds all exceed $.33$.

## Away from zero

Let $A_i=\log(T_i(q)/|T_i(z)|)$. Both $|\phi|$ and the analogous normalized moduli for $F_\pm$ are at most $\max_{0\le i\le m}e^{-A_i}$ by RT (117) as in U (1). The shifted inner indices may exceed $m$ individually, but their *minimum* is at most $m$ in all three entries. In addition to the global $B^4$ multiplier bound, we may use
$$
\left|\phi^2\frac{L_\delta(z)}{L_\delta(q)}\right|
 \le 2(k+1)e^{k/M}\max_i e^{-2A_i}. \tag{3}
$$
Indeed bound the two products on the contour separately and divide by $1-q^{4(1-\delta)}R(q)\ge1-r_k(q)\ge q^k/(k+1)$.

Here are the replacements for the tables of U §§5–6. The compact bounds for $A_i/m$ use the same calculation as U §5 in `compact2.py`, now charging total variation divided by 130.

| $u$ | $w$ | Lower bound for $A_i/m$ |
|---|---|---:|
| $.75$ to 1 | 2.5 to 3.3 | $.145$ |
| $.75$ to 1 | 3.3 to 16 | $.160$ |
| 1 to 2 | $.60$ to 1 | $.036w^2$ |
| 2 to 3 | $.35$ to 1 | $.098w^2$ |
| 3 to 4 | $.30$ to $.65$ | $.138w^2$ |
| 3 to 4 | $.65$ to 1 | $.106w^2$ |
| 1 to 4 | 1 to 1.5 | $.041$ |
| 1 to 4 | 1.5 to 3 | $.075$ |
| 1 to 4 | 3 to 16 | $.120$ |

For $w\ge16$ use the integral and harmonic estimates in U §6, replacing the trapezoid error by $1.06+\frac12\log M$ since $M\ge18$. The script `saddle.py` reruns `far.py` with the following bounds.

| $u$ | Minimum $M$ used | Integral lower | Harmonics upper | Lower bound for $A_i/M$ |
|---|---:|---:|---:|---:|
| $.75$ to 1 | 130 | .620 | .466 | .125 |
| 1 to 2 | 65 | .750 | .497 | .20 |
| 2 to 4 | 32 | 1.080 | .554 | .42 |
| 4 or more | 18 | 1.250 | .630 | .47 |

For $u\ge4$ and $.30\le w\le16$, U §5 gives the following lower bounds for $-\log|\phi|/M$ using $M\ge26$ through $u=5$ and $M\ge18$ in general. As in U, use $g_w(0)\le w^2/2$ for the first interval and endpoint bounds for the others. The script `saddle.py` checks these substitutions.

| $w$ | Lower bound |
|---|---:|
| $.30$ to $.50$ | $.50w^2$ for $4\le u\le5$, $.81w^2$ for $u\ge5$ |
| $.50$ to 1 | $.17$ |
| 1 to 2 | $.61$ |
| 2 to 16 | $.70$ |

### Integrated upper bounds

The following rational checks are in `tails` of `saddle.py`. Expressions $v^a e^{-bv}$ are evaluated at the respective lower bounds on $v$, which exceed $a/b$.

* For $u\le1$, $s\ge2.5$, one has $A_i\ge.11m$. For $u\ge.75$ this follows from the first two tables. For $u\le.75$ repeat the sector argument of U §7 with circular-arc exponent $\min(.160,.125/.75)m$ and the same radial exponent $.42\cdot.10\cdot2.5^2m$. The normalization costs at most $.168\cdot.75^2m/2$, leaving $.11m$. On $1\le s\le1.5$ and $1.5\le s\le2.5$ use the $T_i$ bounds of U §4. Thus (3) bounds the contribution by
$$
\sqrt{2.02m}\,2e(m+1)
\left(.5e^{-.081m}+e^{-.1215m}+\pi m e^{-.22m}\right)<.16.
$$

* For $u\ge1$ one has $s=w$. For $s\ge16$ use $15M\max_i e^{-2A_i}$ in place of (3). Indeed if $k\le1.5M$ then $2(k+1)e^{k/M}\le15M$. Otherwise the normalized modulus of each $r_a$ in (1) is at most $(1+q^a)/(1-q^a)\le\coth(.75)$, so the multiplier is bounded by $\coth(.75)^3\sqrt{1+\pi^2M^2}\le15M$. This tail therefore contributes at most
$$
\sqrt{13.2M}\,15M\pi M e^{-2cM}<.011
$$
for each $(c,M_{\min})=(.20,65),(.42,32),(.47,18)$.

* On the compact range with $1\le u\le4$ use $B^4$. For $s\le1$, on every interval with left endpoint $a$ and attenuation $A_i\ge c m s^2$, extend the upper envelope to infinity. With $b=2cm$, $I_0=1/(2ba)$, $I_j=(a^{j-1}+(j-1)I_{j-2})/(2b)$ for $j=2,4$, the contribution is bounded by
$$
\sqrt{13.2m}\,e^{-ba^2}(I_0+2I_2+I_4).
$$
This follows by integration by parts. The bounds for $(a,c)=(.60,.036)$ or $(.35,.098)$ or the sum for $(.30,.138),(.65,.106)$ are below $.26$. On $[1,16]$ the analogous rectangular bounds sum to at most
$$
\sqrt{13.2m}\big(.5\cdot3.25^2 e^{-.082m}+150e^{-.15m}+13\cdot257^2 e^{-.24m}\big)<.006.
$$

* For the compact range with $u\ge4$, on $[.30,.50]$ the contribution is at most $\sqrt{13.2M}\cdot1.25^2 e^{-.18cM}/(1.2cM)<.18$ with $(c,M_{\min})=(.50,26)$ or $(.81,18)$. The remaining three intervals cost at most
$$
\sqrt{13.2M}\big(2e^{-.34M}+25e^{-1.22M}+14\cdot257^2e^{-1.4M}\big)<.07.
$$

The absolute upper bounds outside the local region total less than $.33$ in every case. This finishes the proof for $m\ge130$.

## Exact finite range

For $1\le m\le129$ the program `finite2.cpp` checks every $1\le k\le l\le m$, a total of 366,145 triples. The recurrence `rec` computes coefficients of $Y=X(1-q^a)(1-q^b)/((1-q^c)(1-q^d))$ in ascending order from $X$. It solves
$$
Y_i=X_i+X_{i-a-b}+Y_{i-c}+Y_{i-d}-X_{i-a}-X_{i-b}-Y_{i-c-d}
$$
with negative indices zero. The stages are as follows.

1. Compute $G(2m,m)^2$ through its center $m^2$ by including each squared ratio $(1-q^{m+j})^2/(1-q^j)^2$ in turn.
2. For fixed $l$, start from this square and apply the recurrence twice per $k$, using $(a,b,c,d)=(k+l,m+k+l,k,m+k)$. The intermediate polynomial is $F(k-1,l;m)F(k,l;m)$, then the new square $P$. Centers increase by $l$ each time, so extend the previous array by reflection through the next center before each step.
3. Compute $Q$ through index $m^2+2kl$ by applying the two pairs of ratios $r_kr_l$ and $r_{m+k}r_{m+l}$ to the square. The intermediate array now holds a truncated formal series. The final array retains a block of $6m+6$ values and a prefix of equal length, sufficient for all backward offsets. Compare $P_i$ to both $Q_i$ and $Q_{i-4}$ through the center of $P$, which checks the full assertion by reversal.

All operations take place modulo $2^{64L}$ with $L$ the least positive integer satisfying $64L\ge10m+1$. The carry convention is the one in U §8. Only the final square and neighbor product enter ordinary unsigned comparisons. Both have nonnegative coefficients by RT and $Q(1)\le P(1)\le2^{10m}$ by the four ratios and U §8. Thus both are represented exactly, regardless of intermediate wraps.

## Reproduction and record

Run the following here with Python 3.9 or newer and a C++17 compiler supporting unsigned 128-bit integers. The local pair inequalities are those of U and require its separate script. The last argument of the finite check selects the worker count from 1 to 6.

```sh
python3 -B ../local.py
python3 -B compact2.py
python3 -B saddle.py
clang++ -O3 -std=c++17 -pthread finite2.cpp -o finite2
./finite2 1 129 3
```

The two-product contour, normalized multiplier and its phase bounds, and finite two-step recurrence were derived here on 2026-12-15. The real telescoping formula uses the same individual ratios as the lead researcher's two-ratio observation. The scripts adapt the code of U in this repository. The checks cover finite ranges and explicit inequalities. They do not constitute formal verification of the analytical deductions.

The analytic scripts and finite computation all passed on 2026-12-15. Their saved outputs are [angular.log](angular.log) and [finite2.log](finite2.log). The script `./verify-angular.sh` runs the commands and compares both logs, using a temporary build directory. Set `CXX` or `JOBS` to override the compiler or worker count. Searches on 2026-12-15 for the conjecture, super q-Narayana log-concavity, coefficientwise comparisons, saddle points and Fourier arguments located no solution in this range. Priority remains uncertain.
