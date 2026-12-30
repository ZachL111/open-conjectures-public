# Checks of the cross-polytope formulas

The proof is analytic. The calculations below test constants, signs, grid multiplicities and special residues independently of the contour argument.

## Dimension three

[check.py](check.py) first counts the orbits of the signed lattice points in the cube $[-15,15]^3$ with at least two equal absolute coordinates. Multiplying equation (5) by three makes the weights integral. The test compares two exact dictionaries of the orbit weights, one obtained by enumeration and one by counting pair positions, relative signs and the exceptional index zero.

For each nonnegative $n$, the positive roots lie one apiece in the cells $(k\pi,(k+1)\pi)$ for $k\ge0$, except as follows. If $n=0$, omit $k=0$ because the unique zero between $-\pi$ and $\pi$ is zero. If $n>0$, omit $k=n-1$ because the zero in the gap across $n\pi$ lies to its right by strict decrease and $Q_n(n\pi)=1/(2n\pi)$. Reflection gives all negative roots. The floating-point test computes 20,735 positive roots with $n\le144$, checks the zero condition for the octahedral transform, and verifies the weights against their upper bound.

The test functions are products of
$$
p(t)=\frac{\cos(ct)}{2}\left(\operatorname{sinc}^{12}(a(t-u))+
                                \operatorname{sinc}^{12}(a(t+u))\right),
\qquad \operatorname{sinc} x=\frac{\sin x}{x},\quad \operatorname{sinc}0=1.
$$
Their inverse transforms in one variable are symmetric translates by $\pm c$ of the density of a sum of twelve independent uniforms on $[-a,a]$, modulated before translation by $\cos(ux)$. The support radius is at most $12a+|c|$. The spatial value at zero is computed using the exact rational spline formula, multiplied by $\cos(uc)$. Four pairs in (3) and five triples in (6) are tested at two cutoffs. The discrepancy divided by the larger of one and the absolute left side is below $3\times10^{-9}$. Deliberately deleting the central atom in (3) or halving it in (6) fails the tests.

## Interval arithmetic

[enclosures.py](enclosures.py) uses $p=32$ and $A_m(t)=\operatorname{sinc}^p(t/m)$. For (3) use $h(t,z)=A_{28}(t)A_{40}(z)$. For (6) use $\Phi(x,y,z)=A_{49}(x)A_{49}(y)A_{49}(z)$. The inverse transforms are products of compactly supported splines of degree 31. The sums of the support radii are $32/28+32/40<2$ and $96/49<2$, respectively. All of these finite-smoothness tests also satisfy the analytic formulas. Indeed the proof only requires the bound (2) with a fixed $N>3$ and Poisson summation with sufficient decay. Alternatively, smooth each compactly supported spline by a small symmetric probability bump. On the real grid the multiplier has modulus at most one, so absolute convergence gives the original formulas by dominated convergence. The estimates below prove that convergence independently.

The value at zero of the inverse transform of $A_m$ is
$$
\frac{m}{2(p-1)!}\sum_{j=0}^{p/2}(-1)^j\binom{p}{j}(p/2-j)^{p-1}.
$$
This follows by inclusion-exclusion on a cube for the sum of $p$ uniforms on $[0,1]$, differentiating the cumulative distribution and scaling to $[-1/m,1/m]$.

Endpoints of intervals are integer multiples of $2^{-128}$ with each operation rounded outwards. Machin's identity $\pi=16\arctan(1/5)-4\arctan(1/239)$ and alternating series bound $\pi$. The trigonometric evaluations use the first 36 terms of the Taylor series for cosine and sinc, nested by the successive factorial ratios. For arguments of magnitude at most eight the remainders of both are less than $8^{72}/72!<2^{-128}$. For sinc this also follows by integrating cosine on a segment. Each argument is checked against that range.

