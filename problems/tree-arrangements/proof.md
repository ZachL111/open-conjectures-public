# How often is a bipartite maximum linear arrangement optimal?

## 1. Result

Let $\mathcal F_n$ be the set of isomorphism classes of unrooted trees of order $n$. For a tree $T$ put

$$
M(T)=\max_\pi\sum_{uv\in E(T)}|\pi(u)-\pi(v)|,
$$

where $\pi$ is a bijection from the vertices to $\{1,\ldots,n\}$. Write $B(T)$ for the maximum when the two color classes form two consecutive blocks in either order. For the uniform distribution on $\mathcal F_n$, put $p_n=\Pr\{M(T)=B(T)\}$. Equality counts even if a different kind of arrangement also attains the maximum.

These are the two block orders of Alemany-Puig, Esteban and Ferrer-i-Cancho [1, §5.1] and their proportion in [1, §5.3, (23)]. The authors asked whether this proportion tends to a positive limit and offered power-law decay as an alternative. Their later journal article [2, §7] lists the frequency of success of the zero-thistle algorithm among directions for further work. A thistle is a vertex having neighbors on both sides in the arrangement.

**Theorem.** There is a constant $c$ such that

$$
\lim_{n\to\infty}p_n=c,\qquad \tfrac12<c<1.
$$

Thus Weak bipartition [1, Conjecture 5.4] holds and Slow decay [1, Conjecture 5.5] fails. The result is asymptotic. It gives neither an exact numerical value of $c$ nor a bound for every finite order.

We also give a limiting distribution for $4(M(T)-B(T))/n$. Convergence in distribution alone would leave open the probability of exact equality. We prove a separate stability assertion at zero.

**Outline.** An orientation describes a linear objective. Each change of sign costs at least twice the number of leaves, in units of four times the objective. We compare this cost with a squared norm recording color imbalances at all degree thresholds. On a random tree, only a bounded number of changes need be considered with high probability. We show that every relevant limiting cut is attainable at the minimum asymptotic cost by using degree-two vertices.

We use the fixed-vertex description of random rooted unlabelled trees from the Pólya tree literature [3, 4]. We group two generations to retain the signs in the degree counts. This produces a walk for the shape and an independent limiting Gaussian process for the imbalances on cuts. Related earlier results concern the scaling of unrooted trees [5] and the scalar color imbalance after removing leaves [6]. We derive the distributional facts used here, including the change from rooted to free sampling.

## 2. A deterministic identity and a cost for cuts

For an orientation let $s_v$ be indegree minus outdegree. The directed objective is $\sum_v s_v\pi(v)$. Maximizing this over orientations for fixed $\pi$ gives the undirected objective, since each edge can point toward the larger position. Maximizing instead over $\pi$ first puts the $s_v$ in nondecreasing order, as exchanging an inverted pair increases the sum. Call the latter maximum $J(s)$. The two finite maxima commute. The sorted list need not realize the prescribed directions for the identity $M=\max_s J(s)$ to hold.

Work with $n\ge2$, degrees $d_v$, and a choice of bipartition signs $\epsilon_v=\pm1$. Pointing all edges from minus to plus gives $s_v=\epsilon_v d_v$. Its sorted order is bipartite and realizes these directions. The reverse direction gives the same maximum by reversing the order. Hence $B=J((\epsilon_v d_v)_v)$, computable in linear time by grouping vertices according to degree and color.

Write $f(a)=(\mathbf 1_{\{j\le a\}})_{j\ge1}$ for $a\ge0$. Use the ordinary sum-of-squares norm in $\ell^2$. Set

$$
\begin{aligned}
I&=\sum_v\epsilon_v f(d_v),&
I(s)&=\sum_v\operatorname{sgn}(s_v) f(|s_v|),\\
N_j&=\#\{v:d_v\ge j\},&
b_j&=N_j-\#\{v:|s_v|\ge j\}.
\end{aligned}
$$

Set $\operatorname{sgn}(0)=0$. We claim

$$
4(J(s)-B)
=\|I\|^2-\|I(s)\|^2
-\sum_{j\ge1} b_j\big(2(n-N_j)+b_j\big). \tag{1}
$$

Indeed, $\sum_v s_v=0$ implies $2J(s)=\sum_{u<v}|s_u-s_v|$, since in the sorted list the coefficient at position $i$ on the right is $2i-n-1$. At threshold $j$, let $a,b$ count entries at least $j$ and at most $-j$, respectively. Counting pairs separated by each integer step gives the contribution $a(n-a)+b(n-b)$ to that sum. Twice this equals $(a+b)(2n-a-b)-(a-b)^2$. Subtracting the value with $a+b=N_j$ gives (1).

Give an edge sign $+1$ if it points from minus to plus, and $-1$ otherwise. At $v$ choose a majority edge sign $\sigma_v$, resolving ties either way. Let $m_v$ count incident edges of the other sign and $m_*=\sum_v m_v$. Then $s_v=\epsilon_v\sigma_v(d_v-2m_v)$. If $L$ counts the leaves, we have

$$
\begin{aligned}
\left\|I(s)-\sum_v\epsilon_v\sigma_v f(d_v)\right\|&\le2m_*,\\
\sum_j b_j\big(2(n-N_j)+b_j\big)&\ge 2L m_*+2m_* .
\end{aligned} \tag{2}
$$

The first estimate counts deleted coordinates, using the triangle inequality. Each vertex loses $2m_v$ thresholds, of which at least $m_v$ are at least two. For these $n-N_j\ge L$, and $\sum b_j^2\ge\sum b_j=2m_*$. In particular $\|I\|^2\le2L$ suffices for $B=M$, since $m_*=0$ forces a common edge sign on a connected tree.

Root the tree. There are at most $m_*$ edges whose endpoints have different majority signs, because each such edge disagrees at one end. Up to a common reversal, the vertex signs are obtained by flipping the rooted subtree below each such edge. Conversely, prescribe flips at $r$ distinct edges entering nonroot vertices of degree two. Assign to each edge the resulting vertex sign at its parent. The $r$ designated vertices have signed degree zero and all others have full absolute degree, even for nested flips. Now $b_1=b_2=r$, all other $b_j=0$, and the cost in (1) is exactly

$$
2Lr+2r^2. \tag{3}
$$

The norm error relative to the prescribed signs is at most $2r$. This matching of the leading costs is important for deciding exact optimality.

**Example.** Join two centers $a,b$ by a path $a,x,b$ and attach leaves $a_1,a_2$ to $a$ and $b_1,b_2$ to $b$. With the centers positive, $I=(-3,1,2,0,\ldots)$, so $\|I\|^2=14$, and $L=4$. Reversing all signs gives the sorted bipartite order $a,b,a_1,a_2,b_1,b_2,x$ has value 23. The order $a,b_1,b_2,x,a_1,a_2,b$ has value 24. This is optimal because a strict improvement requires $m_*\ge1$ and (1)–(2) give $4(M-B)\le14-10=4$.

## 3. Sampling and grouping two generations

