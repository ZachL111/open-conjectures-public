# The local random energy threshold for Gaussian Ising spin glasses

## 1. Model and statements

For integers $n\ge1$ and fixed $p\ge2$ let $G$ have independent standard normal coordinates indexed by all ordered $p$-tuples from $\{1,\ldots,n\}$, with repetitions allowed. Put

$$
v_\sigma=n^{(1-p)/2}\sigma^{\otimes p},\quad
H(\sigma)=G\cdot v_\sigma,\quad
R(\sigma,\tau)=\sigma\cdot\tau/n,\qquad \sigma,\tau\in\{-1,1\}^n.
$$

Thus $\mathbb E H(\sigma)H(\tau)=n R(\sigma,\tau)^p$. This is the pure Gaussian model of Borgs, Chayes, Mertens and Nair [1, §8.3]. We study the **distinct energy levels**. For even $p$ take one configuration per antipodal pair, for example the one with first coordinate positive. For odd $p$ take all configurations. Denote the resulting set by $S_n$ and its size by $M$, equal to $2^{n-1}$ or $2^n$, respectively. These conventions follow from the covariance. An energy difference vanishes identically only when $v_\sigma=v_\tau$, which includes antipodes for even $p$. Every other tie has probability zero, and for odd $p$ opposite rows give opposite energies.

All limits are as $n\to\infty$ at fixed $p$. Take deterministic $\alpha_n=nb_n\ge0$. Write

$$
\Delta_n=\frac{\sqrt{2\pi n}}{M}e^{n b_n^2/2},\qquad
\mathcal X_n=\sum_{\sigma\in S_n:H(\sigma)\ge\alpha_n}
 \delta_{(H(\sigma)-\alpha_n)/\Delta_n}. \tag{1}
$$

This is the reciprocal density scaling in [1, (1.5)–(1.6)], using the actual number of distinct energies. We ask for a rate-one Poisson process on the positive half-line and standard normal limits of the overlaps $\sqrt n R$ of the configurations at fixed distinct ranks above the level. This combination is called the local random energy model (local REM) law, following [1, 8]. We prove joint limits, including independence of the overlaps from the locations. Any missing rank can be assigned a dummy value when making a finite-$n$ comparison.

For a standard normal $Z$ define

$$
\begin{aligned}
\Phi(a)&=\mathbb E\log\cosh(a+\sqrt a Z)-a/2,\qquad a\ge0,\\
a_b(q)&=b^2 p q^{p-1},\\
\Psi_b(q)&=\Phi(a_b(q))-\tfrac12 b^2(p-1)q^p .
\end{aligned}
$$

For $p\ge3$ let

$$
c_p=\inf\{b>0:\Psi_b(q)\ge0\ \text{for some }0<q\le1\}. \tag{2}
$$

**Theorem 1.** For every fixed $p\ge3$, $0<c_p<\sqrt{2\log 2}$. The local REM law holds **if and only if**

$$
\frac{n c_p-\alpha_n}{\sqrt n}\ \longrightarrow\ +\infty . \tag{3}
$$

When it holds, all the pair overlaps on any fixed number of ranks converge jointly after scaling to independent standard normals, independently of the Poisson process. If $(\alpha_n-nc_p)/\sqrt n\to+\infty$, every fixed bounded interval is empty with probability tending to one. Within bounded multiples of $\sqrt n$ of $nc_p$ the unit Poisson conclusion fails. We do not determine the full point law inside that window.

In particular this answers the question in [1, §8.3] whether the law persists at $\alpha_n\sim\kappa n$ for small positive $\kappa$. The answer is yes for all $0<\kappa<c_p$. The characterization for arbitrary sequences also distinguishes approaches to the same limiting energy density. The scalar potential in (2) is related to the one used in tensor detection and spin glass thermodynamics [5, 6, 7]. Earlier sublinear results include [9, Theorem 3.2] in its own Hamiltonian convention. We derive the criterion for microscopic energy statistics directly, without assuming a limiting free energy formula.

**Theorem 2.** For $p=2$, suppose $b_n\to b\in[0,1/\sqrt2)$. Put

$$
v=-\tfrac12\log(1-2b^2),\qquad W=\exp(\sqrt v Z-v/2).
$$

The limit of $\mathcal X_n$ is a Poisson process with random constant rate $W$. The limiting rescaled overlaps are independent centered normals of variance $(1-2b^2)^{-1}$, independent of the limiting process. If $\liminf b_n\ge1/\sqrt2$, the process is empty on bounded intervals with probability tending to one. Thus the unit Poisson and standard normal law holds precisely for $b_n\to0$.

For a Poisson process of constant rate $w$, counts on disjoint bounded intervals are independent Poisson variables of means $w$ times length, with independent uniform locations given the counts. A random rate means that this description holds conditionally on that rate. Our convergence statements apply to the counts and ordered locations on bounded intervals with their pairwise overlap marks. For a positive linear energy in the nonempty regimes the proof works on bounded intervals on either side of the target in the same coordinates. Folding the two sides about the target then uses distance scale $\Delta_n/2$ for unit mean density. At zero we use (1) throughout.

### Conventions and the earlier question

The overlap here is the spin product of [2, arXiv (2.2)]. We follow the fair choice of representatives described in [1, p. 2, just below (1.2)], using independent sign choices. For even $p$ these choices give the same limits as the first-coordinate convention, since changing representatives multiplies the limiting independent symmetric normals by signs. In [1, arXiv (2.3), final manuscript (2.4)] the displayed arithmetic average over four sign choices would be identically zero if read literally. An average of the four **laws** corresponds to independent fair representatives. We give the result for both representative conventions and make no normal-limit claim for an identically zero average. Likewise a spectrum counting both copies of every identical level in even degree would have exact double points. These distinctions leave the question about distinct energy levels in [1, §8.3] unaltered.

### Why counting all configurations together fails

Bovier and Kurkova [3, §3.2, Conjecture 1] proposed an entropy bound to extend the factorial moment method to this scale. We disprove that bound in §2. At every fixed positive density in Theorem 1's Poisson regime, sufficiently high factorial moments of a bounded-interval count grow exponentially. The limiting law still holds. Our proof removes configurations that have a highly overlapping neighbor in the window. It proves that an otherwise typical tuple is lost with small conditional probability at **each** fixed order.

Section 3 analyzes the scalar criterion. Sections 4–6 control the removal by Gaussian conditioning, a comparison for an entire collection of overlap profiles and a small independent noise component. Section 7 identifies the limits of the remaining process. Section 8 supplies the Gaussian cycle statistics used for $p=2$. Sections 9–10 prove the other direction of (3), including equality at $nc_p$, by testing the environment conditional on a single energy. Section 11 derives the corresponding window for detection of a rank-one sign tensor. The appendix certifies $1.0855<c_3<1.0856$.

## 2. An entropy obstruction and exploding factorial moments

For $\ell$ spins write $m_{ij}$ for their overlaps, $B_{ij}=m_{ij}^p$ with diagonal one, and $\mathbf 1$ for the all-ones vector. The ratio in [3, (11)–(13)] is

$$
\frac{1-\ell^{-1}\mathbf1^\top B^{-1}\mathbf1}{I(m)} .
$$

Here $I$ is the entropy loss per spin per coordinate for prescribing the pair overlaps relative to independent fair signs. The conjectured bound is uniform over $\ell\ge2$ and feasible arrays. We use only strictly positive off-diagonal entries and invertible $B$.

**Theorem 3.** The supremum $\rho_p$ of [3, (13)] is infinite for every finite integer $p\ge3$. For each fixed $0<b<\sqrt{2\log2}$, at $b_n=b$ every sufficiently high fixed factorial moment of $\mathcal X_n([0,L])$ grows at least exponentially for every fixed $L>0$.

**Proof.** For an integer $d\ge2$, take independent signs of mean $1/d$ in an $\ell$-tuple. Every distinct pair has expected product $t=d^{-2}$. The column distribution has relative entropy $\ell\,J(1/d)$ from the fair product, where

$$
J(u)=\tfrac12\big((1+u)\log(1+u)+(1-u)\log(1-u)\big)
$$

on $[0,1]$, with $0\log0=0$. We have $J(u)\le u^2$ by $\log(1+x)\le x$. Consequently $0<I(m)\le d^{-2}$ for the array with all off-diagonal overlaps $t$.

Here are details of that assertion. The column probabilities are rational. For lengths divisible by a common denominator assign the exact corresponding numbers of each column. The logarithm of the number of these assignments is $n$ times their Shannon entropy up to $O_\ell(\log(n+1))$, by comparing $\log(k!)$ to the integrals of $\log x$ between successive integers. The assignments realize $m$, proving the required upper bound on the loss along these attainable sizes and also for the limiting entropy using neighborhoods. The same bound holds along all attainable lengths. If $D$ is a common denominator, choose one realization in each attainable residue class modulo $D$. At each sufficiently large attainable length concatenate the chosen realization for its class with the exact column counts on the remaining length. The fixed prefix changes the logarithm by at most a constant in the resulting lower bound. One can place an all-plus column first at a cost of only a constant factor. The convex dual formula [3, (12)] gives the same bounds directly. For any test coefficients, the log moment generating function of their centered pair statistic under fair signs is at least minus the relative entropy above, by changing to the biased product and applying Jensen's inequality. The expectation of the centered statistic is zero under that product. Taking only one positive coefficient sufficiently small gives a strictly negative log moment by its negative derivative at zero, hence strictly positive loss in the dual formula. For the counting definition, a single pair attaining positive overlap already incurs an exponential cost by the fair-sign bound proved in §4. This argument avoids any convention about exact rational overlaps at inadmissible lengths.

Set $\ell=1+d^{2p}$. The eigenvalues of $B$ are $1-t^p$ off $\mathbf1$ and $1+(\ell-1)t^p=2$ on it. The numerator is $1/2$, giving ratio at least $d^2/2$. This also disproves the proposed limiting value as $p$ increases.

