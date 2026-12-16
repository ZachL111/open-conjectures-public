# Coefficientwise log-concavity of super q-Narayana numbers

**2026-12-15 · Candidate proof awaiting independent review** · [Paper](log-concavity.pdf) · [LaTeX](main.tex) · [Reproduce](verify.sh) · [Earlier attempts](attempts.md)

[Conjecture 2 of Rodelet–Causse and Tevlin](https://arxiv.org/pdf/2505.09821#page=24) concerns the difference of two products in a row of super $q$-Narayana polynomials. Use the [original factorial definition](../../README.md) with $m\ge0$ and $k,l\ge1$. Write $P=F(k,l;m)^2$, $Q=F(k-1,l+1;m)F(k+1,l-1;m)$ and $d=m^2+2kl$. The candidate proves more than nonnegativity. A coefficient of $P-Q$ is positive exactly in the range

$$\min(k,l)\le j\le 2d.$$

The exact support is an additional result of this project. With the [companion unimodality result](../unimodality.pdf), the coefficients of $P-q^a Q$ are positive at every index from $0$ to $2d$ for $a=1,2,3$. Reversal treats $a=4$. Section 11 explains the extra hypothesis for the interior shifts.

## Proof and checks

By reflection assume $k\le l$. The following parts cover the whole range, with some overlap. The paper is the current statement of the argument. The development notes below retain the earlier intermediate claims.

| Region | Main input | Reproduction |
|---|---|---|
| $k\le30$ | [Gaussian expansion](#a-sufficient-row-inequality) and [adjacent transfers](transport.md) uniform in $l,m$ | [143,405 shape comparisons](transport.log) with both orientations |
| $31\le k\le l\le m$ and $m\ge130$ | [Two tilted products](angular.md) | [Angular certificates](angular.log) |
| $31\le k\le l$, $m<l$, $l\ge130$ | [Separate local, compact, harmonic and sector bounds](large/) | [Inner](large/inner.log), [compact](large/compact.log), [outer](large/outer.log) |
| $\max(l,m)\le129$ | Integer recurrences with a proved digit bound | [366,145 triples](finite2.log) and [723,905 triples](large/finite.log) |

Run `./verify.sh` in this directory with Python 3.9 or newer and a C++17 compiler with 128-bit integers and overflow trapping. `JOBS` sets the worker count from 1 to 6 and `CXX` selects a compiler. The optional `./verify.sh --extended` also checks the full transfer with unbounded Python integers and repeats the [small](direct.log) and [boundary](boundary.log) tests from [the factorials](direct.py). The latter reconstruct both products separately using multiplication and division by $1-q^j$. They test 3,249 small triples and 16 boundary cases, including both sides of the analytic thresholds. These are corroborating samples. The [full Python transfer run](explicit.log) on 2026-12-15 took 50 minutes on this machine. It checked 143,405 shapes with both endpoint choices, plus the three adjusted cases. This repeated the complete C++ range using arbitrary-size integers. Both versions implement the same transfer criterion.

## Research record

On 2026-12-15 the transfer argument first established a weak inequality for fixed outer parameters. A weighted sector estimate covered the remaining cases of the original question. The direct checks then suggested investigating every zero. In the transfer range it suffices to keep the term with $t=0$ and two explicit summands with $t=h=2a$. Their positive intervals meet or are adjacent. In the integral range the local gain is already strict. Low coefficients require keeping track of a spare degree-one term after removing the signed factors. The finite routines were strengthened to reject extra zeros.

Inputs include [Rodelet–Causse and Tevlin (87) and (117)](https://arxiv.org/pdf/2505.09821), [Warnaar and Zudilin’s positivity theorem](https://arxiv.org/pdf/1003.1999#page=4), [O’Hara’s Gaussian unimodality](https://doi.org/10.1016/0097-3165(90)90018-R) and [Qin’s Theorem 1.1 and analytic approach](https://arxiv.org/pdf/2611.38062#page=2). Qin’s theorem is taken as an external input. We have not verified its computation. The manuscript and linked notes credit the shared methods and routines where used.

Post-proof searches on 2026-12-15 covered the authors, the shifted comparison, strict support, neighboring products, row and entry unimodality, Fourier bounds, stronger forms of $q$-log-concavity and errata. [Tevlin](https://arxiv.org/pdf/2611.15811#page=15) treats unimodality along rows and [Zeng](https://arxiv.org/abs/2610.28691) treats other polynomial comparisons. We found no earlier solution. Priority remains uncertain. The next check is independent reconstruction of the interval enclosures in Sections 8–10.

## Earlier reduction

The condition below suffices for Conjecture 2. It remains open here in the full generality stated. The proof uses it only in the transfer range.

Use the notation of [the main problem](../../README.md) and put $T_i=[2m]![2i]!/([m]![i]![m+i]!)$. Write $\succeq$ for coefficientwise inequality.

## A sufficient row inequality

Take $t,P,V\ge0$ with $P+V\le2t$ and $P+V$ even. Write $x=i-t/2$ and let $y$ vary in steps of 1 with $y+(P+t)/2$ integral. Define

$$
A_y=\sum_{i=0}^t T_i T_{t-i}
G(P,P/2+y-x)\,G(V,V/2+y+x).
$$

This row is symmetric about zero by interchanging $i,t-i$. We ask whether

$$
A_y\succeq A_{y+1}\qquad(y\ge0). \tag{A}
$$

Each summand at fixed $y$ has the same symmetry degree

$$
2m^2-mt+t^2/2+(P^2+V^2)/4-2y^2.
$$

Consequently (A) is equivalent by reversal to $A_y\succeq q^{4y+2}A_{y+1}$. This shift makes the reduction work. All summands of $A_y$ are polynomials with nonnegative coefficients by [Warnaar and Zudilin, Proposition 2](https://arxiv.org/pdf/1003.1999#page=4).

## Derivation

We use the elementary identity

$$
G(r,a)G(r,b)=\sum_{h} q^{h(r-w)}G(r,w)G(w,a)G(a,h),\qquad w=a+b-h.
$$

The range is $\max(0,a+b-r)\le h\le\min(a,b)$. For completeness, counting flags gives $G(r,a)G(r-a,b-h)=G(r,w)G(w,a)$. The identity then follows from the Gaussian Vandermonde formula $G(r,b)=\sum_h q^{h(r-a-b+h)}G(a,h)G(r-a,b-h)$, obtained by multiplying the elementary products $\prod_{j=0}^{L-1}(1+zq^j)$ for the two blocks of lengths $r-a,a$ with the latter shifted by $r-a$.

Write $F_s=F(k-s,l+s;m)$, and suppose $1\le k\le l$. Expand $F_s F_{-s}$ for $s=0,1$ using [Rodelet–Causse and Tevlin (117)](https://arxiv.org/pdf/2505.09821#page=23) in both factors. The stated lower-half formula extends by reflection. Pair indices $i,j$ with $i+j=t$. Set

$$
L=k-s-i,\quad R=k+s-j,\quad a=L+2i,\quad b=R+2j.
$$

By factorial cancellation, the product summand is

$$
q^{i(i+m)+j(j+m)} T_i T_j G(a,2i)G(b,2j) G(r,a)G(r,b).
$$

Apply the identity above to the two factors with top $r$. For each $h$ the four remaining Gaussians inside $G(r,w)$ satisfy

$$
G(w,a)G(a,h)G(a,2i)G(b,2j)=
\frac{[w]![h]!\,G(a,h)G(b,h)}
{[L]![R]![2i]![2j]!}.
$$

Expand $G(a,h)$ as $\sum_p q^{p(2i-h+p)}G(L,p)G(2i,h-p)$ and $G(b,h)$ similarly with index $p'$. Put $d=p+p'$, $z=i+p$, $z'=t+d-z$, $V=2t-2h+d$ and $U=2k-t-d$. Canceling factorials replaces the four Gaussians by terms

$$
q^{p(2i-h+p)+p'(2j-h+p')}
G(w,h)G(w-h,U)
G(h,p)G(h,p')G(U,k-s-z)G(V,i+z-h).
$$

Indeed the four residual lengths are $L-p,R-p',2i-h+p,2j-h+p'$. Their paired totals are $U,V$. The total power so far reduces to

$$
h(r-w)+mt-hd+z^2+(t+d-z)^2.
$$

Finally expand the two Gaussians with top $h$ by the first identity, using overlap $b_0$ and $P=d-2b_0$:

$$
G(h,p)G(h,p')=\sum_{b_0} q^{b_0(h-d+b_0)}
G(h,d-b_0)G(d-b_0,b_0)G(P,p-b_0).
$$

Now $y=z-(t+d)/2$ and the last two $i$-dependent Gaussians have lower indices $p-b_0=P/2+y-x$ and $i+z-h=V/2+y+x$. The product $F_s F_{-s}$ is therefore a sum over

$$
0\le t\le2k,\quad
\max(0,2k+t-r)\le h\le k+\lfloor t/2\rfloor,\quad
\max(0,2h-2t)\le d\le\min(2h,2k-t),\quad
\max(0,d-h)\le b_0\le\lfloor d/2\rfloor
$$

of the following term, with $w=2k+t-h$:

$$
\begin{aligned}
&G(r,w)G(w,h)G(w-h,U)G(h,d-b_0)G(d-b_0,b_0) \\
&\quad {}\cdot q^{h(r-w)+mt-hd+b_0(h-d+b_0)}
\sum_{z=0}^{t+d} q^{z^2+(t+d-z)^2} A_{z-(t+d)/2}\,G(U,k-s-z).
\end{aligned}
$$

Terms with invalid Gaussian indices vanish. Conversely valid residual lengths reconstruct the allowed ranges at every previous step. All shifts for nonzero products add to nonnegative integers in the original expansion.

If (A) holds, the first factor in the inner convolution, $q^{z^2+(t+d-z)^2}A_{z-(t+d)/2}$, is coefficientwise symmetric and unimodal about $(t+d)/2$. So is $G(U,k-z)$, by the elementary identity $G(U,i)-G(U,i-1)=q^iG(U,i)[U-2i+1]/[U-i+1]$ on the lower half (its coefficientwise positivity also follows from the two-ratio lemma below with one trivial ratio). These sequences are extended by zero. Decomposing each into nonnegative centered intervals coefficient by coefficient proves their shifted inner product is maximal at $s=0$. This gives $F_0^2\succeq F_1 F_{-1}$ even before summing over the four outer parameters.

## Cases that follow

A two-ratio observation from the initial search is useful here. Let $X,Y$ be symmetric unimodal polynomials with nonnegative coefficients and nonzero constant terms such that

$$
Y=X\frac{[a][b]}{[a+d][b+e]}
$$

with $a,b>0$ and $d,e\ge0$. Then $X\succeq Y$. To prove it, the two identities

$$
X-Y=Xq^a\frac{[d]}{[a+d]}+Yq^b\frac{[e]}{[b]},\qquad
X-q^{d+e}Y=X\frac{[d]}{[a+d]}+q^dY\frac{[e]}{[b]}
$$

both have nonnegative coefficients through $\lfloor\deg Y/2\rfloor$. This follows by expanding $1/[v]=(1-q)/(1-q^v)$ and using the first differences of $X,Y$. The two identities are reversals in degree $\deg X$. Between the two ranges $X$ is at least as large as its value at $\lfloor\deg Y/2\rfloor$, hence at least the maximum of $Y$.

For $2y+1\ge |P-V|/2$, (A) follows termwise. Indeed, for fixed $x$ put $a=P/2+y-x$, $b=V/2+y+x$. The ratio of the next Gaussian product to the current one is

$$
\frac{[P-a][V-b]}{[b+1][a+1]}.
$$

The lengths in the denominator dominate the paired lengths above by $2y+1+(V-P)/2$ and $2y+1+(P-V)/2$. If the next product is nonzero then $a,b\ge0$ under this condition. Apply the two-ratio observation and [Gaussian unimodality](https://doi.org/10.1016/0097-3165(90)90018-R). In particular $P=V$ is covered.

For $P=0,V=2t$, the only surviving index is $i=t/2+y$ and $A_y=T_iT_{t-i}G(2t,2i)$. By cancellation this is $T_t F(i,t-i;m)$, so (A) follows from [Tevlin, §6](https://arxiv.org/pdf/2611.15811#page=15). Interchanging $P,V$ preserves the row by reflection of $i$.

## Checks and limits

Run `python3 transformed.py 10`. The script checks 9,471 adjacent comparisons of (A) and their reversals through $m,t\le10$ including the zero boundary, using $P\le V$ by symmetry. It also tests the entire four-index transformation against the factorial definition on the 95 cases with $n\le10$ and $1\le k\le l$. All checks passed on 2026-12-15.

The code evaluates at base $2^{16(L+1)}$ for the supplied limit $L$. All input coefficients are nonnegative. Since $T_i(1)\le2^{2m+2i}$ and each Gaussian of top $b$ has value at most $2^b$ at 1, each row coefficient is at most $(t+1)2^{4m+4t}$, below half the base. A top digit bit in the difference detects any first negative coefficient when the total is nonnegative. Exact equality of evaluations in the identity test is diagnostic only.

The two Gaussian intersection expansions and the regrouping were derived during this search from the row's expansion in RT (117). An earlier attempt to use only the sum $t$ left common rational factors which prevent direct use of rearrangement. Introducing $h,d,b_0$ removes those factors. The unresolved part of (A) is the central range $2y+1<|P-V|/2$ away from the stated extremal shapes. No priority claim is made.


The [second interior index](edge2.md) now follows from (A) by two periodic identities and one direct regrouping. This proves the requested comparison at $\min(k,l)=2$ subject to review.

A [separate analytic argument](angular.md) treats the whole region $\max(k,l)\le m$ in Conjecture 2. It does not require (A).

The [adjacent-product transfer](transport.md) now covers every $\min(k,l)\le30$ for arbitrary $m$ and larger inner index. The finite test is uniform in both of those unbounded parameters. The [large-index argument](large/) treats the remaining range, which has $31\le k\le l$ and $m<l$ after reflection.