### 3.1. A tree with a random automorphism

Write $t_n$ for the number of rooted unlabelled trees of size $n$, and $T(z)=\sum_{n\ge1}t_n z^n$. This notation for rooted counts is local to this paper. The children of the root form a multiset of rooted trees. Taking the product of the geometric series for their multiplicities, then expanding its logarithm, gives

$$
T(z)=z\prod_R(1-z^{|R|})^{-1}
=z\exp\left(T(z)+\sum_{h\ge2}T(z^h)/h\right), \tag{4}
$$

where $R$ runs over rooted isomorphism types. The radius $\rho$ is at least $1/4$, since ordering children and recording an up and down step for each edge gives an upper bound $4^{n-1}$. Also $\rho\le1/e$ since $z\le T(z)e^{-T(z)}\le1/e$ on the positive interval of convergence. Write $A(z)=\sum_{h\ge2}T(z^h)/h$. This converges locally uniformly for $|z|<\sqrt\rho$ by $T(x)=O(x)$ near zero. Differentiation gives $(1-T)T'=T(1/z+A')>0$ on $0<z<\rho$, so $T(\rho)\le1$ by increasing limits. If it were less than one, $\rho\exp A(\rho)<1/e$ and the same strict inequality would hold at some $z_0>\rho$ below $\sqrt\rho$. Iterating $y\mapsto z_0\exp(A(z_0)+y)$ from zero then stays below one. The corresponding series iterates have nonnegative coefficients agreeing with (4) in one more degree at each step. Thus every finite partial sum of $T(z_0)$ would be bounded by one, a contradiction. We have proved $T(\rho)=1$.

Sample a rooted tree with probability $\rho^{|R|}$ per type and choose a uniform root-preserving automorphism. This gives the uniform rooted model after conditioning on size. We describe the subtree of fixed vertices, as in [3, 4]. In the unconditioned recursive construction, at a newly exposed fixed vertex the number of children of type $R$ has distribution $(1-r)r^a$ at $a\ge0$, $r=\rho^{|R|}$, independently over types. The induced permutation among these children is uniform. Indeed each permutation allows the same number of choices of isomorphisms between the copies, independently for each copy. A permutation with $c_h$ cycles of length $h$ has multiplicity $a!/\prod_h(h^{c_h}c_h!)$, by ordering the elements and removing the order of cycles of each length and the cyclic starting positions. Consequently the counts of cycles of each type $R$ and length $h$ are independent Poisson variables of means $r^h/h$, since $\exp(-\sum_{h\ge1}r^h/h)=1-r$.

The singletons give $D$ fixed children, with $D$ Poisson of mean $T(\rho)=1$. In independent random order their types are independent with the original rooted law, by the Poisson product formula conditional on the total. Their internal automorphisms are independent and uniform. A cycle of length $h\ge2$ carries $h$ copies of $R$ with no fixed vertices there. Call all such cycles at one fixed vertex its decoration. It is independent of $D$. The fixed vertices thus form an ordered branching tree, called the skeleton, with independent offspring counts of law $D$. Its vertices have independent decorations. The size of a decoration has a finite exponential moment, since for $u>1$ sufficiently close to one the logarithm of its moment at $u$ is $A(\rho u)-A(\rho)$.

### 3.2. Blocks and marks

For bookkeeping give every vertex, including the root, degree one plus its number of children. Call this its planted degree. The correction at the root changes a threshold sum by norm one and the leaf count by at most one. Choose the original root positive and alternate signs with depth.

A unit consists of one fixed vertex and its decoration. Within it let $U$ be the signed sum of $f$ of planted degrees, starting with plus at the fixed vertex. Let $H$ be the number of vertices in the unit with no children. The fixed children count toward the degree of the fixed vertex but are outside the unit. Group each even-depth fixed vertex with all its odd-depth fixed children, including the decorations of all these vertices. This is one block. Its children in the resulting ordered tree are its even-depth fixed grandchildren, ordered first by parent and then within the parent. Write

$$
X=\sum_{i=1}^{D}D_i-1,\qquad
Z=U-\sum_{i=1}^{D}U_i,\qquad
W=\text{number of original vertices in the block}.
$$

The subscripted units are independent copies of the parent unit, independent of the latter before taking the first $D$. The block has $X+1$ children. Offspring and marks of newly visited blocks are independent with this common joint law. We use

$$
\mathbb E X=0,\quad \mathbb E X^2=2,\quad \mathbb E Z=0,\quad
\mu=\mathbb E W,\quad
\beta=\mathbb E[XZ]/2,\quad Y=Z-\beta X,\quad \ell=2\mathbb E H/\mu. \tag{5}
$$

Indeed, given $D$, the sum of the $D_i$ is Poisson of mean $D$, giving variance $1+1$ after removing the conditioning. The sum of the child means is $\mathbb E D\cdot\mathbb E U=\mathbb E U$. Also $\mathbb E[XY]=0$. We have $\mu\ge2$ and $\ell>0$ since a unit has a positive chance to be just a leaf. The block contains $1+D$ fixed vertices and a mean of $2\mathbb E H$ planted leaves. Its total of planted degrees is $2W-1+(X+1)$, by counting internal edges and outward child edges. This bounds the sum of the norms of its vertex marks. All these sizes and norms have a finite exponential moment, by the decoration estimate and the Poisson generating function applied twice. The lattice pair $(X,W)$ has support containing $(-1,1),(-1,2),(0,2)$, by taking no decorations and first zero, then one fixed child with zero or one offspring. Thus its differences generate $\mathbb Z^2$, and its covariance matrix $\Sigma$ is positive definite.

## 4. The walk conditional on total size

Use depth-first preorder **of blocks**. For a list of $m$ independent blocks let $S_j=\sum_{i\le j}X_i$, $S_0=0$. There are $1+S_j$ pending blocks after visiting $j$, so a list encodes a tree exactly when $S_j\ge0$ for $j<m$ and $S_m=-1$. The list then has its product probability, by generating the next pending block at each step. For any list with sum $-1$, exactly one cyclic shift does this. Start just after the first global minimum of $S_0,\ldots,S_m$, wrapping at $m$. Before wrapping all relative sums are nonnegative, and after wrapping the earlier heights exceed the minimum by at least one. Conversely these inequalities require precisely that first minimum. The integer sum $-1$ excludes a proper period. Thus for size $n$ the mass at length $m$ before normalization is

$$
w_{n,m}=\frac1m\Pr\left\{\sum_{i=1}^m (X_i,W_i)=(-1,n)\right\},\qquad
\sum_{m=1}^n w_{n,m}=t_n\rho^n. \tag{6}
$$

Given $m,n$, condition the independent blocks on those two sums, then rotate as above. This describes the entire marked list.

### 4.1. Endpoint estimates

Let $\phi_\Sigma$ be the centered bivariate normal density with covariance $\Sigma$. For the lattice probability $P_m(a,b)$ in (6) with endpoint $(a,b)$ we have, uniformly in integer endpoints,