To count the factorial moment take $d$ so large that $d^{-2}<b^2/4$. For every large $n$ round the column counts with total $n$ and one all-plus column fixed first. This changes their frequencies by $O_\ell(1/n)$, hence $B$ by $o(1)$. The rows are distinct and nonantipodal. The number of ordered tuples thus obtained is at least

$$
\exp\{n\ell(\log2-d^{-2})+o(n)\}.
$$

The $\ell$ energies have covariance $nB$ with the rounded overlaps. Integrating the Gaussian density over the box of side $L\Delta_n$ at $nb\mathbf1$, whose side vanishes exponentially, gives log probability

$$
-n\ell\log2+\frac{nb^2}{2}\left(\ell-\frac{\ell}{2}\right)+o(n).
$$

Indeed $\det B$ stays bounded away from zero for fixed $\ell$ and $\mathbf1^\top B^{-1}\mathbf1\to\ell/2$. Multiplication by the tuple count gives an exponential lower bound at order $\ell$. For any fixed integer $j>\ell$ the falling factorial $(N)_j=N(N-1)\cdots(N-j+1)$ dominates $(N)_\ell$ when $N\ge j$, while $(N)_\ell\le j^\ell$ for $N<j$. The assertion follows with $N=\mathcal X_n([0,L])$. $\square$

## 3. The scalar potential

Write $Y_a=a+\sqrt a Z$, $u(a)=\mathbb E\tanh(Y_a)$. We will use

$$
\Phi'(a)=u(a)/2,\qquad
u'(a)=\mathbb E\operatorname{sech}^4(Y_a),\qquad
(1-u)^2\le u'\le1-u . \tag{4}
$$

