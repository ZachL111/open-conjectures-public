# Independent algebra and Bernstein checks for local contour bounds

**December 15, 2026.** This is a separate implementation of the local inequalities, using exact integer coefficient comparisons. It checks the corrected phase bounds and does not import the production interval code. The checks do not certify the rest of any contour argument or constitute independent human review.

## Finding and scope

The original unlinked branch of [local.py](../super-narayana/unimodality/local.py) passed a physical length to a squaring function expecting a grid index. This reduced the squared length by a factor of $1024^2$ in the upper bound on the phase. The corrected branch converts the length to grid units before squaring. Three auxiliary bounds needed relaxation. Their replacement values are $D=12$ for [WZ B](../wz-b/main.tex) through $t=6$, $D=27$ for [Dixon](../wz-dixon/main.tex) through $t=6$, and $D=3.40$ for [G2](../wz-g2/main.tex) through $t=5.25$. All three pass both the corrected interval test and the independent polynomial test below.

The independent program checks 16 rectangular tests and 10 linked tests, including the larger domains and stronger inequalities that subsume repeated cases. It also checks four variance inequalities. The bounds come from the local estimates in the papers linked above, [super Narayana](../super-narayana/unimodality/main.tex), [its log-concavity companion](../super-narayana/unimodality/c2/main.tex), [sporadics](../wz-sporadic/main.tex), [partition families](../wz-partitions/main.tex), [F4](../wz-f4/main.tex) and [Chen–Wang](../chen-wang/main.tex). The method below was derived in this audit using ordinary power-series algebra and the binomial theorem.

## Deriving the phase directly

For the notation of the local estimates let $v$ be a length divided by $H$, $y=xv$, $t=sv$, $Y=y^2$, $T=t^2$. Write

$$
g(z)=\log\frac{\sinh(z/2)}{z/2},\qquad
h(z)=\frac z2\coth(z/2),\qquad
f(y)=\left(\frac{y}{2\sinh(y/2)}\right)^2.
$$

The logarithm is continued along each segment from the real axis. For a numerator length paired with a shorter denominator length, factor
$1-e^{-z}=ze^{-z/2}\exp(g(z))$ at $z=y-it$. The common angular factors of $z$ cancel in the quotient, and the real changes from $e^{-z/2}$ cancel when comparing with the positive radius. Subtracting the angular linear term gives the negative of the increment of

$$
Q=\Im g(y+it)-t g'(y).
$$

Indeed the linear part of $\Im g(y-it)$ is $-t g'(y)$ and the imaginary part from $-z/2$ is itself linear. The increment of $P=g(y)-\Re g(y+it)$ is the negative log modulus, and that of $V=-f(y)/x^2$ is the scaled logarithmic variance. To check the last claim directly, the logarithmic second derivative of one numerator factor on the radius is $-H^2v^2 e^{-y}/(1-e^{-y})^2$. Dividing by $H^2$ gives $V$.

Put

$$
A(Y)=\sum_{j\ge0}\frac{Y^j}{(2j+2)!},\qquad
B(Y)=\sum_{j\ge0}\frac{(j+1)Y^j}{(2j+4)!},\qquad
L(Y)=\sum_{j\ge0}\frac{(j+1)Y^j}{3(2j+5)!}.
$$

Write $A,B,L$ at $Y$ and $U,R,Z$ for the same series at $-T$. Denote $W=\cosh y-\cos t=YA+TU$. Elementary differentiation gives

$$
 zg'(z)=h(z)-1,\qquad f(y)=\frac1{2A},\qquad
 h(y)-1=\frac{YB}{A},\qquad v\,\partial_v V=\frac{v^2B}{A^2}.
$$

In particular $-f'(y)/y=B/A^2$. Since $h'(y)/y=(\sinh y-y)/(2y(\cosh y-1))$, comparing series gives the identities

$$
\frac16-\frac{h'(y)}y=\frac{YL}{A},\qquad
\frac{1-\sin(t)/t}{2T}-\frac U6=TZ,\qquad
U-\frac{\sin t}{2t}=TR .
$$

The complex formula
$h(y+it)=(y+it)(\sinh y-i\sin t)/(2W)$ now yields

$$
\begin{aligned}
v\,\partial_v P
&=h(y)-\Re h(y+it)
=\frac{T}{W}\left(h(y)U-\frac{\sin t}{2t}\right)
=\frac{T}{W}\left(\frac{YBU}{A}+TR\right),\\
v\,\partial_v Q
&=\Im h(y+it)-t h'(y)\\
&=\frac{yt^3}{W}\left(\frac{1-\sin(t)/t}{2T}-U\frac{h'(y)}y\right)
=\frac{yt^3}{W}\left(\frac{YLU}{A}+TZ\right).
\end{aligned}
$$

Dividing by $s^2 v\,\partial_v V$ and $xs^3 v\,\partial_v V$ respectively gives

$$
R_c=\frac{A(YBU+TAR)}{BW},\qquad
R_d=\frac{v^2 A(YLU+TAZ)}{BW}.
$$

In the phase ratio the extra factor is exactly $v^2$, since $yt^3=xs^3v^4$. Denominators are positive off the origin in the tested domains. Bounds extend by limits along the relevant segments.

## A separate integer verification

Run `python3 -B bernstein.py` with assertions enabled. Its output should match [expected.log](expected.log). Only Python's standard library is used.

1. Use Taylor degrees through 18. For $A,B,L$, take this sum below and add twice term 19 above. For $U,R,Z$, take the sum through 18 above and through 19 below. Indeed $Y\le81$ and $T\le36$. From term 19 onward the absolute successive ratio is at most $2\cdot81/(41\cdot42)<1/2$. The common scale $3\cdot43!$ clears every denominator. The first three tests prove the three alternating lower polynomials are strictly positive throughout $0\le T\le36$.
2. Form upper and lower polynomial bounds on the numerators and the common denominator, scaling each by the cube of the common scale. Every factor is nonnegative, so these replacements preserve bounds. For $c\le R_c$ certify the lower numerator minus $c$ times the upper denominator. For an upper bound certify its multiple of the lower denominator minus the upper numerator. The phase is nonnegative. Rectangular tests use the actual $v_{\max}^2$ in the upper numerator. Linked tests first multiply by $Y$ in place of $v^2$, then substitute $T=YS$ with $S=s^2$. Variance tests use the lower polynomial of $B$ and the upper polynomial of $A$.
3. To prove a polynomial nonnegative on $0\le Y\le a/b$, substitute $Y=ap/(b(1+p))$ and multiply by $b^d(1+p)^d$, where $d$ is its degree in $Y$. For every input coefficient of degree $j$, its contribution to coefficient $i\ge j$ has multiplier $a^j b^{d-j}\binom{d-j}{i-j}$. Apply this transformation on both axes. These coefficients are Bernstein coefficients up to positive factors. Every resulting coefficient is nonnegative in the tested inequalities. Continuity covers the upper endpoints. For strict positivity in the univariate checks every coefficient, including each endpoint coefficient, is strictly positive.

The log columns for a box are $y_{\max},t_{\max},v_{\max},100c,100C,100D$. On linked rows the second column is $s_{\max}$ and the third indicates $v=y$. A missing test is identified by None. The final count is the total number of integer coefficient entries checked, including zeros. No subdivision or floating-point tolerance is needed.