$$
mP_m(a,b)=\phi_\Sigma\left(a/\sqrt m,(b-\mu m)/\sqrt m\right)+o(1). \tag{7}
$$

For clarity, integrate the $m$th power of the characteristic function against $\exp(-i(at_1+bt_2))$ on $[-\pi,\pi]^2$, divided by $(2\pi)^2$. Orthogonality of integer exponentials gives exactly the probability. The modulus is strictly below one away from zero, since modulus one would make the phases identical on the three support points of §3.2. The centered characteristic function at $t$ is $1-t^\top\Sigma t/2+O(|t|^3)$ by the third moment bound. Near zero its modulus is at most $\exp(-c_0|t|^2)$ for some $c_0>0$. Scaling by $t=v/\sqrt m$ gives convergence in integral absolute difference to $\exp(-v^\top\Sigma v/2)$ by this domination and the exponential bound outside the neighborhood. The endpoint phase has modulus one, giving uniformity. The Gaussian Fourier integral gives (7), by diagonalizing and using the one-dimensional identity obtained by integration by parts, $\phi'(t)=-t\phi(t)$ for the standard normal characteristic function.

For constants $C,c_0>0$, allowed to vary between estimates, we also have

$$
P_m(a,b)\le \frac C m\exp\!\left[-c_0\min\{(b-\mu m)^2/m,\ |b-\mu m|\}\right]. \tag{8}
$$

Indeed the logarithm of the centered moment generating function of $W$ is at most $C t^2$ for small $|t|$. Bounding a tail at distance $z$ by the exponential moment with $|t|$ the smaller of a fixed small constant and $z/(2Cm)$ gives the exponential factor for either tail. Split the list into two nearly equal halves. At least one half must deviate in size by at least $|b-\mu m|/2$. For each possible value of that half use the uniform bound $C/m$ from (7) on the other half, then sum, allowing either half to deviate. The case $m=1$ follows from the exponential moment.

Set $m_0=n/\mu$ and $y_m=(n-\mu m)/\sqrt m$. On $|m-m_0|\le K\sqrt{m_0}$ for fixed $K$, the mesh in decreasing $y_m$ is $(\mu+o(1))/\sqrt{m_0}$ and $m/m_0\to1$ uniformly. Outside this range but with $m_0/2\le m\le 2m_0$, (8) bounds the sum of $w_{n,m}$ by $C m_0^{-3/2}$ times a Gaussian tail tending to zero with $K$. The remaining ranges contribute exponentially little by (8). Hence the Riemann sums from (6)–(7) give

$$
t_n\rho^n\sim\frac{\int_{\mathbb R}\phi_\Sigma(0,y)\,dy}{\mu m_0^{3/2}},\qquad
y_m\ \Longrightarrow\
\frac{\phi_\Sigma(0,y)\,dy}{\int_{\mathbb R}\phi_\Sigma(0,v)\,dv}. \tag{9}
$$

The second statement uses the size-conditioned length distribution. In particular $m/n\to1/\mu$ in probability.

### 4.2. Joint path limit before rotation

Interpolate partial sums of $(X,W-\mu,Y)$ linearly at times $j/m$, dividing by $\sqrt m$. First consider unconditioned lists. Their limit in the uniform path metric is a centered continuous Gaussian motion $(G_1,G_2,G_3)$ with independent increments, starting at zero, whose time-one covariance is that of the triple. The third component takes values in $\ell^2$. We give the details of this step and the conditioning because omitting the fluctuation of $m$ could change the covariance.

For any finite coordinate projection, the joint characteristic functions at finitely many times converge by multiplying the expansions $1-\mathbb E\langle t,V\rangle^2/(2m)+O(m^{-3/2})$ over the disjoint time segments, where $V$ is the projected centered step. Fractional end steps tend to zero in mean square. This characteristic function argument implies convergence of bounded Lipschitz tests directly: add independent normal noise with covariance $\delta^2$ times the identity. The resulting densities converge on bounded sets by integration against the integrable Gaussian Fourier factor, using the normal integral and averaging over the original vector. Uniform second moments bound the probabilities outside large balls. Removing the noise costs at most its mean norm times the Lipschitz constant, tending to zero with $\delta$.

Here and below such Gaussian motions can be constructed using an orthonormal basis of the closed linear span of the countably many real step coordinates in the space of square-integrable random variables. Expanding those coordinates in the basis and replacing the basis elements by independent standard real Brownian motions gives the stated covariances. For a real motion one can start with a standard normal endpoint and, recursively on dyadic intervals, take the midpoint to be the endpoint average plus an independent normal of variance one quarter of the interval length. The two half increments are independent centered normals of the correct variance, by direct covariance calculation. The polygonal interpolants converge uniformly almost surely: the probability that any midpoint correction at level $l$ exceeds $2^{-l/8}$ is $O(2^{-l/2})$ by the fourth moment and a sum over the $2^l$ intervals. The sum of the thresholds and the probability tails both tend to zero. Continuity and limits from dyadic times give the asserted laws at all times.

The basis expansion converges in mean square in the uniform norm. Indeed for an independent centered increment sum $Q_j$ in a Hilbert space, the probability of $\max_{j\le m}\|Q_j\|>u$ is at most $\mathbb E\|Q_m\|^2/u^2$ by stopping at the first crossing and expanding the square, since future increments have conditional mean zero. For the mean-square version put $Q^*=\max\|Q_j\|$. The same stopping argument with the norm gives $u\Pr(Q^*>u)\le\mathbb E[\|Q_m\|\mathbf 1_{\{Q^*>u\}}]$. Integrating in $u$ and applying Cauchy–Schwarz gives $\mathbb E(Q^*)^2\le4\mathbb E\|Q_m\|^2$. Apply this on dyadic grids and pass to their increasing union. The time-one second moment of the omitted basis terms tends to zero by summability of the squared step coordinates. A subsequence with summably small uniform errors gives a continuous version. The same bound shows that deleting all but finitely many spatial coordinates costs arbitrarily little in mean uniform norm, uniformly for the normalized walks as well.

For a fixed finite projection, the interpolated increments over times $s,t$ have fourth moment at most $C|s-t|^2$. Over $j$ full steps the unnormalized fourth moment is $O(j^2)$ by expanding in coordinates and observing that any singleton index has zero mean. A partial step of fraction $a$ costs at most $Ca^4/m^2\le C(a/m)^2$. Combining at most three pieces gives the bound. Summing over dyadic adjacent pairs as above shows that except with probability $O(2^{-l/2})$, all increments at every dyadic level $h\ge l$ are at most $2^{-h/8}$. Successively refining the interpolation then bounds the uniform approximation error by a constant times $\sum_{h\ge l}2^{-h/8}$. Finite grids and projections therefore suffice for bounded Lipschitz path tests. This proves the unconditioned assertion.

Now fix a sequence of endpoints with $m\to\infty$ and $y_m\to y$ finite. On the first $j=\lfloor tm\rfloor$ steps with $0<t<1$ the conditioning in (6) assigns the likelihood ratio

