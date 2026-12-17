# Sharp quadratic coefficients for the hypergeometric quantile coupling

Zachary J. Lewis · Conditional corollary · Unrefereed preprint · Version 1 · 17 December 2026

[Paper (PDF)](hypergeometric-coupling.pdf) · [LaTeX](main.tex) · [Verifier](verify.py) · [Expected output](verify.txt)

A hypergeometric count can be coupled to a standard normal variable by giving the two variables the same percentile. Two elementary bounds then control both the size of the centered count and the error in its linear Gaussian approximation. The quadratic coefficients are $1/6$ and $1/4$, respectively. Both are best possible over all positive margins, even if the fixed additive constants can be enlarged.

The main input is Theorem 1 of the [companion paper on two-by-two tables](../hypergeometric-intersection/hypergeometric-intersection.pdf), a **proposed** proof of [Harremoës’s Conjecture 3](https://arxiv.org/pdf/1402.0092#page=3). The present note depends on that proof. The sharpness of the second coefficient uses only the support.

## 1. Coupling and result

Let $0<n,r<N$ be integers. In a uniformly random sample of $n$ items drawn without replacement from $N$ items, $r$ of which are marked, write $F$ for the distribution function of the number of marked items drawn. Put $q=N-n$, $s=N-r$ and

$$
\mu=\frac{nr}{N},\qquad
\sigma^2=\frac{nqrs}{N^3},\qquad
\kappa=\frac{|(N-2n)(N-2r)|}{N^2}.
$$

The proxy $\sigma^2$ is $(N-1)/N$ times the variance. For real $y$ put $X(y)=\min\{k\in\mathbb Z:F(k)\ge\Phi(y)\}$, where $\Phi$ is the standard normal distribution function. For a standard normal $Y$, the random variable $X(Y)$ has law $F$.

**Conditional theorem.** Assuming the intersection inequality in Section 2, for every real $y$,

$$
\begin{aligned}
|X(y)-\mu| &< 1+\sigma |y|+\tfrac16\kappa y^2,\\
|X(y)-\mu-\sigma y| &< 1+\tfrac14 y^2.
\end{aligned}
$$

In particular the first bound has no quadratic term when either margin is balanced. The second remains uniform even when both marked and sampled proportions approach zero.

## 2. Inverting the table statistic

For a real upper-left count $u$ in the support interval $[\max(0,n+r-N),\min(n,r)]$, form the four cells

$$
c(u)=(u,n-u,r-u,q-r+u),\qquad
m=c(\mu)=\frac1N(nr,ns,qr,qs).
$$

Write $D(u)=\sum_i c_i(u)\log(c_i(u)/m_i)$ with $0\log 0=0$, using natural logarithms. This is the table total times the empirical mutual information. The function $G(u)=\operatorname{sgn}(u-\mu)\sqrt{2D(u)}$ is continuous and strictly increasing, since $D$ has its minimum zero at $\mu$ and positive second derivative throughout the interior. Let $h(y)$ invert $G$, extending it by the nearest endpoint when $y$ is outside its range.

The assumed intersection inequality says $F(j-1)<\Phi(G(j))<F(j)$ for each feasible integer $j$. Thus

$$
|X(y)-h(y)|<1. \tag{1}
$$

Indeed for $a=X(y)$ we have $F(a-1)<\Phi(y)\le F(a)$. When $a-1$ is feasible, $\Phi(G(a-1))<F(a-1)$ gives $h(y)>a-1$. Otherwise the lower endpoint already exceeds $a-1$. The upper inequality follows in the same way from $F(a)<\Phi(G(a+1))$ or from the upper endpoint.

## 3. A pair of curvature bounds

Take either direction $\eta\in\{-1,1\}$, measure distance $t\ge0$ from $\mu$, and put $D_\eta(t)=D(\mu+\eta t)$, $\epsilon=\eta(1,-1,-1,1)$. The maximum feasible distance $T_\eta$ is $\min_{\epsilon_i=-1}m_i$. In the interior,

$$
D_\eta(0)=D_\eta'(0)=0,\qquad
D_\eta''(t)=\sum_i\frac1{m_i+\epsilon_i t}.
$$

Direct multiplication gives $\sigma^2\sum_i 1/m_i=1$ and $\sigma^4|\sum_i \epsilon_i/m_i^2|=\kappa$. In particular $m_i\ge\sigma^2$ for all $i$, so $T_\eta\ge\sigma^2$. Jensen's inequality for the reciprocal with weights $\sigma^2/m_i$ gives

$$
 D_\eta''(t)
 =\frac1{\sigma^2}\sum_i\frac{\sigma^2/m_i}{1+\epsilon_i t/m_i}
 \ \ge\ \frac1{\sigma^2+\sigma^4 t\sum_i\epsilon_i/m_i^2}
 \ \ge\ \frac1{\sigma^2+\kappa t}.
$$

For $0\le t<\sigma^2$, every denominator $1+\epsilon_i t/m_i$ is at least $1-t/\sigma^2$, so also $D_\eta''(t)\le1/(\sigma^2-t)$.

Let $z=|y|$, take $\eta$ to point in the direction of $y$ and write $x=|h(y)-\mu|$. We claim

$$
 \sigma z-z^2/4\ \le\ x\ \le\ \sigma z+\kappa z^2/6. \tag{2}
$$

For the upper bound define $B_+(t)=w^2/2$ by $t=\sigma w+\kappa w^2/6$, $w\ge0$. It has zero value and derivative at zero, and

$$
 B_+''(t)=\frac{\sigma}{(\sigma^2+2\kappa t/3)^{3/2}}
 \le\frac1{\sigma^2+\kappa t}\le D_\eta''(t)
$$

by $(1+v)^{3/2}\ge1+3v/2$ for $v\ge0$. Integration twice gives $B_+\le D_\eta$ up to the endpoint by continuity. Since $D_\eta(x)\le z^2/2$, even when the inverse is clipped, this proves the upper bound.

For the lower bound define $B_-(t)=w^2/2$ by $t=\sigma w-w^2/4$ on the increasing branch $0\le w\le2\sigma$. Again the initial value and derivative vanish. For $0\le t<\sigma^2$,

$$
 B_-''(t)=\frac{\sigma}{(\sigma^2-t)^{3/2}}\ge\frac1{\sigma^2-t}\ge D_\eta''(t).
$$

Thus $D_\eta\le B_-$ through $\sigma^2$. If $z\le2\sigma$, the proposed lower bound $t=\sigma z-z^2/4$ is feasible and satisfies $D_\eta(t)\le z^2/2$, hence $x\ge t$. For $z\ge2\sigma$, $x$ is nondecreasing in $z$ along this ray while $\sigma z-z^2/4$ is nonincreasing. This proves (2). Combining (1) and (2), using $\kappa/6\le1/4$ and the sign of $h(y)-\mu$, proves the theorem.

## 4. Why the coefficients cannot decrease

**First bound.** Take $N$ through multiples of 16 and $n=r=N/4$, so $\kappa=1/4$ and $\sigma^2=9N/256$. Put $t=\lfloor \sigma^{3/2}\rfloor$ and $k=\mu+t$. For sufficiently large $N$, $k$ is feasible. Set $y=G(k)$, so that $X(y)=k$ by intersection. On the positive ray $\sigma^4\sum_i\epsilon_i/m_i^2=\kappa$. The third derivative at zero is $-\kappa/\sigma^4$, and the fourth derivative on $[0,t]$ is $O(\sigma^{-6})$ since all expected cells have order $\sigma^2$ and $t=o(\sigma^2)$. Therefore

$$
 D_+(t)=\frac{t^2}{2\sigma^2}-\frac{\kappa t^3}{6\sigma^4}
       +O(t^4/\sigma^6),\qquad
 y=\frac{t}{\sigma}\left(1-\frac{\kappa t}{6\sigma^2}
       +O(t^2/\sigma^4)\right).
$$

Hence $y\to\infty$ and $(k-\mu-\sigma y)/(\kappa y^2)\to1/6$. No fixed additive term can compensate for a smaller coefficient. This also proves necessity at the fixed skewness $\kappa=1/4$.

**Second bound.** Fix rational $0<p<1/2$ and set $n=r=pN$, taking $N$ through suitable multiples. At $y=-2\sigma$ the support gives $X(y)\ge0$, hence

$$
 \frac{|X(y)-\mu-\sigma y|}{y^2}
 \ \ge\ \frac{2\sigma^2-\mu}{4\sigma^2}
 =\frac12-\frac1{4(1-p)^2}.
$$

First let $N\to\infty$ at fixed $p$, so every fixed additive term divided by $y^2$ vanishes. Then let $p\downarrow0$. This forces a universal quadratic coefficient of at least $1/4$. We make no claim that the additive constants are optimal or that $1/4$ is necessary on a fixed restricted range of margins.

## 5. Relation to earlier work

- N. Castelle and F. Laurent-Bonvalot, [*Strong approximations of bivariate uniform empirical processes*, Lemma 2.5, printed p. 430](https://www.numdam.org/item/AIHPB_1998__34_4_425_0.pdf#page=7), Ann. Inst. H. Poincaré Probab. Statist. 34 (1998), 425–480, [DOI](https://doi.org/10.1016/S0246-0203(98)80024-1). Their $\lvert\delta\delta'\rvert$ is $\kappa$ and their $\sigma^2$ is the same variance proxy. The lemma supplies both forms of bound with constants depending on a positive separation of $\kappa$ from one. The printed statement appears to exclude $b=1/6$ as well as smaller coefficients in the first bound. The [argument in Appendix E, pp. 478–480](https://www.numdam.org/item/AIHPB_1998__34_4_425_0.pdf#page=55) takes an intermediate coefficient strictly between $b$ and $1/6$. It excludes smaller coefficients and leaves equality untreated. The endpoint here therefore merits particular review. Our second coefficient is uniform over the entire parameter range.
- N. Castelle, [*Improvement of two Hungarian bivariate theorems*, Section 2.3, Lemma 2.1](https://arxiv.org/abs/0906.3952), 2009, [text consulted](https://citeseerx.ist.psu.edu/document?doi=71f597b19963246f2344a708bd65541b71e62650&repid=rep1&type=pdf#page=6). This uses the earlier coupling estimate and gives constants $3$ and $0.41$ in the second inequality for $\kappa\le1/8$ and $\sigma^2\ge4.5$.
- J. Reiczigel, L. Rejtő and G. Tusnády, [*A sharpening of Tusnády’s inequality*, Section 1](https://arxiv.org/pdf/1110.3627#page=2), treat the symmetric binomial. Their stronger numerical conjecture concerns the inverse-root error at the jump, a different quantity. A [separate manuscript](../tusnady/) treats that question with the centering used in the authors’ program. Their bibliography lists a 2008 manuscript by R. M. Dudley on asymmetric binomial and hypergeometric quantile transformations. A copy was not located.
- The probability model and the intersection input are documented in the [companion research record](../hypergeometric-intersection/). This note is an application of that input. The proposed additional contribution is the pair of curvature comparisons and the sharp uniform coefficients. No new named conjecture has been identified for these two constants.

The 17 December 2026 checks covered the web and full-text arXiv for Tusnády inequalities, Hungarian constructions, KMT approximations, normal quantile couplings, hypergeometric quantile bounds, asymmetric binomial comparisons, optimal constants and the author names. GitHub code searches paired “Laurent-Bonvalot” with “hypergeometric”, “hypergeometric lemma” with “coupling”, and “Tusnády” with “hypergeometric” and “Castelle”. Hits included unrelated hypergeometric functions. No earlier matching result was found. Restricted, unindexed or unpublished work, particularly Dudley’s manuscript, leaves priority uncertain.

## 6. Numerical cross-check

The [Python check](verify.py) uses only the original hypergeometric probabilities and normal quantiles. It does not assume the intersection theorem. Each quantile cell is an interval $[L,R]$ up to its endpoint convention. The right side of the first inequality is smallest at the point closest to zero. For each sign, the largest signed violation of the second is a concave quadratic maximized at the projection of $\mp2\sigma$ onto that cell. Testing these points at 65 decimal digits with mpmath 1.3.0 passed all **9,785 quantile cells** through $N=20$. This is a numerical check with no certified rounding guarantees.

To reproduce the check, use Python 3.11 or later with mpmath 1.3.0 and run `sh verify.sh` from this directory.

Prepared with OpenAI Codex and research agents. This conditional result awaits independent review of both the derivation and its intersection input.
