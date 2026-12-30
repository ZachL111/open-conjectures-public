# Turán equality for operator norm balls

Let $V$ be one of the following real vector spaces.

* Complex rectangular matrices of any positive size.
* Complex Hermitian matrices.
* Real skew-symmetric matrices of size at least two.
* Quaternionic skew-Hermitian matrices.

For $K=\{X\in V:\|X\|_{\mathrm{op}}\le1\}$ and a continuous positive definite function $f$ supported in $2K$,
$$
 \int_V f(x)\,dx\le |K| f(0).
$$
The constant is attained by the autocorrelation of the indicator of $K$. For complex $r\times m$ matrices with $m\ge r$, this constant in the ordinary real coordinates equals $\pi^{rm}\prod_{j=0}^{r-1}j!/(m+j)!$.

The proof also gives the same volume identity on $\{(x,y)\in\mathbb R^3\times\mathbb R^j:|x|+|y|\le1\}$, $j=1,3$, for Euclidean norms on each block.

## Weighted point evaluation

Use angular frequencies. For $r\ge1$, $d>0$, $a\in\{1,2\}$, let
$$
 w(t)=\prod_{i<j}(t_j^a-t_i^a)^2\prod_i|t_i|^{d-1},\qquad
 c_d=2^d\Gamma(d/2)\Gamma(1+d/2).
$$
If $H$ is nonnegative on $\mathbb R^r$ and is the Fourier transform of a distribution supported in $[-2,2]^r$, then
$$
 \int_{\mathbb R^r} H(t) w(t)\,dt \ge r!\left(\prod_{j=0}^{r-1} c_{d+2aj}\right)H(0).
$$
This holds for every positive real parameter $d$. The manuscript gives an extremizer as the square of a quotient of determinants.

The general classification of Turán equality bodies remains open. The result for complex rectangular matrices makes no assertion for arbitrary real or quaternionic rectangular matrices.