$$
\frac{P_{m-j}(-1-S_j,n-\sum_{i\le j}W_i)}{P_m(-1,n)}.
$$

It is uniformly bounded for fixed $t$ and $y_m$ in a compact set by (7), whose denominator after scaling is bounded away from zero. By (7) its limit, as a weight on the unconditioned paths, is

$$
\frac{\phi_\Sigma\big(((0,y)-G_{12}(t))/\sqrt{1-t}\big)}
     {(1-t)\phi_\Sigma(0,y)},\qquad G_{12}=(G_1,G_2). \tag{10}
$$

More precisely the difference from this continuous bounded function of the corresponding walk value tends to zero in probability, by uniformity in (7), boundedness in probability of that value and the vanishing mesh. For finitely many queries strictly before one, choose the cutoff $t$ strictly after the last query, so every interpolation uses steps in the prefix. This gives all those finite-time limits. Formula (10) is the density of the required remaining independent Gaussian increment divided by the full endpoint density. Thus it gives the Gaussian process conditional on $G_{12}(1)=(0,y)$. Equivalently, subtract $t\operatorname{Cov}(G(1),G_{12}(1))\Sigma^{-1}G_{12}(1)$ from $G(t)$ and add the same linear expression with $(0,y)$ in place of the random endpoint. The subtracted residual process is independent of the endpoint by zero covariance, as seen by factoring joint Gaussian characteristic functions.

To include time one, the bounded likelihood estimate applies to the first half, and to the reversed last half by exchangeability. For either half use its own starting point and increments. All the grid and spatial approximation probability bounds above thus hold on both halves up to a constant, uniformly for endpoints in a compact range. Splitting at $\lfloor m/2\rfloor$ suffices, since a segment crossing the split is the sum of two segments. In particular the last small time interval can be replaced by its left endpoint with an error vanishing in probability as its length decreases. This proves the conditional path limit on the full closed interval.

Finally mix over $m$ using (9). The conditional Gaussian law just described is continuous in $y$ for bounded Lipschitz tests by its additive linear representation. Convergence to the corresponding test expectation at $y_m$ is uniform for bounded $y_m$, since any contradicting sequence has a subsequence on which $y_m$ converges. The tails are negligible by (8)–(9). The mixing measure is exactly the conditional law of $G_2(1)$ given $G_1(1)=0$. Consequently the mixed law is the original Gaussian law with only $G_1(1)$ pinned to zero. Because $\mathbb E[XY]=0$, the first and third paths converge jointly to

$$
F(t)=G_1(t)-tG_1(1),\qquad G_3(t),
$$

an independent variance-two Brownian bridge and Gaussian motion. In particular no conditioning on the size coordinate remains in the third path.

### 4.3. Rotation and pathwise use of the limit

Here is a precise way to use the path convergence. From every subsequence one can select a further sequence coupled to one copy of the limiting paths with almost sure uniform convergence. To see this, the path space has a countable dense family of polygonal paths with rational breakpoints and finitely supported rational values. For each $j$ cover it by countably many open balls of diameter below $2^{-j}$ with boundaries of limit probability zero. At each center only countably many radii can have boundary mass. Retain finitely many balls covering all but $2^{-j}$ of the limit law and partition by first membership, with one leftover cell. Cell probabilities converge by approximating indicators above and below with Lipschitz functions of distance to the set or its complement. Select a subsequence with total cell-probability differences below $2^{-j}$ at stage $j$. Given the limiting cell, match the two cell labels with their common masses, distributing the excess according to the remaining probabilities. Then sample the entire finite object given its assigned cell. Except on events with summable probabilities the labels agree outside the leftover cell, giving the claimed convergence. Any additional quantities converging in probability to constants can be required to converge almost surely along a further subsequence, by taking summable error probabilities. This argument allows deterministic limit comparisons below without a separate representation or mapping theorem.