Indeed the density at $-y$ divided by that at $y$ is $e^{-2y}$. Pairing $y$ and $-y$ gives
$\mathbb E[g(Y_a)\tanh Y_a]=\mathbb E[g(Y_a)\tanh^2 Y_a]$
for bounded even $g$. For a function with bounded first two derivatives the derivative of its expectation is $\mathbb E[f'(Y_a)+f''(Y_a)/2]$ by differentiation for $a>0$ and integration by parts against the normal density. Use first $\log\cosh$, then $\tanh$, with the pairing identity for $g=1$ and $g=\operatorname{sech}^2$. The formulas extend to zero by continuity and integration. The inequalities follow from the mean and second moment of $\operatorname{sech}^2 Y_a$.

In particular $u$ increases from zero to one, $u(a)\le a$, and $\Phi(a)/a$ is strictly increasing for $a>0$. We have

$$
\partial_q\Psi_b(q)=\tfrac12 a'_b(q)(u(a_b(q))-q),\qquad
\partial_{b^2}\Psi_b(q)=\tfrac12 q^{p-1}\big(pu(a_b(q))-(p-1)q\big).
\tag{5}
$$

For $p\ge3$ and $b$ bounded, $\Psi_b$ is strictly negative near $q=0$ for $b>0$, uniformly in the sense that $p b^2 q^{p-2}<1$ suffices for strict decrease from zero. Thus $c_p>0$. At $q=1$ the identity $\log\cosh y=y-\log2+\log(1+e^{-2y})$ shows $\Psi_b(1)>b^2/2-\log2$. Hence $c_p<\sqrt{2\log2}$ by continuity. Compactness away from zero implies $\Psi_{c_p}\le0$ with equality at some $q_*>0$. It is interior since the first derivative in (5) is strictly negative at one. Thus $u(a_{c_p}(q_*))=q_*$. At every such contact, $\partial_{b^2}\Psi_{c_p}(q_*)=q_*^p/2>0$.

For later use, each fixed $0<r_0<1$ admits $\eta>0$ such that for $c_p/2\le b<c_p$,

$$
\max_{r_0\le q\le1}\Psi_b(q)\le-\eta(c_p-b). \tag{6}
$$

In a neighborhood of the compact contact set the derivative in $b$ is bounded below by a positive constant for $b$ close to $c_p$. On the compact remainder the maximum at $c_p$ is strictly negative. This proves (6) near $c_p$ and compactness gives the other $b$ in that range. For $p=2$ we use instead $\Psi_b(q)<0$ for $q>0$ and $0<b<1/\sqrt2$, by $u(2b^2q)<q$.

We need a lower bound on a contact for odd $p$. In fact every contact satisfies

$$
q_*>1-\frac1{p-1}. \tag{7}
$$

Let $A$ be the inverse of $u$ on $[0,1)$. With $q=q_*$ the contact equation is $\int_0^{A(q)}u(a)\,da=(1-1/p)q A(q)$. Inverting the integral gives $\int_0^q A(r)\,dr=q A(q)/p$, or equivalently

$$
\int_0^q (d-r) A'(r)\,dr=0,\qquad d=(1-1/p)q .
$$

By (4), $1/(1-r)\le A'(r)\le1/(1-r)^2$. The positive contribution is strictly greater than $d^2/2$, whereas the magnitude of the negative contribution is at most $(q-d)^2/(2(1-q)^2)$. This proves (7). In particular

$$
x^p-pq_*^{p-1}x+(p-1)q_*^p\ge0\qquad(-1\le x\le1).
\tag{8}
$$

For even $p$ this is convexity. For odd $p$ the only other possible minimum besides $q_*$ is $-1$ by differentiation. For $p=3$, $q_*\ge1/2$ suffices. For $p\ge5$, $p(1-1/(p-1))^{p-1}\ge p/4>1$ since $(1-1/m)^m$ increases for real $m\ge2$, by differentiating its logarithm and using $\log(1+v)<v$ for $v>0$.

## 4. Local conditioning and small overlaps

We first treat (3) for $p\ge3$, and $b_n\to b<1/\sqrt2$ for $p=2$. We can pass to subsequences with $b_n$ convergent in either case, since $0\le b_n$ and the successful limits for $p\ge3$ do not depend on its limit. Write $b'=b_n$. In both cases $\Delta_n$ is exponentially small. Fix $L>0$, call $[nb',nb'+L\Delta_n]$ the window, and call a representative whose energy belongs to it a hit.

Choose $D_n\to\infty$ with $D_n\le\log n$, and when $p\ge3$ require $D_n=o(\sqrt n(c_p-b'))$. Such a choice exists by (3). Put $\delta=D_n/\sqrt n$. A tuple of $k$ representatives is good if its pair overlaps all have absolute value at most $\delta$. The integer $k\ge1$ is arbitrary but fixed throughout each estimate.

**Lemma 1 (isolation).** Conditional on the energies of a specified good tuple taking any prescribed values in the window, the probability that an additional hit has absolute overlap greater than $\delta$ with one of its members is $o(1)$, uniformly over the tuples and values, aside from irrelevant null endpoint values. Here an additional hit excludes those representatives themselves. For odd $p$ an antipode of a hit with strictly positive energy cannot be another hit.

The proof occupies §§4–6. Let $s^1,\ldots,s^k$ be the given spins. Write $C_{ij}=R(s^i,s^j)$ and $B_{ij}=C_{ij}^p$. Then

$$
\|C-\mathrm{Id}\|\le k\delta,\qquad \|B-\mathrm{Id}\|\le k\delta^p
$$

in operator norm by the maximum absolute row sums. Both are invertible for large $n$. For each candidate $\tau$ put

$$
m_i=R(\tau,s^i),\qquad
y=C^{-1/2}m,\qquad r=|y|,\qquad w_i=m_i^p.
$$

If $Q$ is the $n$ by $k$ matrix with columns $s^i$ multiplied on the right by $C^{-1/2}$, then $Q^\top Q=n\,\mathrm{Id}$ and $Q^\top\tau/n=y$. Thus $r\le1$, $|m|\le(1+k\delta)^{1/2}r$, and $|m_i|\le r$. Each row of $Q$ is bounded by a constant depending only on $k$.

At pinned energies $n z_i$ the conditional law of the field is

$$
n w^\top B^{-1}z+G\cdot(\mathrm{Id}-P)v_\tau,
\tag{9}
$$

where $P$ is the orthogonal projection onto the span of $v_{s^i}$ and $G$ is fresh standard Gaussian noise. This follows by the orthogonal decomposition of a Gaussian vector, whose perpendicular part is independent of its projection by factorization of the normal density. The residual variance is $n(1-w^\top B^{-1}w)$.

For $\tau\ne\pm s^i$ this variance divided by $n$ is at least $n^{-p(k+1)}$. Indeed the spin vectors $s^i$ are linearly independent. If the tensor of $\tau$ is in the span of their pure tensors, contracting the first slot by any linear functional annihilating all $s^i$ shows $\tau$ belongs to their span. In its expansion there, two nonzero coefficients would give a nonzero mixed tensor coordinate in the corresponding basis, impossible for a combination of their pure powers. One coefficient forces equality up to sign. Thus the enlarged normalized tensor Gram determinant is positive and at least $n^{-p(k+1)}$ by clearing denominators. Divide by $\det B\le1$ to get the assertion, since orthogonalizing unit vectors cannot increase their volume.

### 4.1. The cost of projecting a sign vector

For a uniform sign vector $\tau$ on the whole cube and unit vector $d\in\mathbb R^k$,

$$
\Pr\{d\cdot y\ge u\}\le e^{-nJ(u)}\qquad(0\le u\le1). \tag{10}
$$

Indeed its exponential moment with exponent $nh d\cdot y$, $h\ge0$, is $\prod_i\cosh(h(Qd)_i)$. The function $x\mapsto\log\cosh(h\sqrt x)$ is concave on $x\ge0$, since $\tanh t/t$ decreases for $t>0$ by differentiation. Hence the product is at most $\cosh(h)^n$. Minimize the exponential bound by $\tanh h=u$ or take the limit at one. This also proves the single-pair bound used in §2. The series for $J'(u)=\operatorname{arctanh}(u)$ gives $J(u)\ge u^2/2+u^4/12$.

We split at a fixed $r_0$. Take $r_0=367/1000$ for $p=3$, $r_0=1/2$ for even $p$, and $r_0=51/100$ for odd $p\ge5$. On $r\le r_0$ the residual variance divided by $n$ is at least $1/2$ for all sufficiently large $n$, since $|w|^2\le |m|^{2p}$. From (9), the conditional probability of the candidate lying in the window is at most

$$
\frac{C_L}{M}\exp\{n((b')^2+o(1))r^p\}. \tag{11}
$$

To see this, write $\mu=w^\top B^{-1}z$. An energy $nu$ in the window has conditional log density relative to the unconditioned one at $nb'$ at most a bounded constant plus $n((b')^2-(u-\mu)^2)/2$, by dropping the variance reduction in the exponent. Since $u\ge b'\ge0$, this extra exponent is at most $nu|\mu|$. We have $\sum_i|m_i|^p\le |m|^p$, $B^{-1}z=b'\mathbf1+o(1)$ entrywise, so $u|\mu|\le((b')^2+o(1))r^p$. The errors are uniform. Constants may depend on $k,p,L$ and the chosen limiting density.

For $r\le r_0$ there is fixed $\eta>0$ such that $J(r)-((b')^2+o(1))r^p\ge 2\eta r^2$. For $p=2$ this uses $b^2<1/2$. For $p\ge3$ use $2\log2<1.39$, which follows by the positive exponential series at $0.695$. For $p=3$, $1/2+r^2/12-1.39 r$ is decreasing and strictly positive at $0.367$. For $p\ge4$, $1.39(0.51)^2<1/2$ suffices.

For completeness, bound the sum of (11) over $\delta<r\le r_0$ without a polynomial loss. Cover the unit sphere in fixed dimension $k$ by a finite net of directions so that for every $y$ some $d$ has $d\cdot y\ge(1-\varepsilon)r$. In a shell $x<r\le (1+\varepsilon)x$ the fraction of configurations is at most a constant times $\exp(-nJ((1-\varepsilon)x))$ by (10). Passing from the whole cube to $S_n$ costs at most a factor two. For sufficiently small fixed $\varepsilon>0$ the exponent after using (11) is at most $-\eta nx^2$, since $J'(x)/x$ is bounded on this range. The shell lower endpoints are $\delta(1+\varepsilon)^j$. The sum is $o(1)$ since $(1+\varepsilon)^{2j}\ge1+2j\varepsilon$ and $n\delta^2\to\infty$. The same argument covers all $r>\delta$ when $b_n\to0$, using the following modification near one. On $r>r_0$ replace the density prefactor by the polynomial from the Gram determinant bound, still with exponent $o(n)$, and use (10) at a fixed positive projection. The exponential cost absorbs the polynomial. Thus we need only treat $r>r_0$ when $b_n$ has positive limit.

## 5. A comparison for large projections

For a deterministic set $\mathcal A$ of candidates with $r>r_0$ consider the sum

$$
Z_{\mathcal A}=2^{-n}\sum_{\tau\in\mathcal A}
\exp\{b'H(\tau)-n(b')^2/2+n(b')^2\textstyle\sum_i m_i^p\},
\tag{12}
$$

where here $H$ is an unconditioned field. The deterministic shift approximates the regression in (9). We need a bound uniform even as $b'$ approaches $c_p$.

Partition the unit sphere of directions $y/r$ into a fixed finite number of sets such that within each set dot products are at least $0.999$, using a finite cover by sufficiently small balls and first membership. Use one such sector for $\mathcal A$, omitting the empty ones. We claim

$$
\mathbb E\log Z_{\mathcal A}
\le n\max_{r_0\le r\le1}\Psi_{b'}(r)
    + O_k(n\delta+\sqrt n+\log(n+1)). \tag{13}
$$

### 5.1. Gaussian interpolation

For $\tau,\tau'$ in the sector let $x=R(\tau,\tau')$, $q=\sqrt{r r'}$. Projection and Cauchy–Schwarz give

$$
x\ge 0.999rr'-\sqrt{(1-r^2)(1-r'^2)}
  \ge1.999 q^2-1.
$$

Consequently

$$
x^p-p q^{p-1}x+(p-1)q^p\ge0. \tag{14}
$$

For even $p$ this is convexity. For $p=3$ the expression is $(x-q)^2(x+2q)$ and $1.999r_0^2-1+2r_0>0$. For odd $p\ge5$ we have $x\ge-q$ since $1.999r_0^2-1+r_0>0$. On $[-q,1]$ differentiation gives the minimum at $q$.

Put $a=a_{b'}(r)$ for each $\tau$. Compare the centered fields

$$
X_\tau=b'H(\tau)+b'\sqrt{(p-1)n}\,r^{p/2}Z,\qquad
Y_\tau=\sqrt a\, g\cdot\tau ,
$$

with $Z$ a single independent standard normal and $g$ a vector of independent standard normals, independent of $X$. The scalar $Z$ is shared by the whole sector. Its addition can only increase the expected log sum in (12), by convexity of log sum exp along a line (the second derivative is a variance). The covariance difference $D_{\tau\tau'}$ of $X$ minus $Y$ is precisely $(b')^2 n$ times (14), entrywise nonnegative. The diagonal can vary with $\tau$.

In the log sum replace $b'H(\tau)$ by

$$
\sqrt t\,X_\tau+\sqrt{1-t}\,Y_\tau+(1-t)D_{\tau\tau}/2.
$$

The derivative of the expectation for $0<t<1$ is $-\mathbb E\sum_{\tau,\tau'}P_\tau P_{\tau'}D_{\tau\tau'}/2\le0$, with $P_\tau$ the normalized summands. Indeed the derivative of a weight in a field entry is $P_\tau(\mathbf1_{\tau=\tau'}-P_{\tau'})$. Gaussian integration by parts gives this derivative contracted with the covariance difference and divided by two. The diagonal first term cancels the deterministic correction. The sums are finite with bounded weights and derivatives, and continuity at the endpoints follows by bounding changes of log sums by maximum changes of exponents. Thus the expected log sum at $t=0$ is an upper bound. Using a single shared scalar is what permits comparison for varying $r$ without replacing $r$ by a fixed mesh point.

### 5.2. Evaluating the upper bound

For fixed $m$ (and hence $y,r$), $|m|^p\le r^p+O_k(\delta)$. To upper bound the sum at $t=0$, add the linear form $(a/r)(Qy)\cdot\tau$ and subtract $n a r$, identical on this profile. Extend the remaining linear-field sum to the entire cube. Its normalized logarithm before division by $n$ is

$$
\sum_{j=1}^n\log\cosh(\sqrt a\,g_j+h_j),\qquad h=(a/r)Qy,\qquad |h|^2=na^2 .
\tag{15}
$$

Its mean is at most $n\mathbb E\log\cosh(\sqrt a Z+a)$. In fact $F(v)=\mathbb E\log\cosh(\sqrt a Z+v)$ is even with $F''(v)=\mathbb E\operatorname{sech}^2(\sqrt a Z+v)$ nonincreasing for $v\ge0$. Express $\operatorname{sech}^2$ as an integral of indicators of centered intervals over its levels. The Gaussian mass in each interval decreases with the displacement, by differentiation at its two endpoints. Thus $F'(v)/v$, the average of $F''$ from zero to $v$, decreases, proving concavity in $v^2$. Jensen's inequality gives the bound. Together the deterministic terms per site besides the $O_k(\delta)$ error are at most

$$
(b')^2r^p-(b')^2/2+
 \tfrac12(b')^2[1+(p-1)r^p-p r^{p-1}]-ar
=-a/2-\tfrac12(b')^2(p-1)r^p.
$$

This gives exactly the potential in (13).

To take the maximum before expectation, the expected supremum of the absolute centered deviations of (15) is $O_k(\sqrt n)$. Here are details. Enlarge the parameters $(\sqrt a,(a/r)y)$ to a fixed rectangular box in $\mathbb R^{k+1}$ and write the argument as $z_0 g_j+(Q z_{1:k})_j$. For the centered sum and every mixed derivative differentiating each parameter at most once, the second moment at a fixed point is $O_k(n)$ uniformly over the box. Indeed the summands are independent and centered. The rows of $Q$ are bounded, all positive-order derivatives of $\log\cosh$ are bounded (successively differentiate polynomials in $\tanh$), and the undifferentiated function has at most linear growth. The same bounds justify differentiation of the means. By iterating the fundamental theorem of calculus from one corner of the box, the absolute supremum is bounded by the absolute value at that corner plus the sum over nonempty coordinate subsets of integrals of absolute mixed derivatives over the corresponding faces. The expected bound follows by Cauchy–Schwarz. Finally there are at most $(n+1)^k$ profiles. The log of the sum costs at most $k\log(n+1)$ beyond the maximum. This proves (13).

We will repeatedly use that the logarithm of a sum of exponentials of affine forms in standard Gaussian coordinates with linear parts of norm at most $B_0$ has variance at most $\pi^2 B_0^2/4$. Indeed its gradient is a convex combination of the linear parts. Between independent copies $G_0,G_1$ use the path $G_0\cos t+G_1\sin t$, $0\le t\le\pi/2$. Its derivative is a standard normal vector independent of the point on the path, by zero covariance. The squared derivative of the function along the path has expectation at most $B_0^2$. Integrating by Cauchy–Schwarz gives even the stated bound on the mean squared difference. This argument works with any independent standard Gaussian coordinates spanning the underlying space.

## 6. From a sum of weights to exclusion at a microscopic scale

Keep $b'$ tending to a positive limit as in §4. Let $d_n=c_p-b'$ for $p\ge3$ and $d_n=1$ for $p=2$. Then $d_n\sqrt n\to\infty$ and $\delta=o(d_n)$. By (6), or strict negativity on a compact interval in the other cases, (13) is at most $-2\eta n d_n$ eventually for some $\eta>0$ (decrease $\eta$ as necessary). The variance bound with $B_0=b'\sqrt n$ and the fixed sector count imply a bound $-\eta n d_n$ with probability tending to one for the log of the sum over all large projections. All these statements are uniform over the pinned good tuples.

To use this bound in an exponentially narrow interval, realize (9) as $H^0_\tau+H^1_\tau$ where

$$
\begin{aligned}
H^0_\tau&=n w^\top B^{-1}z+\sqrt{1-\epsilon^2}\,G\cdot(\mathrm{Id}-P)v_\tau,\\
H^1_\tau&=\epsilon\,G'\cdot(\mathrm{Id}-P)v_\tau,\qquad \epsilon=n^{-2},
\end{aligned}
$$

and $G,G'$ are independent standard normal vectors. Up to reducing $\eta$ the preceding high-probability log bound holds for

$$
2^{-n}\sum_{r>r_0}\exp\{b'H^0_\tau-n(b')^2/2\}.
\tag{16}
$$

Indeed the change of the deterministic part of each exponent from (12) is $O_k(n\delta^p+\Delta_n)$ since $z=b'\mathbf1+O_L(\Delta_n/n)$. Removing the Gaussian projection costs at most $O(\sqrt n)\|PG\|=O_p(\sqrt n)$ uniformly, since $P$ has rank $k$. Also $\max_\tau |G\cdot v_\tau|=O_p(n)$ by the normal exponential moment and a union bound over $2^n$ configurations. The factor $\sqrt{1-\epsilon^2}$ thus costs $O_p(n\epsilon^2)$ including the projection estimate. Here and below $O_p$ and $o_p$ denote respectively boundedness and convergence to zero in probability on the indicated scale. The tail estimate used here and in §10 is $\Pr\{|Z|\ge t\}\le2e^{-t^2/2}$ for $t\ge0$, obtained by applying Markov's inequality to $e^{\pm t Z}$ and completing the square.

With probability tending to one $\max_\tau|H^1_\tau|\le1$, by the same union bound since its variances are at most $n^{-3}$. On that event any hit has $H^0_\tau$ within two of $nb'$ eventually. Conditional on $G$ satisfying the log bound for (16), at most

$$
2^n\exp\{-n(b')^2/2+2b'-\eta n d_n\}
$$

candidates with large projections meet this last constraint. For each such candidate other than a pinned spin or its antipode, the **unrestricted** independent noise $H^1_\tau$ has density bounded by a polynomial in $n$ by the determinant estimate of §4. We do not condition this noise on the maximum bound. A union bound for the candidate list therefore costs at most its size times $L\Delta_n$ times that polynomial. This tends to zero since $2^n/M\le2$ and $nd_n\gg\log n$, where $\gg$ means a ratio tending to infinity. Adding the probabilities of the two bad events proves the large-projection assertion. Together with (11) and $|m_i|\le r$ this proves Lemma 1. $\square$

## 7. Removing neighbors and recovering the point law

Delete every hit that has **another** hit in the window with absolute overlap above $\delta$, testing against the original list. The expected number deleted tends to zero by Lemma 1 for one pin and the bounded first moment. Indeed $M$ times the one-spin window probability tends to $L$ by the normal density and (1). With probability tending to one the list is unchanged. All surviving tuples are good. For each specified good tuple conditioned on its hits the probability of any deletion of a member is uniformly $o(1)$ by Lemma 1. These two uses of the lemma are distinct. Agreement in probability of the two lists alone would not justify a factorial moment calculation.

### 7.1. The density on good tuples

For fixed $k$, sum a bounded continuous test of locations $x_1,\ldots,x_k$ and marks $z_{ij}=\sqrt n R(s^i,s^j)$ over ordered distinct $k$-tuples of surviving hits in $[0,L]$. To compute its expectation sample the $k$ representatives independently and uniformly from $S_n$, retain good tuples only, and integrate the joint density of the pinned energies times $M^k\Delta_n^k$. The good condition already enforces distinctness. Apart from the conditional survival factor just justified, this is a factorial integral for the surviving process. The resulting density factor on the location cube is, uniformly on good tuples,

$$
(\det B)^{-1/2}
\exp\left\{\tfrac12 n(b')^2(k-\mathbf1^\top B^{-1}\mathbf1)+o(1)\right\}.
\tag{17}
$$

The error is $O_{k,L}(b'\Delta_n+\Delta_n^2/n)$ because $\|B^{-1}\|$ is bounded. Using $B^{-1}=\mathrm{Id}-(B-\mathrm{Id})+O_k(\delta^{2p})$ and $\det B=1+o(1)$, (17) tends uniformly to one for $p\ge3$ since $n\delta^p\to0$. For $p=2$ it is

$$
(1+o(1))\exp\{(b')^2\textstyle\sum_{i<j}z_{ij}^2\}. \tag{18}
$$

Under independent uniform sampling the mark vector tends to independent standard normals. In each random coordinate of the spins, the vector of pair products has mean zero and identity covariance by independence of the signs. The possible fixed first coordinate contributes a deterministic $O_k(1/\sqrt n)$. Multiplying the one-coordinate characteristic function expansions $1-|t|^2/(2n)+O_t(n^{-3/2})$ gives the standard Gaussian limit. To justify the passage to distributions, adding independent normals of variance $\varepsilon^2$ in each coordinate makes densities the inverse Fourier integrals of the characteristic functions times $e^{-\varepsilon^2|t|^2/2}$ by averaging the Gaussian integral. That integral follows in one dimension by integration by parts for the characteristic function and then by multiplication. Integrable domination gives convergence on compact rectangles, and uniform second moments control tails. Removing the noise costs at most the Lipschitz constant times its mean norm for bounded Lipschitz tests. Approximating continuous tests uniformly on compact boxes then suffices. The good condition has probability tending to one by second moments.

For (18) we need uniform integrability **on the good set**. For any small $\eta>0$ and all large $n$,

$$
\Pr\{|z|>x,\ \text{good}\}\le C_{k,\eta}\exp(-(1/2-\eta)x^2),
\qquad x\ge1.
\tag{19}
$$

Indeed $|z|$ there is at most $k\log n$. Use a fixed finite net with $d\cdot z\ge(1-\eta/2)|z|$ for some direction $d$. The log exponential moment of $t d\cdot z$ for $0\le t\le k\log n$ is at most $t^2/2+O_k((t+t^3)/\sqrt n)$ by the bounded one-coordinate Taylor expansion. Take $t=(1-\eta/2)x$ and sum over the net. At $k=1$ there is no mark to bound. Choose $\eta$ so that the exponent coefficient exceeds $(b')^2$ by a fixed positive amount. Integration of the tail, or summation over unit intervals of $|z|^2$, proves the assertion. Thus all integrated errors from (17) and deletion tend to zero even for bounded tests of the environment as well.

For $p\ge3$ the resulting limiting factorial measures are Lebesgue measure on the location cube times independent standard normal marks, one per unordered pair. For $p=2$ multiplication of the Gaussian densities by (18) changes the mark variance to $(1-2b^2)^{-1}$ and multiplies total mass by

$$
(1-2b^2)^{-\binom{k}{2}/2}=\exp\big(\tbinom{k}{2}v\big).
\tag{20}
$$

These moments alone would not identify a lognormal rate. We next specify the extra information used to do so.

### 7.2. A bounded-rate identification argument

For $p=2$ let $C_{n,j}$ be the standardized cycle statistics of §8 and put

$$
\lambda=\sqrt2 b,\quad d_j=\lambda^j/\sqrt{2j},\quad
v_m=\sum_{j=1}^m d_j^2,\qquad U_{n,m}=\sum_{j=1}^m d_j C_{n,j}.
$$

Then $v_m\uparrow v$ by the logarithm series. Lemma 2 below says that under conditioning on the $k$ energies in (17) these first $m$ cycle statistics converge jointly to independent normals of unit variance and means $k d_j$. The convergence is uniform over good tuples and window locations for each bounded continuous test. It also holds without any pins for $k=0$. Hence inserting a bounded continuous function $g(U_{n,m})$ into the preceding factorial integrals multiplies the limiting answer for $p=2$ by
$\mathbb E g(\sqrt{v_m}Z+k v_m)$.
Including (20) and then sending $m\to\infty$ gives

$$
e^{\binom{k}{2}v}\mathbb E g(\sqrt v Z+kv)
=\mathbb E[g(\sqrt v Z) W^k].
\tag{21}
$$

This is completion of the square in the normal density. For $p\ge3$ take $U_{n,m}=0$, $W=1$ and $v=0$ in what follows.

Here is a direct inversion. For each $k\ge0$ consider a bounded nonnegative continuous test $f$ of an ordered tuple of size $k$, with its internal marks, taking $f=1$ for $k=0$. Multiply by $0\le g\le1$ continuous of compact support as in (21). To bound the test restricted to exactly $k$ surviving hits, multiply the test for each ordered tuple of length $k$ by

$$
\sum_{j=0}^{J_0}(-1)^j\binom{N-k}{j},
$$

where $N$ counts surviving hits in the window. For $N=k$ this is one. For $N>k$ it equals $(-1)^{J_0}\binom{N-k-1}{J_0}$ by cancellation. Thus even and odd cutoffs give upper and lower bounds. Each term is the corresponding ordered factorial integral at order $k+j$, divided by $j!$, ignoring the last $j$ locations and all marks involving them. Those extra locations give a factor $L^j$. Write $F_k$ for the integral of $f$ over $[0,L]^k$ against Lebesgue measure and the limiting independent normal marks of the appropriate variance.

Take $n\to\infty$ in the bounds for fixed $m,J_0$, then $m\to\infty$. By (21) the bounds equal

$$
F_k\ \mathbb E\!\left[g(\sqrt v Z)W^k
\sum_{j=0}^{J_0} \frac{(-LW)^j}{j!}\right].
$$

On the support of $g$, $W$ is bounded, so both bounds tend to $F_k\mathbb E[g(\sqrt v Z)W^k e^{-LW}]$. More precisely these successive bounds enclose the iterated lower and upper limits, without assuming a limit for the weighted exactly-$k$ test. The latter test without $g$ differs in expectation by at most $k!\|f\|_\infty\mathbb E[1-g(U_{n,m})]$, since on exactly $k$ points there are $k!$ tuples. Using the unpinned convergence and cutoffs equal to one on increasing compact intervals makes this error arbitrarily small after the two limits. We have therefore obtained the unweighted limit $F_k\mathbb E[W^k e^{-LW}]$.

Dividing by $k!$ identifies the count probabilities and the marked locations up to uniform reordering. Sorting the locations is continuous away from ties. For an explicit approximation one may exclude pairs of locations within $\varepsilon$ using continuous cutoffs. The limiting Lebesgue measure of the excluded set tends to zero. The resulting count probabilities sum to one by the exponential series, so no mass escapes to infinite counts. The original and surviving lists agree with probability tending to one. Since $W>0$ almost surely, the chance of fewer than any fixed number of points tends to zero as $L$ increases in the limit. This proves the rank and independence assertions. The same proof applies to any bounded two-sided interval of scaled locations about a positive linear energy in these regimes, replacing the length $L$ throughout by the interval length. The entire energy window is then positive for large $n$ and the exponentially small shift of its lower end changes the exponent bounds by $o(1)$.

## 8. Cycle statistics and the two-spin law

Write the two-spin field as

$$
H(\sigma)=(2n)^{-1/2}\sigma^\top A\sigma,\qquad
A=(G+G^\top)/\sqrt2 .
$$

The upper entries are independent centered normals of variance one off diagonal and two on it. Use the cycle method of Banerjee and Belius [4, §§1.3, 2 and 3]. Here we need the statistics with several energies fixed exactly. Define

$$
\begin{aligned}
C_{n,1}&=(2n)^{-1/2}\operatorname{tr} A,\\
C_{n,2}&=n^{-1}\sum_{i<j}(A_{ij}^2-1),\\
C_{n,l}&=(2l n^l)^{-1/2}\!
\sum_{i_1,\ldots,i_l\ {\rm distinct}}
A_{i_1i_2}\cdots A_{i_li_1},\qquad l\ge3.
\end{aligned}
$$

**Lemma 2.** For each fixed $m$ the first $m$ statistics converge jointly to independent standard normals. Given a good $k$-tuple pinned to the window as in §4 with $b_n\to b<1/\sqrt2$, the same conclusion holds after subtracting $k(\sqrt2 b)^l/\sqrt{2l}$ from coordinate $l$. For one pin it holds more generally along any prescribed pin values $n z_n$ with $z_n\to b$ finite, without the upper bound on $b$.

**Proof.** First use the unconditioned matrix. The first statistic is already standard normal and independent of the rest. In any fixed product of the remaining coordinates, expand the factors of lengths at least three in simple cycles, and each length-two factor in centered edge squares. Consider an equality pattern of vertices in the product. Let $D$ be the sum of the lengths of all factors. An assignment to $h$ distinct vertices contributes in total at most $O(n^{h-D/2})$, since there are at most $n^h$ assignments with bounded moments and fixed normalizing constants.

To have nonzero expectation each edge used by ordinary cycles must occur there at least twice, by symmetry even in the presence of centered squares. The union of those cycles has minimum degree two on its vertices, so their number is at most its edge count, itself at most half the sum of ordinary lengths. Each edge used only in square factors needs at least two such factors by centering and adds at most two vertices. Consequently $h\le D/2$. Equality forces all ordinary edges to occur exactly twice with a union of disjoint simple cycles, so the cycles pair identically. No square factors then use ordinary edges, and square factors occur in pairs on separate new edges. All other patterns vanish in the limit. For each paired cycle of length $l$ the first ordering gives asymptotically $n^l$ choices, the second $2l$ choices, and the moment of its edges is one, cancelling the squared normalizer. For a pair of square factors there are asymptotically $n^2/2$ edge choices and variance two, by the fourth moment of a normal. Disjointness costs a factor tending to one for fixed lengths. This gives precisely the pairings of independent standard normals. The normal moments follow directly by integration by parts. To pass from moments to laws, expand the characteristic function of each fixed linear combination to order $2j-1$. The remainder is bounded by the moment of order $2j$ divided by $(2j)!$ at unit argument. Its upper limit is $(\operatorname{Var}_{\rm lim}/2)^j/j!$, tending to zero. The smoothing argument of §7.1 finishes the joint convergence.

In the conditioning represent the new symmetric matrix as $A+D$ with $A$ fresh and

$$
D_{ij}=n^{-1/2}\sum_{h=1}^k t_h s_i^h s_j^h,\qquad
t=\sqrt2\, B^{-1}\big(z-(H_A(s^h)/n)_{h=1}^k\big).
\tag{22}
$$

This is (9) written as a correction to the original matrix, since it changes the vector of normalized pinned energies by $Bt/\sqrt2$ and uses only the projected directions. Uniformly $t_h\to\lambda=\sqrt2 b$ in probability. We verify the expansion first with bounded deterministic coefficients. Its mixed terms vanish coefficientwise in mean square, so random dependence of the bounded-in-probability $t_h$ on the matrix is harmless.

For length one the trace shift is $\sum_h t_h/\sqrt2$. At length two the linear term has coefficients of variance $O(1/n)$ by independence of the edges. The deterministic quadratic term is
$\frac12\sum_{h,j}t_h t_j(C_{hj}^2-1/n)$.
For an ordinary cycle of length $l$, retain $0<u<l$ noise edges. These form a union of paths with at least $u+1$ vertices. In a second moment the noise edge sets must match, since within either cycle all its edges are distinct. Thus at most $O_l(n^{2l-u-1})$ pairs of index sequences contribute. Squared normalization and the powers of $n$ from $D$ give $O_l(n^{-2l+u})$, sufficient for vanishing. The purely deterministic term is

$$
\frac1{\sqrt{2l}}\sum_{h_1,\ldots,h_l}
\prod_{i=1}^l t_{h_i} C_{h_i,h_{i+1}}+o_p(1),\qquad h_{l+1}=h_1.
$$

Indeed removing the distinctness restriction costs $O(1/n)$ for bounded coefficients and allows factorization of the vertex sums. Only constant choices of $h_i$ survive. Together these shifts give the claim, with bounds independent of the good tuple and bounded pins approaching the same value. $\square$

### 8.1. Empty windows for the two-spin model

Set $d_j^*=1/\sqrt{2j}$, $V_m=\sum_{j\le m}(d_j^*)^2$ and $S_m=\sum_{j\le m} d_j^* C_{n,j}$. Consider the event $E_m=\{S_m>V_m/2\}$. Its unconditioned probability has upper limit at most $4/V_m$ by Lemma 2 and the second moment of a normal. Given one energy $nz_n$ with $z_n$ converging to any finite $z\ge1/\sqrt2$, its complement has the same upper bound, since the limiting mean is at least $V_m$ and limiting variance $V_m$. If $z_n\to+\infty$, (22) with one pin gives the deterministic terms a leading positive term of order $z_n^m$ in $S_m$ (order $z_n$ for $m=1$). All mixed terms have lower degree with bounded-in-probability coefficients, by the same coefficient estimates, and the leading coefficient tends to a strictly positive number. Hence the complement probability tends to zero. The bound holds uniformly for $z_n\ge b_n$ when $\liminf b_n\ge1/\sqrt2$, by subsequence extraction.

For any $b_n\ge0$ the expected number of hits in (1) up to $L$ is at most $L$ by monotonicity of the normal density on the positive half-line. Integrating the conditional bound for each hit, the upper limit of the probability of any hit is at most $4(1+L)/V_m$. Let $m\to\infty$. This proves the empty-window assertion of Theorem 2. For $0<b<1/\sqrt2$ the limiting void probability $\mathbb E e^{-LW}$ is strictly greater than $e^{-L}$ for $L>0$ by strict convexity. Taking subsequences proves the claimed if and only if for $p=2$. $\square$

## 9. A test at the critical density

Return to fixed $p\ge3$. Write $c=c_p$ and choose a contact $q_*$ as in §3. Consider the normalized partition function

$$
\mathcal L_b(X)=2^{-n}\sum_{\tau\in\{-1,1\}^n}
 \exp\{b X\cdot v_\tau-b^2 n/2\}.
\tag{23}
$$

The sum uses the entire cube in both parities. Its expectation at $X=G$ is one. A single energy condition will force this statistic to be large with nonvanishing probability, including at the critical target itself. The distinction between conditioning a direction and shifting it by a deterministic mean is important on this scale.

### 9.1. A lower bound with a shifted mean

For every fixed sign vector $\sigma$ and $b\ge0$ we claim

$$
\frac1n\mathbb E\log\mathcal L_b(G+b v_\sigma)\ge \Psi_b(q_*) .
\tag{24}
$$

We include the comparison in detail. Use a uniform hidden sign vector $\sigma$, independent of standard Gaussian noises $G,g$ of dimensions $n^p,n$. The expected log on the left is unchanged since multiplying coordinates by the corresponding signs preserves the noise law and permutes the cube. Let $a=b^2 p q_*^{p-1}$ and use two independent observations

$$
X=\sqrt t\,b v_\sigma+G,\qquad Y=\sqrt{(1-t)a}\,\sigma+g .
$$

Their likelihood ratio to pure noise, averaged over a uniform trial spin $\tau$, is the normalized sum of exponentials with exponents

$$
\sqrt t\,b X\cdot v_\tau+\sqrt{(1-t)a}\,Y\cdot\tau
-\tfrac n2[t b^2+(1-t)a].
$$

This follows by division of Gaussian densities. Conditional on $X,Y$ the law of the hidden spin is exactly the normalized weights. Write brackets for independent draws $\tau,\tau'$ from these weights.

Let $F(t)$ be the expected log likelihood ratio divided by $n$ under these observations. Substituting the noises, differentiate on $0<t<1$. For the tensor part the derivative before dividing by $n$ has expectation

$$
b^2\mathbb E\langle v_\sigma\cdot v_\tau\rangle
-\tfrac12 b^2 n
+\tfrac12 b^2\mathbb E\langle n-v_\tau\cdot v_{\tau'}\rangle .
$$

The last term is Gaussian integration by parts on $\frac{b}{2\sqrt t}G\cdot v_\tau$ inside the weighted average. The first term equals $b^2\mathbb E\langle v_{\tau'}\cdot v_\tau\rangle$ by the conditional law. The linear part has the same computation with opposite sign, $a$ replacing $b^2$, and spin vectors in place of tensors. Thus

$$
F'(t)=\tfrac12\mathbb E\langle b^2 R(\tau,\tau')^p-a R(\tau,\tau')\rangle
\ge -\tfrac12 b^2(p-1)q_*^p
$$

by (8). As in §5 all derivatives on compact interior time intervals are dominated by integrable functions for fixed $n$, and endpoint continuity follows from the finite sums. At zero the independent signs factorize, giving $F(0)=\Phi(a)$. At one we have the left side of (24), proving it.

### 9.2. A band with appreciable weight after exact conditioning

Fix $\sigma$ and write $\rho=R(\sigma,\tau)$. For even $p$ use both signs of $\tau$ in (23), but identify their equal summands when convenient. Given $H(\sigma)=ny$, the environment is distributed as

$$
X_y=(\mathrm{Id}-P_\sigma)G+y v_\sigma ,
$$

where $P_\sigma$ projects onto $v_\sigma$. Couple all $y$ by this same residual. For $0<\eta<1/2$ use the band

$$
\mathcal B=\{\tau:\eta\le|\rho|\le1-\eta,\ \rho^p>0\}.
$$

Let $\mathcal L_b^{\mathcal B}$ restrict (23) to this band, keeping the normalization. There exists fixed $\eta>0$ such that for every $\varepsilon>0$ there is $C_\varepsilon<\infty$ with

$$
\Pr\{\log\mathcal L_c^{\mathcal B}(X_c)\ge-C_\varepsilon\sqrt n\}
\ge1-\varepsilon\qquad\text{for all sufficiently large }n .
\tag{25}
$$

Take $b=c+D/\sqrt n$ for a fixed positive $D$ to be chosen. Since $\partial_b\Psi_c(q_*)=c q_*^p>0$, (24) at this $b$ gives expected log at least $(c q_*^p/2)D\sqrt n$ for large $n$. Its variance is $O(n)$ uniformly for $b$ near $c$ by §5. Taking $D$ sufficiently large ensures that with probability at least $1-\varepsilon/4$ the log exceeds a fixed positive multiple of $D\sqrt n$.

We bound the weight outside the band in this shifted environment. For $\rho^p\le0$ its expected contribution is at most one by the normal exponential moment. For $|\rho|<\eta$ the expected contribution is at most the fair-sign average of $\exp(n b^2 \eta^{p-2}\rho^2)$ on this range. For small fixed $\eta$, $b^2 \eta^{p-2}\le1/4$ eventually, so this is bounded by an absolute constant using $\Pr\{\sqrt n|\rho|>x\}\le2e^{-x^2/2}$ from (10) and integrating the tail.

For $|\rho|>1-\eta$, condition on the actual normalized energy $y=b+G\cdot v_\sigma/n$. With probability tending to one $|y-b|\le n^{-1/4}$. Given this value the expected weight per configuration before the cube normalization is

$$
\exp\{n(b y\rho^p-b^2\rho^{2p}/2)\}\le \exp(ny^2/2).
$$

Their cube fraction is at most $2\exp(-nJ(1-\eta))$. Fix $\eta$ so small that $J(1-\eta)>c^2/2$, possible by §3. The contribution is then negligible in probability. Markov's inequality in these three estimates shows that the band alone carries at least half the lower bound on the total weight with probability at least $1-\varepsilon/2$ for large $n$.

Now $G+b v_\sigma=X_y$ in this coupling. Replacing $y$ by $c$ and $b$ by $c$ in the exponents costs at most $O_\varepsilon(\sqrt n)$ simultaneously except on a set of probability at most $\varepsilon/2$, since $|y-c|=O_p(n^{-1/2})$ for fixed $D$, $|\rho|\le1$ and $\max_\tau|G\cdot v_\tau|=O_p(n)$. This proves (25).

## 10. From the band to failure of unit Poisson statistics

We show that for every finite $K>0$,

$$
\liminf_n\ \inf_{y\ge c-K/\sqrt n}
\Pr\{\log\mathcal L_c(X_y)>\sqrt n\}>0 .
\tag{26}
$$

One sufficient condition is positive probability that the log **band** weight at $X_c$ exceeds $(1+cK)\sqrt n$, since all band slopes with respect to $y$ lie between zero and $cn$. We first prove an entropy estimate to rule out concentration on very few band configurations.

### 10.1. Individual weights and Hamming distance

Take $h=\lfloor an\rfloor$ for a small fixed $a>0$ and, for any spin $\tau$, average $v_\omega$ over spins $\omega$ differing from $\tau$ at exactly $h$ coordinates. Let $\bar v_\tau$ be this average and $r=1-2h/n$. Then

$$
\|\bar v_\tau-r^p v_\tau\|^2
=n\big(\mathbb E R(\omega,\omega')^p-r^{2p}\big)=O(1),
\tag{27}
$$

where the expectation uses independent uniform shell members, and the bound here is deterministic with constant depending only on $p$. Indeed $\bar v_\tau\cdot v_\tau=nr^p$ and $\mathbb E R(\omega,\omega')=r^2$. Given one shell member, the intersection of its flipped set with the other's has variance at most $n$, since indicators from sampling $h$ places without replacement have nonpositive pair covariance by $h(h-1)/(n(n-1))\le(h/n)^2$ for $n\ge2$. As $R=1-4h/n+4|\text{intersection}|/n$, its variance is at most $16/n$. Taylor's formula with second derivative at most $p(p-1)$ in absolute value gives (27).

With probability tending to one,

$$
\max_\tau|X_c\cdot v_\tau|\le C n,\qquad
\max_\tau|X_c\cdot(\bar v_\tau-r^p v_\tau)|\le C_p\sqrt n .
$$

For the first use the normal tail bound, variances at most $n$ and means bounded by $cn$. For the second use (27) for bounded variances and means of order at most $\sqrt n$ by Cauchy–Schwarz. In both cases a large enough fixed constant beats the union over $2^n$ terms. Choose the first constant independently of $a$. Jensen's inequality on each shell shows that the ratio of the whole partition sum to any one of its summands is at least

$$
\binom nh\exp\{-2cCp a n-O(\sqrt n)\},
$$

using $1-r^p\le2pa$. The log binomial coefficient divided by $n$ tends to $H_2(a)=-a\log a-(1-a)\log(1-a)$ by the elementary factorial estimate in §2. Since $H_2(a)/a\to\infty$ at zero, fix $a$ so the ratio exceeds $\exp(\xi n)$ eventually for some $\xi>0$. Thus every individual probability in the full sum is at most $e^{-\xi n}$ with probability tending to one.

If the full log weight is at most $T\sqrt n$ and the band log weight at least $-C'\sqrt n$ for fixed $T,C'$, then on this event the normalized probability of any band member is at most $e^{-\xi n/2}$ for large $n$, even after combining the two equal copies in even degree. Orient those copies toward $\sigma$, so $R(\sigma,\tau)\in[\eta,1-\eta]$ throughout the oriented band. For a sufficiently small fixed $d>0$, two independent draws from these band weights differ in at least $dn$ coordinates with conditional probability at least $1/2$. In fact a ball of smaller radius has at most $(n+1)e^{nH_2(d)}$ members by bounding $\binom nj$ by the reciprocal of the probability weight $(j/n)^j(1-j/n)^{n-j}$ and using monotonicity of $H_2$ up to $1/2$. Take $H_2(d)<\xi/2$.

### 10.2. Varying a perpendicular noise component

Let $U$ be the subspace of tensors

$$
n^{(1-p)/2}x\otimes\sigma^{\otimes(p-1)},\qquad x\perp\sigma .
$$

This is an isometric copy of the $(n-1)$-dimensional orthogonal complement of $\sigma$, perpendicular to $v_\sigma$. Use orthonormal coordinates $z$ for the projection of $X_c$ there. They are standard Gaussian independent of the other residual coordinates. In the displayed isometry the projection of $v_\tau$ has coordinates

$$
u_\tau=\rho^{p-1}(\tau-\rho\sigma).
$$

Indeed its scalar product with $x$ is $\rho^{p-1} x\cdot\tau$. On a coordinate where two oriented band spins disagree their projected values have opposite signs and each has magnitude at least $\eta^p$. The squared distance of their projections is therefore at least $4\eta^{2p}$ times their Hamming distance.

Let $F(z)=\log\mathcal L_c^{\mathcal B}(X_c)$ holding other coordinates fixed. This is convex with gradient $c\langle u_\tau\rangle$ of norm at most $c\sqrt n$. The brackets now denote the normalized band weights. Its Hessian is $c^2$ times their covariance matrix of $u_\tau$. On the event of §10.1,

$$
\operatorname{tr}\nabla^2 F=\tfrac12 c^2\langle |u_\tau-u_{\tau'}|^2\rangle
\ge c^2\eta^{2p} d n . \tag{28}
$$

We spell out the probability argument so the constants do not depend on an event chosen after observing the gradient. Set $T=1+cK$. First suppose $\Pr\{\log\mathcal L_c(X_c)>(T+1)\sqrt n\}\ge1/4$. The terms with $\rho^p<0$ in this full sum have expected total at most one by the conditional weight formula of §9.2. Thus with probability $1-o(1)$ their total is at most $e^{\sqrt n}/2$. On the intersection of the two events the remaining terms already have log sum greater than $T\sqrt n$ at $c$ for large $n$. They have nonnegative slopes bounded by $cn$ in the exponents as $y$ varies. This proves the required probability bound for every $y\ge c-K/\sqrt n$ in this case.

If $\Pr\{\log\mathcal L_c(X_c)>(T+1)\sqrt n\}<1/4$, then (25) with $\varepsilon=1/8$ and §10.1 with full threshold $T+1$ show that (28) holds with probability at least $1/2$ for all large $n$. Gaussian integration by parts thus gives, for $Y=z\cdot\nabla F$,

$$
\mathbb E Y=\mathbb E\operatorname{tr}\nabla^2 F\ge \gamma n,\qquad
\mathbb E Y^2\le c^2 n^2,\qquad \gamma=c^2\eta^{2p}d/2>0.
$$

The derivatives are bounded for fixed $n$, so integration by parts applies conditionally and then unconditionally. By splitting at $\gamma n/2$ and applying Cauchy–Schwarz to the upper event,
$\Pr(Y\ge\gamma n/2)\ge\gamma^2/(4c^2)=:\delta_0$.
Use (25) again with $\varepsilon=\delta_0/2$. With probability at least $\delta_0/2$ both $Y\ge\gamma n/2$ and $F(z)\ge-C_\varepsilon\sqrt n$. By convexity on this event,

$$
F((1+D/\sqrt n)z)\ge F(z)+D Y/\sqrt n>T\sqrt n
$$

for a fixed $D>2(T+C_\varepsilon)/\gamma$.

The rescaled Gaussian law has density relative to the original with second moment

$$
[s^2(2-s^2)]^{-(n-1)/2},\qquad s=1+D/\sqrt n .
$$

This follows by squaring $s^{-(n-1)}\exp((1-s^{-2})|z|^2/2)$ and integrating, valid for $s^2<2$ eventually. The moment is bounded for fixed $D$ since $s^2(2-s^2)=1-(s^2-1)^2$. By Cauchy–Schwarz, positive probability bounded away from zero under the rescaled law implies positive probability bounded away from zero under the original law. The band monotonicity noted after (26) now proves (26) in this case too.

### 10.3. Consequences for local counts

Let $E_n=\{\log\mathcal L_c(G)>\sqrt n\}$. Its original probability is at most $e^{-\sqrt n}$ since $\mathbb E\mathcal L_c=1$. Suppose $b_n\ge c-K/\sqrt n$. For each fixed spin and every window energy $ny$, (26) implies $\Pr(E_n^c\mid H(\sigma)=ny)\le1-\delta_K$ for some constant $\delta_K>0$ and all sufficiently large $n$. This is uniform in $\sigma$ by sign symmetry. By conditioning one spin at a time and using the first moment bound from §8.1,

$$
\Pr\{\mathcal X_n([0,L])>0\}\le e^{-\sqrt n}+(1-\delta_K)L.
$$

For sufficiently small fixed $L>0$ the upper limit is strictly less than $1-e^{-L}$. If (3) fails, such a $K$ and a subsequence exist, ruling out a unit Poisson limit.

If instead $\sqrt n(b_n-c)\to+\infty$, then uniformly over $y\ge b_n$ the band log at $X_y$ is at least the band log at $X_c$ plus $c n\eta^p(b_n-c)$ for large $n$. By (25) this exceeds $\sqrt n$ with probability tending to one. The preceding conditional bound holds with $1-\delta_K$ replaced by $o(1)$, proving emptiness. This completes Theorem 1. $\square$

## 11. The detection window for a hidden sign tensor

Let $Q_n$ be the law of $G$ and $P_{n,b}$ that of $G+bv_\sigma$ for an independent uniform sign vector $\sigma$. The likelihood ratio is (23) by division of normal densities. Hence the total variation distance, the supremum of the difference of probabilities over events, is

$$
T_n(b)=\mathbb E_{Q_n}(1-\mathcal L_b(G))_+ .
$$

Indeed the event where the difference of densities is positive maximizes its integral. The same distance is obtained by projecting onto the symmetric tensors, equivalently averaging over permutations of the slots. This fixes the signal, and the orthogonal component is independent standard noise on its subspace under either hypothesis.

**Theorem 4.** For $p\ge3$ and arbitrary deterministic $b_n\ge0$,

$$
\begin{aligned}
T_n(b_n)\to0 &\quad\Longleftrightarrow\quad \sqrt n(c_p-b_n)\to+\infty,\\
T_n(b_n)\to1 &\quad\Longleftrightarrow\quad \sqrt n(b_n-c_p)\to+\infty.
\end{aligned}
$$

In particular, when $\sqrt n\,|b_n-c_p|$ stays bounded, the distances stay bounded away from both zero and one. No limiting profile inside this window is asserted.

For comparison, [5, Theorem 1] and [6, Theorems 2.1–2.2] treat fixed strengths strictly on the two sides. In [5] the input noise variance is $2/n$ and the sign vector has been divided by $\sqrt n$. Multiplying our symmetrized observation by $\sqrt{2/n}$ gives that model with strength $\beta=\sqrt2\,b$. In [6, (2.2)–(2.5)] use the centered uniform law on $\{-1,1\}$, $v_*=1$, $\xi(q)=q^p$ and $a=b^2\xi'(q)$. Then

$$
\gamma_b(q)=e^{-a/2}\mathbb E[\cosh(\sqrt a Z)\tanh^2(\sqrt a Z)]=u(a).
$$

Expanding the hyperbolic cosine shifts the centered normal by $\pm a$ with equal weights. Evenness and the pairing in (4) give the last equality. Consequently $\Gamma_b(q)=2\Psi_b(q)/b^2$ for $b>0$ by (5) and vanishing at zero. The largest $b$ for which $\sup_{0<q\le1}\Gamma_b(q)=0$ is exactly (2), since $\Phi(a)/a$ is strictly increasing. Thus the threshold value agrees with the earlier scalar characterization. The argument below gives the width of the transition.

**Proof.** Under $P_{n,b_n}$, condition on the hidden spin and on its normalized energy $y=b_n+Z/\sqrt n$. The conditional observation is $X_y$ from §9.2. Thus the event $E_n$ of §10.3, which has vanishing probability under $Q_n$, occurs with probability tending to one if $\sqrt n(b_n-c_p)\to+\infty$. Indeed $y\ge c_p+(b_n-c_p)/2$ with probability tending to one in that case. If $b_n\ge c_p-K/\sqrt n$, using $Z\ge0$ in (26) gives probability bounded below by $\delta_K/2$. This proves the implication to distance one and the necessity of the condition for distance zero by taking subsequences.

Now let $s_n=\sqrt n(c_p-b_n)\to+\infty$. Let $\varphi_n$ be the centered normal density of variance $n$ and put $\Delta(t)=1/(M\varphi_n(t))$. Choose $r_n\to\infty$ with $r_n=o(s_n)$, and set

$$
B_n=\{t:|t|\le nc_p-r_n\sqrt n\},\qquad h_n(t)=\varphi_n(t-nb_n).
$$

The integral of $h_n$ over $B_n$ tends to one because both endpoints are a diverging number of standard deviations from the mean on opposite sides. Uniformly on $B_n$, $\Delta(t)$ is exponentially small by $c_p^2/2<\log2$.

For fixed $L>0$ let $Y_n(t)$ count the representative energies in $[t,t+L\Delta(t)]$ for $t\ge0$, and in $[t-L\Delta(t),t]$ for $t<0$, **divided by** $L$. Under $Q_n$,

$$
\sup_{t\in B_n}\mathbb E|Y_n(t)-1|\ \le\ L^{-1/2}+o(1).
$$

For any sequence of such $t$, Theorem 1 and reflection of $G$ give convergence in distribution to a Poisson variable of mean $L$ divided by $L$. The first moments converge to one since the log density varies by $o(1)$ on the interval. The identity $|y-1|=y+1-2\min(y,1)$ for $y\ge0$ gives convergence of the displayed expectation along the sequence. The limit is bounded by the standard deviation. Choosing a sequence approaching the suprema proves uniformity.

Integrate $Y_n(t)h_n(t)$ over $B_n$ to obtain a random variable $R_n$. The last estimate and the triangle inequality give $\mathbb E|R_n-1|\le L^{-1/2}+o(1)$. All integrands are measurable by the finite sums of interval indicators and are bounded for fixed $n,L$. We claim pointwise

$$
R_n\le(1+o(1))\sum_{\sigma\in S_n}\Delta(H(\sigma))h_n(H(\sigma))
=(1+o(1))\mathcal L_{b_n}(G).
$$

Indeed for each energy $H$ counted at $t$ we have $|H|\ge|t|$ with the same sign except possibly at zero, so $\Delta(t)\le\Delta(H)$. The set of such $t$ has length at most $L\Delta(H)$ on the inward side of $H$. Also $|H-t|\le L\sup_{B_n}\Delta=o(1)$ and $|H|=O(n)$ for a contributing energy. The logarithmic derivative of $h_n$ is uniformly bounded there and along the segment to $t$. Thus $h_n(t)\le(1+o(1))h_n(H)$ uniformly. This proves the inequality. The equality follows by taking the normal density ratio and combining identical terms in even degree. If the upper factor is $1+\varepsilon_n$ with $\varepsilon_n\ge0$, then $(1-\mathcal L_{b_n})_+\le |1-R_n|+\varepsilon_n\mathcal L_{b_n}$. Since $\mathbb E_{Q_n}\mathcal L_{b_n}=1$, we obtain $T_n(b_n)\le L^{-1/2}+o(1)$. Let $L$ increase after the limit in $n$.

Finally, suppose along a subsequence that $T_n(b_n)\to1$ and $b_n\le c_p+K/\sqrt n$. Passing to a further subsequence we can assume $b_n\ge c_p-K'/\sqrt n$ for some $K'$, since a subsequence diverging below this window would give distance zero. There are events $A_n$ with $Q_n(A_n)\to0$ and $P_{n,b_n}(A_n^c)\to0$, by taking likelihood ratios above one. Choose $d_n\to\infty$ so slowly that $d_n=o(\sqrt n)$ and $e^{d_n^2}P_{n,b_n}(A_n^c)\to0$. Decrease $b_n$ by $d_n/\sqrt n$, keeping it positive eventually. In the joint law including the hidden sign, the conditional shift of the Gaussian has norm $d_n$, so the new density relative to the old has second moment $e^{d_n^2}$ by the normal exponential moment. Cauchy–Schwarz shows that the new probability of $A_n^c$ still tends to zero. But the new strengths satisfy the condition just proved for distance zero. This contradiction proves necessity for distance one. Applying the two equivalences along subsequences gives the bounded-window assertion. $\square$

## Appendix. A rational enclosure of the cubic threshold

By (7) at $p=3$ the first contact occurs in $[1/2,1]$. It suffices to find the least $b>0$ with $\Phi(3b^2q^2)\ge b^2q^3$ at some $1/2\le q\le1$. Using (4) for convexity, the accompanying **spin_bound.py** certifies

$$
1.0855<c_3<1.0856.
$$

Write $b_-=1.0855$, $b_+=1.0856$ and $a=3b^2q^2$. Since $\Phi(0)=0$ and $\Phi$ is convex, $\Phi(a)/a$ is nondecreasing in $a>0$. The defining comparison is $\Phi(a)/a\ge q/3$. Thus it suffices to exclude all $q$ at $b_-$ and exhibit a strict witness at $b_+$. The maximum over $q$ of the continuous difference is continuous in $b>0$ by uniform continuity on compact rectangles, so strict inequalities at both endpoints give strict bounds.

Set $H=128$, $r_j=j/H$, $a_j=r_j^2$. The grid $120\le j\le241$ covers $[3b_-^2/4,3b_-^2]$. At $b_-$ the target is $G(a)=a^{3/2}/(3\sqrt3\,b_-)$. On this grid interval $G''(a)=1/(4\sqrt3\,b_-\sqrt a)<1/6$. Its chord on consecutive nodes lies above it by at most

$$
\frac{(a_{j+1}-a_j)^2}{48}\le\frac{(481/H^2)^2}{48}<\frac1{50000}.
$$

Indeed, subtract $a^2/12$ from $G$ to obtain a concave function and bound the chord error of the quadratic by its midpoint error. The chord of $\Phi$ lies above $\Phi$. Using the rational comparisons below, the script bounds $G(a_j)-\Phi(a_j)$ from below by $24561/10^9$ at every node. This exceeds the chord error. At $b_+$ use $a=a_{196}$, which belongs to $[3b_+^2/4,3b_+^2]$. Now $\Phi(a)-a^{3/2}/(3\sqrt3\,b_+)\ge31828/10^9$. For the two target comparisons the script uses respectively the upper and lower bounds $1.73205081$ and $1.73205080$ on $\sqrt3$, checked by squaring.

### Integral bounds

For $r=r_j$ put $f(z)=e^{-z^2/2}$ and $g(z)=\log\cosh(r^2+rz)$. Then $\Phi(r^2)=(\int fg)/(\int f)-r^2/2$, with both integrals over the real line. Each integral is evaluated with absolute error below $10^{-6}$. The ratio bounds use opposite ends of the two positive enclosures.

The tails beyond $[-8,8]$ cost at most $5e^{-32}<5/2^{32}$ each by $0\le g(z)\le 4+2|z|$ and $\int_8^\infty zf(z)\,dz=e^{-32}$. Inside the interval, use successive nodes $k/H$ and Simpson weights $1,4,2,\ldots,4,1$ divided by $3H$. If a fourth derivative is bounded by $M$, the integral error on this interval is at most $16M/(45H^4)$. On each pair of steps the rule integrates the midpoint Taylor polynomial through degree three exactly by checking monomials. The absolute remainder is bounded by $M$ times the fourth power of the distance from the midpoint divided by $24$. Its integral and quadrature averages together cost at most $M(1/5+1/3)/(24H^4)$.

Bounds for the derivatives of $f$ of orders zero through four are $(1,1,2,5,13)$, by differentiation and $\sup |z|^m f(z)=(m/e)^{m/2}$ for $1\le m\le4$. For $g$ the bounds are $(20,2,4,16,64)$ using $r<2$, $|\tanh|\le1$, and $(\tanh)'=1-\tanh^2$. In particular the fourth derivative with respect to the argument of $\log\cosh$ is $-2(1-\tanh^2)(1-3\tanh^2)$. The product rule gives $M=476$ for both integrands.

### Integer arithmetic at the nodes

All fixed-point integers have scale $D=10^{18}$. With $C=2H^2$ the table entry $E_m/D$ approximates $e^{-m/C}$ from below for $0\le m\le40C$. The multiplier is the cubic Taylor polynomial for $e^{-1/C}$ rounded down to a multiple of $1/D$. Its error is below $2/D$ by $1/(24C^4)<1/D$. Starting at one, each multiplication with downward rounding adds at most $3/D$ to the absolute error since the multiplier is at most one. Hence the table error is below $4\cdot10^{-12}$. At node $k/H$, the indices for $f$ and $e^{-2|r^2+rz|}$ are $k^2$ and $4|j(j+k)|$ respectively.

For $y=e^{-m/C}$ use $\log(1+y)=2\sum_{i\ge0}u^{2i+1}/(2i+1)$ at $u=y/(2+y)\le1/3$, obtained by integrating the geometric series for $2/(1-u^2)$. Using the table and rounding $u$ down costs less than $3\cdot10^{-12}$ in $u$ by the derivative bound $1/2$, hence at most $9/4$ times this in the logarithm. At the rounded argument use the first 16 terms. The omitted tail is at most $9/(4\cdot3^{33})$. Successive multiplication by the squared rounded argument with flooring gives power error at most $2/D$ by contraction by at most $1/9$. Flooring each doubled term after division adds at most $1/D$, for total arithmetic error at most $80/D$ in the sum. Thus each logarithm has error below $10^{-11}$.

Finally use $\log\cosh x=|x|+\log(1+e^{-2|x|})-\log2$ with $x=r^2+rz$ representable exactly at scale $D$. Since $g\le20$ and $E_m/D\le1$, both integrands have pointwise arithmetic error below $10^{-9}$. The weights sum to $16$, so the total error per integral is below

$$
5/2^{32}+\frac{16\cdot476}{45H^4}+16\cdot10^{-9}<10^{-6}.
$$

All further operations in the script use exact fractions and integer comparisons.

## Verification Scope

The four theorems are proved analytically. The interval for $c_3$ alone uses a finite computer certificate, with its rational comparisons and error analysis specified above. The accompanying **verify.py** runs the certificate and independent finite tests of the constants, entropy example, sign and projection identities, conditional variances, Hamming shells, cycle and overlap computations, and counting identities. These tests use integers and fractions. They do not establish any limit theorem. The external papers below supply the questions, context, comparisons and methodological precedents. No external spin glass, detection or point process limit theorem is assumed. This is an AI-assisted research draft checked by AI agents. It has neither formal proof-assistant certification nor human peer review.

## References

[1] C. Borgs, J. T. Chayes, S. Mertens and C. Nair. [Proof of the local REM conjecture for number partitioning II. Growing energy scales](https://arxiv.org/pdf/cond-mat/0508600), 2005 preprint, published in *Random Structures & Algorithms* 34 (2009). See §§1.2, 2.2 and 8.3, especially pp. 37–38. See also the [authors' final manuscript](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/3-REM2-final.pdf).

[2] C. Borgs, J. T. Chayes, S. Mertens and C. Nair. [Proof of the local REM conjecture for number partitioning I. Constant energy scales](https://arxiv.org/pdf/cond-mat/0501760), arXiv:cond-mat/0501760, (2.2).

[3] A. Bovier and I. Kurkova. [Local energy statistics in spin glasses](https://wt.iam.uni-bonn.de/fileadmin/WT/Inhalt/people/Anton_Bovier/publications/cortona.pdf), *Journal of Statistical Physics* 126 (2007), 933–949, [doi:10.1007/s10955-006-9141-8](https://doi.org/10.1007/s10955-006-9141-8). See §3.2, equations (11)–(13), Conjecture 1, Theorem 2 and Remark 3.

[4] D. Banerjee and D. Belius. [Fluctuations of the free energy of the mixed $p$-spin mean field spin glass model](https://arxiv.org/pdf/2108.03109), arXiv:2108.03109, §§1.3, 2 and 3, especially Propositions 2.1 and 3.3.

[5] W.-K. Chen. [Phase transition in the spiked random tensor with Rademacher prior](https://arxiv.org/pdf/1712.01777), arXiv:1712.01777, (4) and Theorem 1. The coefficient of the unit-variance-per-site spin field in (4) is $\beta/\sqrt2$.

[6] W.-K. Chen, M. Handschy and G. Lerman. [Phase transition in random tensors with multiple independent spikes](https://arxiv.org/pdf/1809.06790), arXiv:1809.06790v3, equations (2.2)–(2.5) and Theorems 2.1–2.2.

[7] Y. Zhou. [On the Gardner transition in the Ising pure $p$-spin glass](https://arxiv.org/pdf/2408.14630), arXiv:2408.14630v2, §2.2, (2), for related contact equations in the thermodynamic problem.

[8] H. Bauke and S. Mertens. [Universality in the level statistics of disordered systems](https://arxiv.org/abs/cond-mat/0404470), arXiv:cond-mat/0404470, for the general local REM proposal.

[9] A. Bovier and I. Kurkova. [Local energy statistics in disordered systems. A proof of the local REM conjecture](https://arxiv.org/pdf/cond-mat/0504366), arXiv:cond-mat/0504366, §3, Theorem 3.2, for earlier sublinear scales.
