# Sharp counts for comparing beta and gamma probabilities

Zachary J. Lewis · Candidate result · Unrefereed preprint · Version 1 · 17 December 2026

[Paper (PDF)](beta-gamma-counts.pdf) · [LaTeX](main.tex) · [Verifier](verify.py) · [Expected output](verify.txt)

For a fixed negative binomial shape and count threshold, what is the largest count that gives a lower bound at every scale, after matching the signed likelihood roots with a gamma law? Harremoës proposed a half-step improvement. A preprint by Sungwoo Kang already claims that result. Here we determine the **optimal count for each pair of parameters**. It is strictly larger than the half-step value. The theorem also applies to continuous beta shapes, where it identifies a range with no positive lower count.

## 1. Statement

For real $m,k>0$ and $0<q<1$, write

$$
P(q)=\Pr(B>q),\qquad B\sim\mathrm{Beta}(m,k),\qquad
Y\sim\mathrm{Gamma}(k,\text{rate }k).
$$

For any real $h>0$ put $c=h/k$, $q_0=c/(1+c)$, and

$$
D=c\log(q_0/q)+\log((1-q_0)/(1-q)),\qquad f(y)=y-1-\log y.
$$

Let $y>0$ satisfy $f(y)=D$ with $\operatorname{sgn}(y-1)=\operatorname{sgn}(q_0-q)$. This is unique by monotonicity on the two branches of $f$. Set

$$
U_h(q)=\Pr(Y\le y),\qquad
C_h=\frac{\Gamma(m)}{\Gamma(m+k)}e^{-k}\frac{(h+k)^{h+k}}{h^h}.
$$

Define $C_0$ by continuity. At fixed $q$, $U_h(q)$ increases strictly with $h$, since $\partial_cD=\log(c(1-q)/q)$ changes sign at $q_0=q$ and the signed root uses the corresponding branch.

**Theorem.** If $C_0<1$, let $h_*$ be the unique positive solution of $C_h=1$. Then

$$
\max(0,m-\tfrac12)<h_*<m,\qquad
U_{h_*}(q)<P(q)<U_m(q) \quad(0<q<1).
$$

The largest admissible lower count is $h_*$. If $C_0\ge1$, no positive lower count works. In either case the smallest admissible upper count is $m$. The condition $C_0<1$ always holds for $m\ge1/2$.

For example $h_*(1,1)=0.5422114197\ldots$. Here the half-step count is $0.5$. For $k=1$, $C_0=1/(em)$, so no positive lower count works for $m\le1/e$.