Almost surely the bridge has a unique minimum on the time circle and no two distinct local minima there have equal values. For any two disjoint closed arcs with rational endpoints separated by gaps, take a continuous periodic piecewise linear function $g$ equal to one on the first and zero on the second. With breakpoints $t_i$ including 0 and 1 let $V=\sum_i g'_i(F(t_{i+1})-F(t_i))$, with slopes $g'_i$. Its variance is $2\int_0^1(g')^2>0$ and $\operatorname{Cov}(F(t),V)=2(g(t)-g(0))$, by the independent increments before bridging. Subtracting from $F$ its regression on $V$ leaves a path independent of $V$. Conditional on this path the two arc minima differ by an affine function of $V$ of nonzero slope, so equality has probability zero. Countably many pairs of arcs suffice by taking small neighborhoods of any two putative equal local minima. Also the minimum is strictly negative almost surely. At $j/N$ for $0\le j<N$ the minimum is unique by continuous normal differences and its index is uniform by cyclic symmetry of the bridged increments. Nonnegativity would require index zero for every $N$, an event of probability at most $1/N$ for each $N$.

Rotate both limiting paths at the minimum of $F$, adding the total increment on wrapping so that both new paths start at zero. Write $E$ for the rotated bridge. It is positive on $(0,1)$, zero at both endpoints, and has distinct interior local minimum values. For the third path a fixed rotation of increments preserves the law, since increments on disjoint arcs are independent Gaussian variables with covariance proportional to arc length. Its random rotation by the independent bridge therefore still gives a Gaussian motion independent of $E$. Divide this rotated motion by $\sqrt\mu$ and call it $B_0$. Its time-one covariance is that of $Y/\sqrt\mu$.

Under the preceding coupling the first minimum times converge to the unique minimizer, by compactness and uniform convergence. Rotation of increments is continuous at this limit, as follows by extending each path by $f(t+1)=f(t)+f(1)$ for paths starting at zero and using uniform continuity. In view of (6) and $m/n\to1/\mu$, after rotation we have joint convergence of the preorder paths

$$
\frac{S_{\lfloor mt\rfloor}}{\sqrt m}\ \longrightarrow\ E(t),\qquad
\frac{\sum_{i\le\lfloor mt\rfloor}Y_i}{\sqrt n}\ \longrightarrow\ B_0(t), \tag{11}
$$

with linear interpolation understood. This is the simultaneous cyclic shift familiar from conditioned tree walks, including Thévenin's degree-count analysis [7]. The random-length mixing in (9)–(10) is needed here.

### 4.4. Size bounds and transfer to free trees

Under the size-conditioned law, $L/n\to\ell$ and the number $F_*$ of fixed vertices satisfies $F_*/n\to2/\mu$, with exponentially small probability of any fixed positive deviation. Indeed $m/n$ has this property by (8)–(9). For $m$ in a sufficiently small linear window around $n/\mu$, the sums of independent planted leaf counts and fixed counts have the required exponential bounds by the exponential moment argument of (8). They are invariant under rotation. Dropping the endpoint restriction in the numerator of (6), summing over $m$ and dividing by the polynomial-order mass (9) preserves exponential decay. The root correction is bounded by one. Likewise the maximum over blocks of $W+X+1$ is $O(\log n)$ with probability tending to one, by a union bound and the exponential moment, taking a sufficiently large constant in front of $\log n$ to absorb the conditioning. This bounds the total of vertex mark norms in any one block up to a constant factor.

Call a block good if its even vertex has exactly one fixed child and no decoration at that vertex. Its nonroot even vertex then has degree two in the original tree. With probability tending to one every downward chain of $\lceil n^{1/4}\rceil$ consecutive blocks contains a good block. To prove this, in the unconditioned tree the expected number of vertices at each block depth is one by $\mathbb E(X+1)=1$. The expected number of paths from a given starting block with $h$ edges and all first $h$ blocks bad is $\theta^h$, with $\theta=\mathbb E[(X+1)\mathbf 1_{\rm bad}]<1$. This follows by exposing successive generations. Strict inequality holds because a good block can have a child block. For $h=\lceil n^{1/4}\rceil-1$ sum over possible starting depths up to $n$, then divide by (9). The resulting bound tends to zero.

We next justify forgetting the root. Let $u_n=|\mathcal F_n|$ and under the free law choose a uniform automorphism after choosing the tree. If we count with a distinguished fixed vertex, each vertex orbit of an unrooted tree contributes total weight one when every automorphism has weight the reciprocal of the group size. Indeed an orbit of size $a$ has stabilizers of relative size $1/a$ by the bijections between their cosets and the orbit. Given a distinguished vertex, the automorphism is uniform in its stabilizer. Hence for any root-independent tree event $A$,

$$
\Pr_{\rm free}(A,F_*>0)=\frac{t_n}{u_n}\,
\mathbb E_{\rm rooted}\left[\frac{\mathbf 1_A}{F_*}\right]. \tag{12}
$$

An automorphism without a fixed vertex must exchange the ends of a central edge. Repeated simultaneous deletion of leaves until one vertex or an edge remains is invariant under automorphisms. Exchanging the ends forces the two rooted halves to be isomorphic. There are at most $t_{n/2}$ such trees at even $n$, and none at odd $n$. Since $u_n\ge t_n/n$, (9) gives $\Pr_{\rm free}(F_*=0)=o(1)$. Under the rooted law $n/F_*\to\mu/2$ in mean absolute difference by the exponential concentration and $1\le F_*\le n$. Taking $A$ certain in (12) shows $t_n/(n u_n)\to2/\mu$. Applying (12) again, the free and root-forgotten laws differ by $o(1)$ uniformly over all tree events. In particular no uniformity of orbit sizes on a fixed tree is assumed.

## 5. Which cuts survive at scale $\sqrt n$?

Use the coupling of §4.3 along any chosen further subsequence where (11) holds uniformly and the bounds of §4.4 hold eventually, with $L/n\to\ell$. For a path $E$ as in (11) define the compact set

$$
\mathcal I(E)=\{[a,b]:0\le a\le b\le1,\quad
E(a)=E(b)=\min_{a\le t\le b}E(t)\}.
$$

We identify intervals with endpoint pairs. This is the classical excursion relation described, for example, immediately after Definition 2.4 in [8]. The defining conditions are closed under uniform convergence of paths and convergence of endpoints, by continuity. Include degenerate intervals.

**Lemma 1.** Each rooted subtree cut in the original tree is represented, up to vertices of at most one block, by an interval of complete blocks. Every subsequential limit of these intervals after division by $m$ belongs to $\mathcal I(E)$. Conversely, every positive-length member of $\mathcal I(E)$ can be approached by intervals of subtrees rooted at nonroot even fixed vertices of original degree two.

**Proof.** Use times $i/m$ at block boundaries, with block $i+1$ read at step $i+1$. An even fixed vertex gives an entire block subtree, a consecutive interval $[i/m,j/m]$. Its walk first hits $S_i-1$ at $j$, since the local pending count starts at one. An odd fixed vertex gives the consecutive forest of its even fixed children, plus part of its own block. If there are $q$ such children, the walk ends at $S_i-q$ and never goes lower before the end. For $q=0$ take an empty interval. A vertex in a decoration gives only part of one block and an empty interval. Since $q=O(\log n)$ uniformly, (11) proves the first direction. Only the preorder of the collapsed block tree is used here.

For the reverse direction fix $[a,b]$ of positive length with endpoint height $h$. First suppose $E>h$ on $(a,b)$. For any sufficiently small $\delta>0$, the interval $[a+\delta,b-\delta]$ is strictly above some level $h_2>h$. Choose $h<h_1<h_2$. The two points $a,b$ are below $h_1$. If instead an interior point has height $h$, it is a local minimum and there can be only one such point. Neither endpoint is then a local minimum, since the minimum values are distinct. Moreover $h>0$ and $0<a<b<1$. There are points immediately outside the interval, within $\delta$ of each end, with heights strictly below $h$. Choose $h_1<h_2<h$ strictly above the heights of those two points. Use $[a,b]$ itself as the central interval in this case.

Thus in both cases there is a central closed interval of positive length strictly above $h_2$, flanked by points strictly below $h_1$, with the left and right gaps lying within $\delta$ of $a$ and $b$ respectively. These strict bounds persist on the discrete grid for large $n$, rounding the flanking points and central endpoints to neighboring grid points. Choose a grid index in the middle of the central interval. For $t=h_1,h_2$, let $i_t$ be the last index before that middle index with $S_{i_t}\le t\sqrt m$. It lies in the left gap. The next step crosses above the level, so $S_{i_t}\ge t\sqrt m-O(\log n)$. The first hit of $S_{i_t}-1$ occurs in the right gap: the walk stays above $S_{i_t}$ through the middle and the rest of the central interval, ends below $S_{i_t}$ at the right flanking point and cannot jump down by more than one. This gives two block subtrees containing the middle block, with both endpoint pairs in the prescribed neighborhoods.

The two roots lie on one ancestral chain. Their starting walk heights differ by at least $(h_2-h_1)\sqrt m-O(\log n)$. Across a parent to a child the starting height increases by the number of later siblings, at most $O(\log n)$ by §4.4, because each earlier sibling subtree consumes one pending slot. Thus the chain between the two roots contains more than $\lceil n^{1/4}\rceil$ internal blocks eventually. A good internal block supplies the required vertex. Its interval is nested between the other two. Taking successively smaller neighborhoods proves the assertion. For finitely many distinct target intervals, choose disjoint neighborhoods in the space of endpoint pairs to obtain distinct vertices simultaneously. $\square$

For a continuous Hilbert-valued path $b$ starting at zero and a tuple $J=(J_1,\ldots,J_r)$ of intervals, let $V(b,J)$ be the sum of increments of $b$ on the pieces cut out by all their endpoints, taking the sign $(-1)^q$ on a piece covered by $q$ interiors. Endpoints themselves have no weight. This finite sum is continuous jointly in the path and endpoints for fixed $r$. In fact after sorting the $2r$ endpoints the signs alternate, and coincident endpoints produce zero increments between them. Set $V(b,\varnothing)=b(1)$.

For any fixed number of flips with converging representative intervals $J_n\to J$, their signed vertex sum divided by $\sqrt n$ converges to $V(B_0,J)$. Indeed each partial block costs at most $O(\log n)$ in norm and the planted correction at most one. The process of complete block sums of $Z$ divided by $\sqrt n$ converges by (5) and (11) to $B_0+\beta E/\sqrt\mu$. The $E$ term contributes zero to the signed increments. To see this, intervals given by rooted subtrees are disjoint or nested, with possible shared endpoints. For a nested or disjoint family the sign function is the constant one plus a linear combination of the interval indicators, by expanding the product of the factors $1-2\mathbf 1_{J_i}$ off the endpoints. Each nonempty intersection of positive length is one of the intervals. Its $E$ increment vanishes, as does the total $E$ increment. The interval family obtained as a limit has this same property. Alternatively, by the absence of equal interior local minima two members of $\mathcal I(E)$ cannot cross strictly: for $a<c<b<d$ the two heights of $[a,b]$ and $[c,d]$ would have to agree and both $c,b$ would be local minima. The same argument with no flips gives $I/\sqrt n\to B_0(1)$.

## 6. The limit of the optimization and the equality event

Define, for $r\ge1$,

$$
G_r(E,b)=\max_{J\in\mathcal I(E)^r}
\left(\|b(1)\|^2-\|V(b,J)\|^2\right),\qquad
Q=\sup_{r\ge1}\{G_r(E,B_0)-2\ell r\}. \tag{13}
$$

The maxima exist by compactness. They are measurable: for any converging sequence of path pairs, a subsequence of maximizing endpoint tuples realizes the upper limit with limiting endpoints still feasible. Thus each maximum is upper semicontinuous. Since $G_r\le\|B_0(1)\|^2$ and $\ell>0$, the supremum for $Q$ is attained at finite $r$ almost surely. In particular there is no passage through an infinite number of cuts at bounded cost.

On the coupled sequence, any orientation giving a positive gain has $2Lm_*\le\|I\|^2$ by (1)–(2). The right side divided by $n$ has a finite limit, while $L/n\to\ell>0$, so $m_*$ is bounded along that sequence. Extract further to make $m_*$ and the number $r$ of majority changes constant, and the intervals convergent. The majority signs agree with the prescribed flips up to a common sign. The error in (2) divided by $\sqrt n$ tends to zero. For $r>0$ the upper limit of four times the gain divided by $n$ is at most $G_r-2\ell m_*\le Q$. For $r=0$ the signed norm has the same leading value as without any change, while positive gain requires $m_*\ge1$. The resulting bound $-2\ell m_*<0$ is impossible. This proves that if $Q<0$ there is eventually **no** positive gain, and also bounds the normalized optimum above by $\max(0,Q)$ in the limit.

If $Q>0$, a maximizing tuple has no degenerate or repeated intervals, since one could omit an empty flip or cancel two identical flips and reduce the cost. Cancellation of every flip would give nonpositive gain. By Lemma 1 realize these intervals simultaneously at degree-two vertices. Equation (3) and the signed sum limit give normalized gain tending to $Q$. The bipartite choice always gives zero gain. Thus along the coupling

$$
\frac{4(M-B)}{n}\ \longrightarrow\ \max(0,Q),
\quad\text{and}\quad
\mathbf 1_{\{M=B\}}\ \longrightarrow\ \mathbf 1_{\{Q<0\}}
\quad\text{whenever }Q\ne0. \tag{14}
$$

The following point rules out a boundary mass. It is not enough to check a fixed interval tuple, since the optimizer depends on the Gaussian motion.

**Lemma 2.** For fixed $E$, $r\ge1$ and $a>0$, the probability that $G_r(E,B_0)=a$ is zero.

**Proof.** Conditional on $E$, use a fresh copy of the motion with the same law, which is possible by independence. Use the independent scalar Gaussian coordinates in the basis and dyadic construction of §4.2. The motion has finite linear approximations $P_j$ in finitely many of these coordinates with the remainder independent of those coordinates and $\|P_j-B_0\|_\infty\to0$ almost surely along a deterministic subsequence. Indeed one can first truncate the basis with a summably small probability of error and then truncate the dyadic construction for the finitely many motions left with another summably small probability of error.

At a path of level $a$ choose a maximizing tuple $J$. The function $D_J(b)=\|b(1)\|^2-\|V(b,J)\|^2$ is a continuous quadratic form. The derivative at $t=1$ of $D_J(B_0+(t-1)P_j)$ tends to $2D_J(B_0)=2a$. For some finite $j$ it is positive. Holding the remainder and the direction of the finite standard normal vector fixed, its radius has a density by polar coordinates, independently of them. At a positive radius with this derivative property, every sufficiently close larger radius gives $G_r>a$, by keeping that same tuple. Such radii within the level set are at most countable: their open right-hand gaps contain distinct rational numbers. For measurability one may use the larger set of level points isolated on the right within that level, described by requiring the absolute distance from $a$ to have positive minimum on every closed rationally trimmed subinterval of a right-hand gap. The function of radius is continuous since the quadratic forms are uniformly bounded on bounded sets for fixed $r$ and depend continuously on the compact tuple set. Thus each finite approximation gives a null event by integration over directions and remainders. A countable union suffices. $\square$

By independence from $E$, Lemma 2 applies with $a=2\ell r$. Taking a countable union gives $\Pr(Q=0)=0$. From every subsequence we obtained a further coupling with the same limiting law, so (14) proves convergence in distribution of the gain and convergence of the equality probability to $c=\Pr(Q<0)$ for the rooted model. Equation (12) transfers both conclusions to the uniform free model.

## 7. Strict bounds on the probability

Write $R=\mathbb E\|Y\|^2$ for the residual second moment. We prove in §8 the strict comparison

$$
0<R<4\mathbb E H,\qquad
\mathbb E\|B_0(1)\|^2=R/\mu<2\ell. \tag{15}
$$

For nondegeneracy alone take $D=0$, with either no decoration or just one two-cycle of single-vertex trees. Both have positive probability, $X=-1$ in both, and the first coordinate of $Z$ changes from $1$ to $-1$. Thus the covariance is nonzero.

We include a probability argument to get the strict half bound from (15). For any nonzero centered Hilbert Gaussian $G$ of finite second moment as constructed above, and any $u>\mathbb E\|G\|^2$,

$$
\Pr\{\|G\|^2<u\}>1/2. \tag{16}
$$

First let $S$ be the squared norm of a nonzero finite-dimensional projection, a sum of independent squares of standard normals with positive weights $\lambda_j$ after orthogonal diagonalization and omission of zero variances. Fix $\mathbb E\|G\|^2<x<u$. Gaussian integration gives

$$
\mathbb E e^{it(S-x)}=a(t)e^{-ih(t)},\quad
a(t)=\prod_j(1+4t^2\lambda_j^2)^{-1/4},\quad
h(t)=tx-\tfrac12\sum_j\arctan(2t\lambda_j).
$$

For example each square contributes $(1-2it\lambda_j)^{-1/2}$ with the branch continuous from one, by differentiating the Gaussian integral and integrating by parts. For $\eta>0$,

$$
\mathbb E\arctan((S-x)/\eta)
=-\int_0^\infty e^{-\eta t}a(t)\frac{\sin h(t)}{t}\,dt.
$$

Indeed differentiating $\int_0^\infty e^{-\eta t}\sin(zt)\,dt/t$ in $z$ gives $\eta/(\eta^2+z^2)$ and its value at zero is zero. Expectation interchanges with this integral by $\mathbb E|S-x|<\infty$ near zero and exponential decay at infinity. Now $h(0)=0$ and $h'(t)=x-\sum_j\lambda_j/(1+4t^2\lambda_j^2)$ is positive and nondecreasing. Substitution $v=h(t)$ leaves $\sin v$ multiplied by the positive decreasing weight $e^{-\eta t}a(t)/(t h'(t))$. The integral before its minus sign is nonnegative by pairing successive positive and negative half periods. Taking $\eta\downarrow0$ by bounded convergence gives $\Pr(S\le x)\ge1/2$. The same holds for a zero projection. Increase the coordinate projections to the whole space to obtain $\Pr(\|G\|^2\le x)\ge1/2$ by decreasing events.