The floating-point routine provides guesses only. Two Newton steps improve them. For every expected positive root below $56\pi$ with $0\le n\le56$, the program then checks the strict signs of $Q_n$ at both endpoints of an interval of width at most $2\times10^{-27}$ contained in the predicted cell. The proof of the lemma gives uniqueness. Direct interval evaluation encloses the weight throughout the bracket, with both endpoints strictly between zero and five. All remaining arithmetic is integral or rational.

## Omitted tails

Write $K=56$, $M=\lceil m/3\rceil$ and $C=(m/3)^p/(p-1)$. We use $0\le A_m(t)\le\min(1,(m/|t|)^p)$, with the natural interpretation at zero. For a full signed grid sum, a full signed node sum at fixed $n$, and their tails, respectively, the bounds are
$$
\begin{aligned}
 L_m&=1+2(M+M/(p-1)), & T_m&=2CK^{1-p},\\
 B_m&=10(1+M+M/(p-1)), & U_m&=10C(K-1)^{1-p}.
\end{aligned}
$$
Indeed the grid tail starts at index $K+1$ and the omitted positive cells start at $K$. Compare the decreasing powers to their integrals starting one index earlier, using $\pi>3$. The full bounds follow by splitting the sums after index $M$. Each positive cell has at most one root, and $b_n(t)<5$ by the lemma. The extra one in $B_m$ counts cell zero. The same bounds work for squares of $A_m$.

For (3) put $a=28$ and $c=40$. The absolute value of all omitted terms on both sides is bounded by
$$
 2(T_aL_c+L_aT_c)+T_c+U_aL_c+B_aT_c .
$$
For (6) take $m=49$. The analogous bound is
$$
 4T_mL_m^2+4(U_mL_m+B_mT_m).
$$
Here $3\cdot(4/3)=4$ covers which coordinate of a distinct triple exceeds the cutoff. The factor four on the second term comes from (6).

The checker requires the entire finite residual interval to lie within the corresponding tail bound of zero and the sum of that bound and the maximum absolute finite residual to be below $10^{-12}$. These checks address two explicit test functions. They use the analytic node-count and weight estimates and give no proof for general functions.

## Dimension four

[four.py](four.py) expands the products in (10) over exact rational numbers. The resulting six coefficients correspond to $X\otimes X$, $XH$, the grid sum of a second derivative, $H(0)$, $H''(0)$ and the mixed fourth derivative. It also checks the scalar residues in (14). The multiplicity check inspects all $23^4=279841$ ordered lattice quadruples with indices from $-11$ through $11$. It compares their exact orbit coefficients in (13) against the counts using the repeated-pair kernel, then checks the two-pair and single-value counts.

The numerical checks use positive and negative nodes, paired by evenness, at two cutoffs. Each positive root of $L(t^2)=0$ is located by bisection in a gap between consecutive square roots of poles. Besides testing the signs of the weights the script checks the residual of the numerator of $F'(t^2)$ directly. The roots of $J=c$ use separate intervals, including a root below $\pi$ for $c=-2/3$. For (10), (11) and (14) the script uses a symmetric product with four copies of the modulated spline transform from the dimension-three test, each of support radius $0.49$. At each parity the elementary symmetric functions of the signed grid masses give the four-index sums.

An extra test of the residue calculation for (12) uses the product
$$
 h(t,z,w)=q(t)r(z)r(w),\qquad
 q(t)=\cos(0.9t)\operatorname{sinc}^{10}(0.06t),\qquad
 r(z)=\operatorname{sinc}^{10}(0.0245z).
$$
The sum of the support radii is $1.99$. The first radius is $1.5$, large enough for the exceptional contour to be necessary. This product tests the residue identity before substituting signed-permutation symmetry in the central derivative, so the contribution at zero is $-4q(0)/5-6q''(0)$. Dropping the entire exceptional contour changes the result by more than $0.1$.

These dimension-four numerical tests use floating-point arithmetic. They check the signs and constants and do not bound rounding or truncation error. None of the numerical checks are assumptions of either proof.
