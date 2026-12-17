# Arbitrarily many nonreal zeros in rank two

*Zachary J. Lewis · Unrefereed preprint · 17 December 2026*

Thawinrak's [Conjecture 6.3, p. 24](https://arxiv.org/pdf/2612.13314#page=24)
asks whether every integral polymatroid has a real-rooted Ehrhart
$h^*$-polynomial. The answer is negative, even for independence polytopes
of rank-two matroids. The number of nonreal zeros is unbounded.

[Agent 31](https://github.com/FlareZ123/sniper/blob/7d16228d9b9f2ccdd878a71d7931940a789f20a8/problems/thawinrak-integral-polymatroid-hstar/im-results/counterexample-agent31.md) posted a finite independence-polytope disproof on 13 December 2026, using class sizes $561,600,3$. That example is included in our first row of checks. We claim no priority for the disproof. Our main result concerns the unbounded number of pairs.

**Theorem.** For every positive integer $R$ there exist rank-two matroids
whose independence polytopes have at least $R$ distinct conjugate pairs
of nonreal $h^*$-zeros. This also holds for rank-two base polytopes.
In each case the matroid can have only two nonsingleton parallel classes.

The finite certificate below is independent of the asymptotic argument.
The distinction between independence and base polytopes matters here.
[Fu](https://arxiv.org/pdf/2609.37439) already disproved Ferroni's
real-rootedness conjecture for **base** polytopes, including an infinite
family with three parallel classes. We use Fu's reversal idea. The
new part of the asymptotic argument is to vary a second parameter and
count many different regions of nonreal zeros at once.

## 1. The numerator

Partition $n$ elements into classes of sizes $a,b,r_1,\ldots,r_\ell$
where $\sum_i r_i=M$, $n=a+b+M$, $d=a+M$ and $b+1\ge d$.
For each class $C$ write $x(C)=\sum_{i\in C}x_i$. Set

$$
P=\{x\ge 0:\ \sum_i x_i\le 2,\ x(C)\le1\text{ for every class }C\}.
$$

The independent sets are the subsets of size at most two meeting
each class at most once. They satisfy augmentation since the larger
set meets a class the smaller set misses. Their rank function is the
number of occupied classes truncated at two. Its rank inequalities
are equivalent to those defining $P$, so this is an integral polymatroid.
Alternatively, a vertex has at most one positive coordinate per class by
a two-coordinate perturbation. The remaining coordinates lie in a cube
cut by a total cap of two, with only integral vertices. The origin and
the unit vectors certify dimension $n$.

Write $H(t)=(1-t)^{n+1}\sum_{q\ge0}|qP\cap\mathbb Z^n|t^q$.
We claim $H_0=1$ and for $j\ge1$,

$$
H_j=\binom d j\binom{b+1}j+
\sum_{h=1}^{M-1}\binom{d-h}j\binom{b+h}{j-1}
-\sum_i C_j(r_i),\qquad
C_j(r)=\sum_{k=1}^r\binom{k}j\binom{n-k}{j-1}.                 \tag{1}
$$

All out-of-range binomial coefficients vanish. For the base polytope
of the matroid obtained by **adding one singleton class**, subtract
$t$ from $H$. In fact appending the slack coordinate $2-\sum x_i$
identifies this base polytope with $P\cap\{\sum x_i\ge1\}$
by a lattice-preserving affine map. At dilation $q$ the removed points
are exactly the nonnegative integer vectors of sum below $q$. There
are $\binom{q+n-1}{n}$ of these, giving numerator $t$.
Both polytopes have dimension $n$ for the parameters used here.

For clarity we derive (1), a version of the rank-two coefficient formula
of [Ferroni, Jochemko and Schröter, Proposition 5.1](https://arxiv.org/pdf/2106.08183),
also given as equations (2.1) and (2.3) in Fu.
In the simplex of sum at most $2q$, two class caps cannot be violated
simultaneously. The unrestricted numerator has coefficient
$\binom{n+1}{2j}$, by taking the even part of
$(1-z)^{-n-1}=(1+z)^{n+1}/(1-z^2)^{n+1}$.
To count violations in a class of size $r$, order its coordinates
and take the first index $k$ where the partial sum exceeds $q$.
The preceding $k-1$ entries have sum at most $q$ and can be chosen
in $\binom{q+k-1}{k-1}$ ways. After the minimum required value
at index $k$, the excess there and the remaining $n-k$ entries
have total at most $q-1$, giving $\binom{q+n-k}{n-k+1}$ choices.
The generating function of their product is

$$
kt\,{}_2F_1(k+1,n-k+2;2;t)
=\frac{kt\,{}_2F_1(1-k,k-n;2;t)}{(1-t)^{n+1}}
=\frac{\sum_{j\ge1}\binom{k}j\binom{n-k}{j-1}t^j}{(1-t)^{n+1}}.
$$

The middle equality is Euler's transformation. It follows directly by
substitution in $t(1-t)f''+[2-(A+B+1)t]f'-ABf=0$, whose power-series
solution with $f(0)=1$ has coefficients $(A)_i(B)_i/((2)_i i!)$
with rising factorials. Thus the numerator removes $C_j(r)$ per class.

In an $(n+1)$-set, $C_j(r)$ counts $2j$-subsets with a strict majority
among the first $r+1$ elements, by the location $k+1$ of the
$(j+1)$st chosen element. Partitioning into sizes $d$ and $b+1$ gives
$\binom{n+1}{2j}-C_j(d-1)-C_j(b)=\binom d j\binom{b+1}j$.
Adding back $C_j(d-1)-C_j(a)$ gives (1).

## 2. An exact disproof

Take $(a,b,M)=(558,613,6)$ and six singleton classes, so $n=1177$ and
$d=564$. The following certificate uses integers only. For $v=336$
and $p(z)=z^dH(v/z)$ write $A=p(-1)$, $B=p'(-1)$ and $C=p''(-1)$.
Equation (1) and the recurrence below give

$$
AC>0,\qquad 10^6(AC-B^2)\ \ge\ 914068\,AC.
$$

This contradicts the Laguerre inequality $p'^2-pp''\ge0$ for a real-rooted
polynomial, which follows by differentiating its logarithmic derivative
away from the roots and then using continuity. Since $H_0=1$, inversion
and scaling cannot create a nonreal zero from exclusively real zeros.

To reproduce the arithmetic, start $A=B=C=0$ and for $j=0,\ldots,d$
simultaneously replace

$$
(A,B,C)\ \longleftarrow\ (v^j H_j-A,\ A-B,\ 2B-C).
$$

This is Horner's rule with its first two derivatives.
Run [verify.py](verify.py) with Python 3.9 or later. The script tests
both families for **every** partition of the remaining $M$ elements.

| $a$ | $b$ | $M$ | $v$ | Certificates | Minimum floor of $10^6(AC-B^2)/(AC)$ |
|---:|---:|---:|---:|---:|---:|
|561|600|3|660|6|78,309|
|558|613|6|336|22|914,068|

The first row uses the two large sizes in Fu's finite example. The independence examples use a different number of elements. The optional
flag `--direct` checks the independence polynomial for singleton tails
against direct lattice counts at all $n+1$ dilations from 0 through $n$.
A dimension-$n$ lattice polytope has Ehrhart polynomial of degree $n$,
so these checks determine it uniquely.

## 3. A limit with an adjustable number of Bessel functions

Fix an odd $M\ge3$ and an integer $N\ge M$. Set $s=N-M+1$,
$a=d-M$ and $b=a+N=d+s-1$. Use all singleton classes for the tail.
For either numerator $H$ define

$$
Q_d(x)=d^{-s}\sum_{k=0}^d H_{d-k}
                  \left(\frac{-x^2}{4d^2}\right)^k .
$$

As $d\to\infty$ with $N,M$ fixed, (1) gives, for each fixed $k$,

$$
d^{-s-2k}H_{d-k}\longrightarrow
\sum_{h=0}^{\min(k,M-1)}\frac{1}{(k-h)!(s+k+h)!}.
$$

Indeed, the leading product in (1) uses lower binomial indices $k,s+k$
after complementation. The summands use $k-h,s+k+h$. The singleton
correction disappears at each fixed $k$. All these terms after scaling
are bounded by the displayed factorial bounds times a constant depending
only on $N,M$, since $\binom{d+u}r\le (d+u)^r/r!$ and
$(1+N/d)^{2d+s}$ stays bounded. The singleton correction only decreases
the nonnegative coefficients. The constant coefficient is included
by the leading product. This proves locally uniform convergence for
complex $x$ by the absolutely convergent majorant on every disk.

Using $J_m(x)=\sum_{l\ge0}(-1)^l(x/2)^{m+2l}/(l!(m+l)!)$ gives

$$
Q_d(x)\longrightarrow (x/2)^{-s}F_{N,M}(x),\qquad
F_{N,M}(x)=\sum_{h=0}^{M-1}(-1)^h J_{N+2h-M+1}(x).            \tag{2}
$$

To count zeros we now hold $M$ fixed and let $N$ grow. Only after
choosing a suitable $N$ will we take $d$ large in (2).

## 4. Local oscillations at a cancellation of the leading term

For integer orders the Bessel series is the corresponding Fourier
coefficient of $\exp(ix\sin\theta)$, by multiplying the two exponential
series in $\exp((x/2)(e^{i\theta}-e^{-i\theta}))$. Hence

$$
F_{N,M}(x)=\frac1{2\pi}\int_{-\pi}^{\pi}
S(\theta)e^{i(x\sin\theta-N\theta)}\,d\theta,\quad
S(\theta)=\sum_{h=0}^{M-1}(-1)^h e^{-i(2h-M+1)\theta}
=\frac{\cos(M\theta)}{\cos\theta}.
$$

The last equality uses odd $M$ and extends through removable singularities.
Let $\alpha\in[\pi/9,\pi/6]$ be any zero of $S$. It is simple and
$S''(\alpha)=2\tan\alpha\,S'(\alpha)$. Put

$$
x=N\sec\alpha+y/\sin\alpha,\quad
\phi=N(\tan\alpha-\alpha)-\pi/4,\qquad
\beta=\tfrac12-\tan^2\alpha .
$$

We claim, uniformly for $y$ on complex compact sets, that

$$
\frac{N\sqrt{2\pi N\tan\alpha}}{2S'(\alpha)\cot^2\alpha}
 F_{N,M}(x)
=y\cos(y+\phi)-\beta\sin(y+\phi)+O(N^{-1}).                 \tag{3}
$$

To check the first surviving stationary-phase coefficient, take
$\psi(\theta)=\sec\alpha\sin\theta-\theta$ and
$A(\theta)=S(\theta)\exp(iy\sin\theta/\sin\alpha)$.
The only stationary points are $\pm\alpha$ and the amplitude vanishes
at both. Smoothly localize at the two points. Repeated integration by
parts gives arbitrary inverse powers of $N$ off these neighborhoods,
with endpoints cancelling by periodicity of the integrand for integer $N$.
Near a stationary point $\theta_0$, write $A=(A/\psi')\psi'$ with
smooth quotient, including the cutoff. Integration by parts gives the
amplitude $i(A/\psi')'/N$. The ordinary leading stationary-phase term
for the normalized integral at $\theta_0$ therefore equals

$$
\frac{e^{iN\psi(\theta_0)+i\pi\,\mathrm{sgn}(\psi''(\theta_0))/4}}
{\sqrt{2\pi N|\psi''(\theta_0)|}}\frac{i}{2N}
\left(\frac{A''}{\psi''}-\frac{\psi''' A'}{(\psi'')^2}\right)_{\theta_0}
+O(N^{-5/2}).
$$

For completeness, the leading estimate used here follows by a smooth
change of variable $u$ taking the phase to
$\psi(\theta_0)+\mathrm{sgn}(\psi'')u^2/2$, with Jacobian
$1/\sqrt{|\psi''|}$ at zero. For a smooth compactly supported amplitude
$g(u)$, Fourier inversion and the Gaussian integral give the factor
$e^{\pm i\pi/4}\sqrt{2\pi/N}$ times
$\int\widehat g(\xi)e^{\mp i\xi^2/(2N)}d\xi/(2\pi)$,
with $\widehat g(\xi)=\int g(u)e^{-i\xi u}du$. This follows first with
Gaussian damping and then by dominated convergence. The integral is
$g(0)+O(N^{-1})$ by the finite second absolute moment of $\widehat g$.
All bounds are uniform on compact $y$-sets because the amplitudes and
all required derivatives are uniformly bounded on fixed compact supports.

At $+\alpha$, $\psi''=-\tan\alpha$, $\psi'''=-1$ and the expression
inside the large parentheses times $i/2$ simplifies to
$S'(\alpha)\cot^2\alpha\,e^{iy}(y+i\beta)$.
The other point gives its conjugate for real $y$, with the same
analytic formula using $e^{-iy}(y-i\beta)$ for complex $y$.
Adding the terms proves (3).

## 5. Many different pairs at once

The values of $\beta$ belong to a compact subinterval of $(0,1)$.
At $\phi=\pi/2$ the profile on the right of (3) becomes
$-y\sin y-\beta\cos y$. At $y=iv$ it vanishes exactly when
$v\tanh v=\beta$ for $v>0$. This zero is simple, since
$v\tanh v$ has strictly positive derivative. Choose a small closed disk
around it lying in the upper half-plane and with no zeros on the boundary.
By continuity and Rouché's theorem the disk still contains a zero for
all $\beta$ near this value and all $\phi$ sufficiently close to
$\pi/2$ modulo $\pi$ (a sign change is harmless). Compactness gives a
finite collection of such disks and a single angular tolerance
$\varepsilon>0$ for the full $\beta$-interval. More explicitly, choose
neighborhoods where the perturbation on the circle is less than half
the minimum modulus there, and take a finite subcover. Thus a uniformly
positive perturbation allowance remains for the error term of (3).

For each selected $\alpha$, the sequence
$N(\tan\alpha-\alpha)-\pi/4$ is uniformly distributed modulo $\pi$.
Indeed $\alpha/\pi$ is rational and $\tan\alpha$ is nonzero algebraic.
The transcendence of $\pi$ implies $(\tan\alpha-\alpha)/\pi$ is
irrational. Uniform distribution follows from the irrational rotation
theorem, or by summing each nonconstant Fourier mode as a geometric
series and approximating the interval indicator from above and below.
For each fixed $M$ the mean number of $\alpha$ satisfying the angle
condition as $N$ ranges through large integers is therefore
$2\varepsilon/\pi$ times the number of selected zeros (taking
$\varepsilon<\pi/2$). This is a finite sum of means and requires no
independence. The number of zeros of $\cos(M\theta)$ in our interval
tends to infinity with odd $M$.

Given $R$, first choose odd $M$ so the mean exceeds $R$.
Then arbitrarily large integers $N$ meet the angle condition for at
least $R$ different $\alpha$. For large enough such $N$, (3) and
Rouché give one upper-half-plane zero for each, in regions whose real
parts are $N\sec\alpha+O(1)$. The regions are disjoint and in the first
quadrant for sufficiently large $N$ because there are finitely many
distinct $\alpha$ at this fixed $M$. Fix this $N$. By (2), small disjoint
circles around those zeros with zero-free boundaries also enclose zeros
of $Q_d$ for large $d$. The map $x\mapsto-4d^2/x^2$ is injective on
the first quadrant and takes it to the upper half-plane. By the defining
formula for $Q_d$ the images are zeros of $H$. Real coefficients supply
the conjugate zeros. This proves the theorem.

## Context and priority

The underlying rank-two formula, reversal, and the use of Laguerre's
inequality are prior work. The contributions proposed here are the
additional finite examples and the unbounded count of nonreal pairs
in both classes. The latter requires the oscillatory analysis in sections
3–5. It does not follow from a single nonreal pair or an infinite family
of examples with one pair each.

A December 2026 search included Thawinrak's paper, Fu's paper, the
[SymCat open-problems page](https://www.symmetricfunctions.com/realRootedOpenProblems.htm),
and GitHub code searches for the source identifier, author and subject.
The [Lean4Human entry](https://github.com/lean4human/L4H-20261209-083047-8191-ThawinrakPolymatroidHStarRealRoots)
states the target. A GitHub commit search for Thawinrak and polymatroid located the earlier disproof by Agent 31. Other matching work on support enumerators concerns
a different polynomial. These checks do not establish priority.