Every nonempty open interval of positive squared norms has positive probability. To see this, use the independent normal expansion at time one. Take enough terms to include a nonzero vector coefficient and to put the tail in a sufficiently small ball with positive probability by its second moment. A suitable multiple of that nonzero vector has squared norm interior to the interval. A neighborhood of the corresponding finite coefficient choices has positive probability independently of the tail. This proves (16).

On $\|B_0(1)\|^2<2\ell$ all terms in (13) are strictly negative with a common negative upper bound. Thus (15)–(16) give $c>1/2$. To see $c<1$, fix any of the limiting excursions. Take a component of the open set where it exceeds half its maximum. Its closure $J$ lies in $\mathcal I(E)$ and has length strictly between zero and one. The motion increments $U'$ on $J$ and $V'$ on its complement are independent centered Gaussians with covariance that of $B_0(1)$ times the respective lengths. The one-flip improvement before cost is

$$
\|U'+V'\|^2-\|V'-U'\|^2=4\langle U',V'\rangle.
$$

This exceeds $2\ell$ with positive probability: both increments can lie in small balls about the same sufficiently large multiple of a nonzero coefficient vector, by the finite approximation argument just used. Hence for every such $E$ the conditional probability of $G_1>2\ell$ is positive. Integrating proves $c<1$. The specific interval need not be selected measurably in $E$, since it only gives a pointwise lower bound on the measurable conditional probability of the maximum event.