**Interpretation.** For integer $m\ge1$ let $\theta=q/(1-q)$ and let $M$ have probabilities
$\Pr(M=j)=(k)_j q^j(1-q)^k/j!$ with rising factorial $(k)_j$. Then $P(q)=\Pr(M<m)$ by differentiating the finite sum and matching the value at zero. The gamma variable $X=k\theta Y$ has shape $k$ and scale $\theta$. The quantity $kD$ is the negative binomial divergence at count $h$, and $kf(y)$ is the gamma divergence at $k\theta y$. Their signs for the signed roots match. Thus if $\Pr(X\le x)=\Pr(M<m)$, then in [Harremoës's notation](https://www.kybernetika.cz/content/2016/6/943/paper.pdf#page=14),

$$
G_{\mathrm{neg}(k,\theta)}(h_*) < G_{\Gamma(k,\theta)}(x)
 < G_{\mathrm{neg}(k,\theta)}(m).
$$

In particular the comparison is sharper at each fixed pair $(k,m)$ than the lower count $m-1/2$.

## 2. The constants and the derivative ratio

The function $C_h$ is strictly increasing, since its logarithmic derivative is $\log(1+k/h)>0$. Also

$$
\log C_h=\int_0^k [\log(h+t)-\psi(m+t)]\,dt
$$

with $\psi=(\log\Gamma)'$. For $x>0$ we have $\psi(x)<\log x$ by strict logarithmic convexity of $\Gamma$ and its recurrence. For $x>1/2$ we have $\psi(x)>\log(x-1/2)$. Indeed $\psi(x)-\log(x-1/2)$ strictly decreases under the shift $x\mapsto x+1$ since $1/x<\int_{x-1/2}^{x+1/2}du/u$, and tends to zero by the convexity bounds $\log(x-1)<\psi(x)<\log x$ for $x>1$. Hence $C_m>1$, and $C_{m-1/2}<1$ for $m\ge1/2$ (an integrable logarithm at zero when $m=1/2$). This proves the assertions on existence and location.

Write $d=(1+c)q-c$ and $a=m-h$. The derivative of $D$ is $d/(q(1-q))$. For $q\ne q_0$ we have

$$
\frac{y-1}{y}y'=\frac{d}{q(1-q)},\qquad
\frac{U_h'(q)}{P'(q)}=C_h\,\frac{d q^{-a}}{1-y}.                         \tag{1}
$$

Indeed $P'=-q^{m-1}(1-q)^{k-1}/\mathrm B(m,k)$ and
$U_h'=k^k y^{k-1}e^{-ky} y'/\Gamma(k)$. Substitute $y^ke^{-ky}=e^{-k-kD}$. Both functions strictly decrease from 1 to 0. The apparent singularity at $q_0$ is removable by Taylor expansion, since $D$ and $f$ have positive second derivatives at their respective minima. At $q\uparrow1$ the ratio tends to $C_h$. A limit greater than 1 rules out the lower bound by integration back from 1. This proves necessity of $C_h\le1$.

## 3. The optimal lower count

Set $h=h_*$, so $C_h=1$ and $0<a<1/2$. Define

$$
w=1-dq^{-a},\qquad J=f(w)-D .
$$

We have $w>0$ since for $d>0$ we have $d<q$ and $q^{1-a}<1$. The numbers $w,y$ are on the same side of 1, so by (1) the derivative ratio exceeds 1 precisely when $J>0$ away from $q_0$. Direct differentiation gives

$$
J'=\frac{d E(q)}{q^{2a+1}(1-q)w},\qquad
E(q)=(1-q)((1-a)(1+c)q+ac)-q^{2a}+d q^a.
$$

Here $E(0)=ac>0$, $E(q_0)=q_0-q_0^{2a}<0$, and $E(1)=E'(1)=0$. Moreover $E'''<0$ for all $q>0$. The quadratic term disappears, and each of $-q^{2a},-c q^a,(1+c)q^{1+a}$ has strictly negative third derivative. By Rolle's theorem, the double zero at 1 allows at most one other zero in $(0,1)$. There is exactly one, say $q_1\in(0,q_0)$.

Thus $J$ decreases to $q_1$, increases from $q_1$ to $q_0$, then decreases to 1. We have $J(q_0)=0$ and $J(0+)=+\infty$ because $w\sim c q^{-a}$ grows faster than $D=O(|\log q|)$. Consequently the ratio (1) is above 1 at first, then below 1, apart from a possible isolated equality. As $P'<0$, the difference $P-U_h$ increases and then decreases, with both endpoint limits zero. It is strictly positive in between.

## 4. The optimal upper count

First take $h=m$. Write $C=C_m>1$, $w=1-Cd$, and $b=(c+1/C)/(1+c)\in(q_0,1)$. On $q\ge b$, the ratio in (1) is greater than 1 since $Cd\ge1$ and $0<1-y<1$. For $0<q<b$ take $J=f(w)-D$ again. Then

$$
J'=\frac{d E(q)}{q(1-q)w},\qquad E(q)=C^2(1+c)q(1-q)-1+Cd .
$$

This concave quadratic is negative at zero and positive at $b$ and 1. It changes sign once in $(0,b)$, say at $r$. Thus $J$ increases, decreases and increases on the successive intervals cut by $r,q_0$ in either order. If $r=q_0$ it increases throughout. Since $J(0+)=-\infty$, $J(q_0)=0$ and $J(b-)=+\infty$, there is exactly one sign change from negative to positive. Indeed one of the two possible local extrema is zero. As in Section 3 this shows that $U_m-P$ increases and then decreases, and is strictly positive between its zero endpoint limits.

For $0<h<m$, as $q\downarrow0$ we have $y\sim c|\log q|$. The ratio in (1) tends to infinity because $a>0$. This gives $U_h<P$ near zero, proving optimality of the upper count.

## 5. Binomial bounds

For $n\ge1$, $0\le j<n$ and $0<p<1$, let $L\sim\mathrm{Bin}(n,p)$. For real $N>x>0$ write

$$
G_{N,p}(x)=\operatorname{sgn}(x-Np)
\sqrt{2[x\log(x/(Np))+(N-x)\log((N-x)/(N(1-p)))]}.
$$

Take $h_-=h_*(j+1,n-j)$ and $h_+=h_*(n-j,j+1)$, in the order $(m,k)$. Then

$$
\Phi(G_{n-j+h_-,p}(h_-))<\Pr(L\le j)<
\Phi(G_{j+1+h_+,p}(j+1)).
$$

Indeed $\Pr(L\le j)=P(p)$ for $(m,k)=(j+1,n-j)$ by the binomial-beta identity. The exponent of the left normal bound is exactly $kD$. [Harremoës's Theorem 4.2](https://www.kybernetika.cz/content/2016/6/943/paper.pdf) bounds the gamma probability $U_h$ below by the normal probability at its signed root, and Section 3 gives the strict comparison. Complementing $L$ gives the upper bound. Both improve the corresponding half-step bounds of Kang by monotonicity in $h$ of the matched root. We claim optimality for the beta-to-gamma comparison only.

## 6. Poisson limit and a direct proof

For $L\sim\mathrm{Poisson}(\lambda)$, integer $j\ge0$, $h=j+1/2$, $t=\lambda/h$ and $z=\operatorname{sgn}(t-1)\sqrt{2h f(t)}$, the half-step prediction of [Harremoës, p. 965](https://www.kybernetika.cz/content/2016/6/943/paper.pdf#page=23) reads $\Phi(-z)\le\Pr(L\le j)$. The weak inequality follows from the binomial half-step bound by sending $n$ to infinity with $p=\lambda/n$. Here is a direct argument for strictness.

If $F$ is the gamma distribution function with shape $j+1$ and rate one then $F(\lambda)=1-\Pr(L\le j)$ by integration by parts. The derivative of $F$ with respect to $\Phi(z)$ is a positive constant times $\sqrt{t}\,z/(t-1)$. Its logarithmic derivative in $t$ is

$$
\frac{(t+1)\log t-2(t-1)}{2t(t-1)f(t)}>0\qquad(t\ne1).
$$

Indeed $\log t-2(t-1)/(t+1)$ has derivative $(t-1)^2/[t(t+1)^2]$ and vanishes at 1. The slope is continuous at 1. Thus $F$ is strictly convex in $\Phi(z)$ with common endpoint values 0 and 1, giving $F(\lambda)<\Phi(z)$. For any larger fixed $h>j+1/2$ the ratio $\Phi(-z)/\Pr(L\le j)$ tends to infinity as $\lambda\to\infty$ by the normal Mills asymptotic and the leading Poisson term. Its order is $\lambda^{h-j-1/2}$.

## 7. Prior work and verification

- [Peter Harremoës (2016), Theorem 6.3 and Section 9](https://www.kybernetika.cz/content/2016/6/943/paper.pdf) compares signed roots by differentiating in the parameter, proves the integer bounds and proposes moving the lower count from $m-1$ to $m-1/2$. Section 9 also gives the Poisson half-step prediction. The [arXiv version](https://arxiv.org/abs/1601.05179) has different numbering and discussion.
- [Sungwoo Kang, Zenodo, 2 November 2026](https://zenodo.org/records/23885177) already claims the negative binomial half-step result for every positive shape and scale and the improved binomial bounds. A [later listing](https://isitsolved.com/claims/3559) reports a corresponding claim under [a second DOI](https://doi.org/10.5281/zenodo.24810644). We independently recovered the half-step result before finding this work. The gamma half-step and its Poisson limit are **prior claims**. The [indexed abstract](https://aixiv.online/abs/2611.00186) reports a turning-point argument for the derivative ratio. The full preprint PDF and later Zenodo version were inaccessible during this review. Priority for the parameter-dependent result remains open.
- The proposed extension is the sharp parameter-dependent lower count, its existence criterion for general real beta shapes and the resulting binomial bounds. The main step is using the endpoint value $C_h=1$ to compare the derivative ratio with 1 through a function $E$ whose third derivative has one strict sign. The upper endpoint for integer counts was known.
- Searches covered web and arXiv sources, Zenodo, aiXiv, Is It Solved, and GitHub code, issues and commits. Queries used the author names, the paper titles, the arXiv number, half-integer corrections, signed likelihood roots, sharp bounds on incomplete beta and gamma functions and matching of divergences. No earlier optimal-count statement was located. The searches cannot exclude results in unindexed sources or under other formulations.
- Run `python3 -I verify.py | diff -u verify.txt -` with Python 3.11 or newer and mpmath 1.3.0. The numerical checks use 90 decimal digits, invert the two branches with Lambert W, evaluate beta and gamma integrals and check strict reversals at counts beyond the proposed endpoints. They are independent of the sign calculations and do not certify the inequalities for all parameters.

OpenAI Codex and research agents developed these arguments. This note has no external review or formal verification.