## 8. An exact certificate for (15)

This section reduces the only numerical comparison to bounded rational arithmetic. The existence of the limit and its strict upper bound in §7 do not require this computation.

### 8.1. Residual variance

For a single unit put $v=\mathbb E U$ and $g=\mathbb E[(D-1)U]$. With $S=D-1$ and $U^\circ=U-v$, the block variables of (5) satisfy

$$
X=S+\sum_{i=1}^D S_i,\qquad
Z=U^\circ-Sv-\sum_{i=1}^D U_i^\circ.
$$

Given the parent, the child sums have mean zero. Their expected cross moment is $\mathbb E D\cdot g=g$, canceling the $g$ from the parent in $\mathbb E[XZ]$. Hence $\mathbb E[XZ]=-v$. Squaring and conditioning gives $\mathbb E\|Z\|^2=2\mathbb E\|U\|^2-\|v\|^2-2\langle v,g\rangle$. Subtracting the projection onto $X$ gives

$$
R=2\mathbb E\|U\|^2-\tfrac32\|v\|^2-2\langle v,g\rangle. \tag{17}
$$

For a rooted type $T'$ of size $b'$ let $a(T')$ be its full planted signed vector starting with plus, and $l(T')$ its number of vertices without children. Write $r=\rho^{b'}$ and define

$$
c(r)=\frac{r^2}{1-r},\qquad d(r)=\frac{r^2(2-r)}{(1-r)^2}.
$$

Here $c(r),d(r)$ are the sums of $r^h,h r^h$ over $h\ge2$. If the root has $j$ children then $a(T')=f(j+1)-\sum a(\text{child tree})$. In particular its coordinate sum is one by induction, and its sum of absolute values is at most $2b'-1$ by summing planted degrees.

Let $N$ count all children at one fixed vertex, including the decoration roots. Let $A_*$ be the sum of the planted signed vectors of the decorating trees, counted with multiplicities and with plus at their roots. Thus $U=f(1+N)-A_*$. All sums below run over rooted types. Put

$$
\begin{aligned}
C&=\sum c(r),& w&=\sum c(r)a(T'),\\
V&=\sum d(r)\|a(T')\|^2,& J_*&=\sum c(r)\sum_{j\ge4}|a_j(T')|.
\end{aligned}
$$

The sums converge absolutely since $T(\rho)=1$ and the additional exponential factors dominate the degree bounds. From the independent Poisson counts, $\mathbb E N=1+C$, $\mathbb E A_*=w$ and $\mathbb E\|A_*\|^2=\|w\|^2+V$, using equality of the mean and variance of each Poisson count.

For a Poisson variable $K$ of mean $\gamma$, summing its mass function gives $\mathbb E[K h(K)]=\gamma\mathbb E[h(K+1)]$ whenever absolutely integrable. Applying this to a cycle count of length $h\ge2$ adds $h$ children in the term paired with $a(T')$. The first three entries of $f(1+N+h)$ are then one, so the inner product is at least $1-\sum_{j\ge4}|a_j(T')|$. Consequently the cross term $\mathbb E\langle f(1+N),A_*\rangle$ is at least $C-J_*$. It follows that

$$
\mathbb E\|U\|^2\le 2-C+\|w\|^2+V+2J_* . \tag{18}
$$

Applying the same shift to $D$ gives $g_j=\Pr(N=j-2)$ with negative arguments assigned probability zero, since $A_*$ is independent of $D$. Also $v_j=\Pr(N\ge j-1)-w_j$. The generating function of $N$ is $\rho\exp(\sum_{h\ge1}T(\rho^h)z^h/h)$ by (4) and the Poisson counts. Thus for $P_i=\Pr(N=i)$,

$$
P_0=\rho,\quad iP_i=\sum_{h=1}^i T(\rho^h)P_{i-h},\qquad
\mathbb E H=\rho+\sum c(r)l(T'). \tag{19}
$$

Here the first identity uses $T(\rho)=1$, the recurrence follows by differentiation, and a fixed vertex itself counts as a leaf precisely when $N=0$.

### 8.2. Finite bounds and tails

The accompanying exact script is **covariance.py**. We specify the arithmetic so that the comparison can be reproduced without any floating-point library.

1. Enumerate all rooted types through size ten. Start with the empty child list for the one-vertex tree. At order $j$ run over all multisets of previous types of total order $j-1$, using a fixed order on the types to list each multiset once. The recurrence above gives $a$, and $l$ is one for an empty list and the sum of child counts otherwise. Retain distinct types even if their statistics coincide. The counts are $1,1,2,4,9,20,48,115,286,719$.
2. Put $a_0=33831/10^5$, $b_0=33833/10^5$. For $h\ge2$ set $L_h(x)=\sum_{j=1}^{10}t_jx^{hj}$ and $U_h(x)=L_h(x)+x^{11(h-1)}$. If $\rho\le x<1$ the latter bounds $T(\rho^h)$ above by factoring out $\rho^j$ and using $T(\rho)=1$. If $\rho\ge x>0$ the former is a lower bound. For $P(x)=\sum_{i=0}^{15}x^i/i!$ compute

$$
u=1+\sum_{h=2}^{15}U_h(a_0)/h+\frac{a_0^{15}}{16(1-a_0)},\qquad
v_0=1+\sum_{h=2}^{15}L_h(b_0)/h.
$$

The last upper term uses $T(\rho^h)\le\rho^{h-1}$. Rational substitution gives $u<17$,

$$
a_0\left(P(u)+\frac{u^{16}}{16!(1-u/17)}\right)<1,
\qquad b_0P(v_0)>1.
$$

After the term of degree 16, successive ratios in the exponential tail are at most $u/17$. The equation $1=\rho\exp(1+A(\rho))$ therefore excludes $\rho\le a_0$ and $\rho\ge b_0$.

3. For sizes through ten, use $a_0$ for lower bounds on $C,\mathbb E H$ and $b_0$ for upper bounds on $V,J_*$. To bound $|w_j|$ first sum the signed $a_j$ within each size $i$, take the absolute value, multiply by $c(b_0^i)$ and sum over those sizes. Call the resulting vector $w^+$. The unenumerated mass at $\rho$ is at most $M_0=1-L_1(a_0)$, using the same finite sum for $h=1$. Put $q=11$. Bound the remaining contribution to $J_*$ and the sum of absolute values of the omitted part of $w$ by $e_0$, and the remaining contribution to $V$ by $e_1$, where

$$
e_0=M_0\frac{2q b_0^q}{1-b_0^q},\qquad
e_1=M_0\frac{8q^2 b_0^q}{(1-b_0^q)^2}.
$$

Indeed after removing the factor $\rho^i$ these majorants use $\|a\|\le\|a\|_1\le2i$ and are maximal at $i=q$, since $b_0(q+1)^2<q^2$ and the denominators increase. Thus $\|w\|^2\le\|w^+\|^2+2e_0\max_j w_j^++e_0^2$.
4. Use (19) through $P_5$ with positive terms, bounding $T(\rho)=1$ exactly and the others by the polynomials in step 2. For $j=1,\ldots,7$ subtract upper bounds on $\sum_{i=0}^{j-2}P_i$ and $w_j^++e_0$ from one for the lower bound on $v_j$. The resulting outward bounds include

$$
\begin{aligned}
\mathbb E\|U\|^2&<2.327,\qquad 4\mathbb E H>2.131,\\
(v_j)_{j=1}^7&\ge(.8269,.6448,.3214,.1316,.0486,.0170,.0058),\\
(g_j)_{j=1}^7&\ge(0,.3383,.3383,.1913,.0831,.0316,.0112).
\end{aligned}
$$

All seven lower bounds for $v_j$ are positive. For the tail complete the square to get $-3v_j^2/2-2v_j g_j\le 2g_j^2/3$. Since $g_j\ge0$ and $\sum_j g_j=1$, use two thirds of the squared remaining mass as an upper bound for this tail. Substitution of the displayed bounds into (17) gives $R<2.107<4\mathbb E H$. This proves (15) and completes the theorem. $\square$

## Verification Scope

The existence and characterization of the limit and the bound $c<1$ are analytic. The strict lower bound $c>1/2$ uses the finite rational comparison in §8 together with the analytic tail bounds proved there. The scripts use integer arithmetic and exact fractions. The rounded inequalities in §8 imply $R<2.107$ on their own using the supplied finite certificate. The script checks their substitution separately.

Additional tests are independent of that comparison. Through nine vertices, an automorphism enumeration and the two-generation sampling formula give identical joint masses by size, number of fixed vertices and block count. The orientation search covers all 987 free trees through 12 vertices, with an independent permutation search through eight. Its success counts agree with the corresponding rows of [1, Table 3]. The cut identities receive separate checks through ten vertices. No finite tree frequencies are used to infer the limit.

OpenAI Codex and parallel AI agents carried out the derivation and internal review. There is no human peer review or proof-assistant certification. The accompanying audit identifies the search scope and the role of each verification script.

## References

1. L. Alemany-Puig, J. L. Esteban and R. Ferrer-i-Cancho, [On The Maximum Linear Arrangement Problem for Trees](https://arxiv.org/pdf/2312.04487v1), arXiv:2312.04487v1, 7 December 2023. See §2, §5.1, §5.3, equation (23), Conjectures 5.3–5.5 and Table 3. See also [version 5](https://arxiv.org/pdf/2312.04487v5), 9 July 2024, §4.3, equation (24) and Conjecture 4.4.
2. L. Alemany-Puig, J. L. Esteban and R. Ferrer-i-Cancho, [Maximum linear arrangement: exact algorithms for specific classes of graphs and approximation algorithms for wide classes of graphs](https://doi.org/10.1007/s10878-026-01454-z), *Journal of Combinatorial Optimization* 52 (2026), article 16, §7.
3. K. Panagiotou and B. Stufler, [Scaling limits of random Pólya trees](https://arxiv.org/abs/1502.07180), Lemma 4.2 and the proof of Theorem 1.1. Boltzmann sampling and the critical branching structure.
4. B. Gittenberger, E. Y. Jin and M. Wallner, [On the shape of random Pólya structures](https://arxiv.org/abs/1707.02144), Theorem 2 and §4.1. Interpretation of the fixed vertices and their attached forests.
5. B. Stufler, [The continuum random tree is the scaling limit of unlabelled unrooted trees](https://arxiv.org/abs/1412.6333). Background on the unrooted model.
6. M. Drmota and A. Lladó, [Almost every tree with $m$ edges decomposes $K_{2m,2m}$](https://www.dmg.tuwien.ac.at/drmota/DrmotaLladoAlmostRevisedb.pdf), Lemmas 1–2. Bipartition imbalance of the base tree.
7. P. Thévenin, [Vertices with fixed outdegrees in large Galton-Watson trees](https://arxiv.org/abs/1812.07365), Theorem 1.1(i) and §4.1, Lemmas 4.1–4.2. Conditioned walks and joint rotation with a second process.
8. I. Kortchemski, [Random stable laminations of the disk](https://arxiv.org/abs/1106.0271), §2.2.1, Definition 2.4 and the excursion relation preceding Proposition 2.5.
