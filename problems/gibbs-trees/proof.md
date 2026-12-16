# Two agreement thresholds for random spanning trees

## 1. Results

Assign independent uniform $[0,1]$ labels $U_e$ to the $M=\binom n2$ edges of $K_n$. All limits are as $n\to\infty$. For a spanning tree $T$, put

$$
H(T)=\sum_{e\in T} U_e,\qquad
P_\beta(T)=\frac{\exp(-\beta H(T))}{Z(\beta)},\qquad
Z(\beta)=\sum_T\exp(-\beta H(T)).
$$

Here $\beta=\beta_n\ge0$ is deterministic. Write $T_*$ for the minimum spanning tree. All tree costs are distinct almost surely, since conditioning on all but one label in a symmetric difference rules out a tie. Compare two algorithms from the same fixed vertex.

* Prim adds the cheapest edge from the visited set to its complement at each step.
* The walk chooses a neighbor with probability proportional to the incident conductance $w_e=\exp(-\beta U_e)$. Record the edge of first entrance at each newly visited vertex.

Let $A_n$ be the conditional probability given the labels that the entire ordered lists agree. Let $B_n$ be the conditional probability that their final edge sets agree. We prove below that $B_n=P_\beta(T_*)$.

Kúsz [1, Theorems 1.4–1.5 and Problem 2] located the two transitions up to logarithmic factors. The question asks for both scales up to constant factors. The following gives their full limiting profiles.

**Theorem 1 (agreement).** For $r>0$ let $\Pi_r$ be a Poisson process of rate $r$ on $(0,\infty)$ and write

$$
V_r(c)=\prod_{x\in\Pi_r}(1+e^{-cx})^{-1},\qquad c>0.
$$

Set $V_r(0)=0$, $V_r(\infty)=1$. Convergence in law below refers to randomness of the labels. For $a,b\in[0,\infty]$,

$$
\begin{aligned}
\beta/n^2\to a &\quad\Longrightarrow\quad
 B_n\ \Rightarrow\ V_{1/2}(a),&
 \mathbb E B_n&\to 2^{-1/(2a)},\\
\beta/n^3\to b &\quad\Longrightarrow\quad
 A_n\ \Rightarrow\ V_{1/18}(b),&
 \mathbb E A_n&\to 2^{-1/(18b)} .
\end{aligned} \tag{1}
$$

The means at zero and infinity are read by continuity. Thus if $n^2\ll\beta\ll n^3$, the edge sets agree with probability tending to one and the discovery orders disagree with probability tending to one. We write $x\ll y$ for $x/y\to0$.

The two constants have different origins. For tree equality essentially every edge outside the minimum tree can compete with the largest edge on its path. For ordered equality only a fraction of the very small spacings between successive labels can be used. The two edges have to compete at the same exploration step. We count these spacings through the growing component of the random graph process.

### 1.1. The rank needed for a prescribed mass

Order all $N=n^{n-2}$ spanning trees by increasing cost as $T_1,T_2,\ldots$ and put

$$
k_q=\min\left\{k:\sum_{i=1}^k P_\beta(T_i)\ge q\right\}
\quad(0<q<1).
$$

Makowiec, Salvi and Sun [2, Question 6, last sentence] ask for $k_{1/2}$, denoted there by $k_0$. The result applies to every fixed $q$. We use natural logarithms. Define

$$
m(u)=\int_0^1 e^{-ux}\,dx,\qquad
d(u)=u(\log m)'(u)-\log m(u),\qquad
I=\int_0^\infty\log(1+e^{-x})\,dx=\frac{\pi^2}{12}.
$$

Let $\Phi$ be the standard normal distribution function. Write $o_p$ for an error negligible in probability on the specified scale.

**Theorem 2 (mass ranks).** The following regimes exhaust the possibilities by taking subsequences.

1. If $\beta\sqrt n\to z<\infty$, then $k_q/N\to \Phi(\Phi^{-1}(q)-z/\sqrt{12})$ in probability.
2. If $\beta\sqrt n\to\infty$ and $\beta\ll n$, then

$$
\log k_q=\log N-(n-1)d(\beta)+o_p\!\left(n\min(\beta^2,1)\right).
\tag{2}
$$

3. If $\beta/n\to s\in(0,\infty)$, then $(\log k_q)/n\to h(s)>0$ in probability. Here $h(s)=f(s)-sf'(s)$ for a continuously differentiable function $f$ given by a deterministic convergent prescription in §7.
4. If $n\ll\beta\ll n^2$, then

$$
\frac{\beta}{n^2}\log k_q\ \longrightarrow\ I
\quad\text{in probability}. \tag{3}
$$

5. If $\beta/n^2\to a\in(0,\infty)$, form the list of **all finite subset sums** of $\Pi_{1/2}$ in increasing order, $0=D_1<D_2<\ldots$. Then

$$
k_q\ \Rightarrow\
\min\left\{k:\frac{\sum_{i\le k}e^{-aD_i}}{\prod_{x\in\Pi_{1/2}}(1+e^{-ax})}\ge q\right\}.
\tag{4}
$$

6. If $\beta/n^2\to\infty$, then $k_q=1$ with probability tending to one.

The growing ranks in (2)–(3) and at fixed $s$ are specified on the logarithmic scale. In particular, for $1\ll\beta\ll n$ one has $\log k_q=n(\log(n/\beta)+1)+o_p(n)$. For $\beta\to0$ with $\beta\sqrt n\to\infty$ the loss $\log(N/k_q)$ is asymptotic in probability to $n\beta^2/24$. These follow by expanding $m(u)=(1-e^{-u})/u$ with $m(0)=1$.

**Theorem 3 (lowest costs).** On each fixed $[0,L]$, the ordered list of all $n^2(H(T)-H(T_*))$ in that interval converges in law, including the count, to the ordered list of the $D_i$ there. If $\beta/n^2\to a\in(0,\infty)$, the entire sequence of ranked probabilities, padded with zeros, converges in distribution for the sum-of-absolute-values norm to $(V_{1/2}(a)e^{-aD_i})_{i\ge1}$.

The spectrum here is measured from the random minimum. The separate questions in [2] about the diameter at a given rank are outside these assertions.

### 1.2. Proof plan and antecedents

We first prove the component estimates used on both scales. We then factor the exact probability of retaining the minimum tree in Kruskal order. The possibility of independent alternatives at successive mergers was described by Read [3, §II.F]. The conditional distribution of the unused labels is in Kúsz [1, Lemma 3.2]. The issue is to bound all routes through other components and all competing choices at a single merger. The estimate in §3 handles both errors even when $\beta/n$ tends to infinity arbitrarily slowly.

Section 4 derives the lowest costs and the cold regimes of Theorems 1–2. Sections 5–6 treat the discovery order by marking adjacent ranks in a uniform edge permutation before introducing their continuous spacings. Sections 7–8 give the remaining ranks using a regularized determinant and information concentration. Related earlier results include fixed-temperature partition-function limits [4], empirical central limit results [5] and local and overlap results [6, 7]. We derive the graph and probability estimates below.

## 2. Random graph bounds at mergers

Read edges in increasing order. Kruskal accepts an edge precisely when its ends are in different components of the previously read graph. The accepted edges span each current component by induction. Each acceptance is the cheapest edge leaving one such component. Any spanning tree missing the cheapest edge across a cut can be improved by adding it and deleting another crossing edge on the resulting cycle. This proves that Kruskal and Prim both give $T_*$. These arguments need only strict edge labels.

For a Kruskal merger let $a_f\le b_f$ be the two component sizes just before the accepted edge $f$. We will need

$$
\lim_{K\to\infty}\limsup_n
\frac1n\mathbb E\sum_{f\in T_*}a_f\mathbf 1_{\{a_f>K\}}=0.
\tag{5}
$$

We give the details, as a bound by $n\log n$ for the untruncated sum would lose information near $\beta=n$.

### 2.1. Exploration estimates

Use the time $t=-n\log(1-p)$ corresponding to a label $p$. Edge clocks are independent exponentials of rate $1/n$. At time $t$ each pair is present with probability $1-e^{-t/n}$. On a fixed set of $r\le n$ vertices explore the component of a specified vertex, processing one discovered vertex at a time and exposing its links to all still undiscovered vertices. Each initially unseen vertex may use a private sequence of independent trials with success probability $1-e^{-t/n}$ until first discovery. The trials expose distinct independent edges. Continue the sequences artificially after the exploration stops. If component size is $j$, exactly $j-1$ of the $r-1$ sequences have had a success by trial $j$. Thus

$$
\Pr\{|C|=j\}\le
\Pr\{\operatorname{Bin}(r-1,1-e^{-tj/n})=j-1\}. \tag{6}
$$

If size is at least $k\ge2$, then by trial $k-1$ at least $k-1$ have had a success. After a component is exposed, edges entirely outside it remain independent with the original law.

For a binomial variable of mean $m_0$, the exponential moment at $u$ is at most $\exp(m_0(e^u-1))$ by $1+x\le e^x$. The bounds used below follow by applying this to either sign of $u$. In particular a shortfall $z\le m_0$ has probability at most $\exp(-z^2/(2m_0))$ for $m_0>0$ by $u=-z/m_0$. A target $h$ with $m_0\le(1-\eta)h$, $0<\eta\le1$, is reached with probability at most $\exp(-\eta^2h/4)$ by taking $u=\eta/2$ and $e^u\le1+u+u^2$.

For $r=n$, $j\le n/2$ and $t\ge 10$, (6) gives

$$
\Pr\{|C|=j\}\le
\binom{n-1}{j-1}(tj/n)^{j-1}e^{-tj/2}
\le (et)^j e^{-tj/2}\le e^{-tj/6}.
\tag{7}
$$

Here $\binom{n-1}{j-1}=(j/n)\binom nj$, $\binom nj\le(en/j)^j$ by the binomial expansion at $j/n$, and $\log(et)\le t/3$ for $t\ge10$.

For $0<\delta\le1/2$ and $1+\delta\le t\le 2$ set $x_*=1-(1-\delta/4)/t$. With $s=t-1$ and $y=s+\delta/4$,

$$
\frac{1-e^{-t x_*}}{x_*}\ge
\frac{t(1+y/2)}{1+y+y^2/2}\ge1+\delta/20.
$$

The first bound uses $e^y\ge1+y+y^2/2$. The numerator minus denominator in the last fraction is $s-y/2-\delta y/8\ge 7s/32$ and the denominator is below four. The ratio on the left decreases as its argument $x_*$ increases, by $e^{tx}\ge1+tx$. For $j/n\le x_*$ the mean in (6) with $r=n$ exceeds $j-1$ by at least $\delta j/20$ (subtracting the one trial costs at most one), and is at most $2j$. Thus its mass there is at most $e^{-c\delta^2j}$, with $c>0$ an absolute constant. For $2\le t\le10$ and $j/n\le1/2$ the same bound holds by $2(1-e^{-1})>1$ and the mean bound $10j$. Constants $c,C>0$ may change at each occurrence.

If $j/n>x_*$ in the first range, the graph remaining after exposure has $tr/n\le1-\delta/4$. Its probability of a component of size at least $k\ge2$ is at most $n e^{-c\delta^2 k}$, by the trial $k-1$ bound and a union over starts. Consequently for fixed $t>1$, with probability tending to one at most one component has size greater than $C_t\log n$ for a sufficiently large constant $C_t$. Indeed for the first range sum the exponential size bounds over sizes at least $C_t\log n$ up to $x_* n$ and over roots, and use the remaining-graph bound for sizes above that cutoff. For $t\ge2$ apply the bounds up to $n/2$. Moreover the expected fraction of vertices outside a largest component in components of size $>K$ tends to zero in the successive limits $n\to\infty$, $K\to\infty$, by the same bounds (on a possible second component larger than $x_*n$ use the preceding probability estimate).

At $t\le1+\delta$, the exploration is dominated by a branching process with independent Poisson offspring of mean $\lambda=1+\delta$, since the edge indicators can be bounded by Poisson counts of mean $\lambda/n$ with fresh trials at each step. If $q_j$ is survival to generation $j$ then $q_0=1$ and $q_{j+1}=1-\exp(-\lambda q_j)$. The inequality $1/(1-e^{-x})\ge 1/x+1/2$ for $x>0$ follows by differentiating $(2+x)e^{-x}-(2-x)$ twice. Iteration gives $q_h\le 2e/h$ at $h=\lfloor1/\delta\rfloor$ since $\lambda^h\le e$. The expected total through that generation is at most $e(h+1)$. Hence the probability of reaching size $k$ is at most $2e/h+e(h+1)/k$ by splitting according to survival. This proves the preceding fraction assertion also for fixed $t\le1$, using $\delta=k^{-1/4}$ at large $k$.

### 2.2. Uniform summability

Count mergers with smaller size in $[k,2k)$, where $k$ is a sufficiently large power of two. Charge one to every vertex of the smaller component, choosing one side in a tie. Each vertex is charged at most once at this scale, since its component at least doubles. Before time $1+\delta$, $\delta=k^{-1/4}$, the expected charge per vertex averaged over vertices is $O(k^{-1/4})$ by the preceding survival estimate.

At a deterministic time consider a root in a component of size $j\in[k,2k)$ with another component of size at least $j$. For $1+\delta\le t\le10$ the probability of this event is at most $C(k/\delta)e^{-c\delta^2 k}$. Indeed sum the bounds for $j\le x_*n$ in the first range, or for $j\le n/2$ in the second. For the remaining possibility in the first range use the remaining-graph bound and $n<2k/x_*\le 4k/\delta$. At $t\ge10$ use $C e^{-tk/6}$ from (7).

The instantaneous merger rate of this component with all others is at most $j(n-j)/n\le 2k$. This follows by conditioning on the graph so far, since residual exponential clocks are independent and have rate $1/n$. Equivalently one may integrate the density $e^{-t/n}/n$ of each prospective edge against the graph with that edge absent, cancelling the probability $e^{-t/n}$ of absence. The expected late charge per vertex is therefore at most $2k$ times the integral of the last two bounds, which is $O(k^{-1/4})$. Summing over dyadic scales proves (5).

### 2.3. Size of the largest component

Write $\rho(t)=0$ for $t\le1$. For $t>1$ let $\rho(t)$ be the positive solution of $1-\rho=\exp(-t\rho)$. At fixed $t$ the largest component divided by $n$ tends in probability to $\rho(t)$ and the second largest divided by $n$ tends to zero. To prove this, stop a root exploration on exhausting its queue or reaching a fixed $K$ discovered vertices. It can stop within a batch of trials, revealing at most $K$ vertices. The batch sizes, capped at the remaining target, converge to capped independent Poisson variables of mean $t$, by the binomial formula with $n-O(K)$ trials and at most $K$ successive batches. Thus the probability of reaching $K$ converges to the corresponding branching probability. For a second independent uniform root, the chance of starting among the exposed vertices is at most $K/n$. Off these vertices the remaining graph is fresh. Before discovering $K$ vertices the second search has chance at most $K^2t/n$ of hitting the exposed set by untested edges, and all earlier tests to undiscovered vertices were failures. This proves convergence of the second moment of the fraction reaching $K$ to the square of its limiting mean.

As $K$ increases, the limiting probability decreases to survival forever, since every generation is finite. The extinction probabilities by generation iterate $u\mapsto e^{t(u-1)}$ from zero, giving its smallest fixed point, $1-\rho(t)$. Strict convexity for $t>0$ and the slope at one give the asserted alternatives. Equivalently $t=-\log(1-\rho)/\rho$ increases continuously from one to infinity on $0<\rho<1$. Subtracting the mass outside the largest component from §2.1, and allowing an error $K/n$ if the largest has size below $K$, proves the claims.

We also use a uniform edge permutation. If $2j/n\to t$ finite, the graph of the first $j$ edges has the same limiting largest and second-largest fractions. Couple it by the labels between the graphs at times $t-\varepsilon$ (or zero) and $t+\varepsilon$. The numbers of edges there have means $n(t\pm\varepsilon)/2+O(1)$ for positive times and variance $O(n)$, so the inclusions hold with probability tending to one. The largest fraction follows by monotonicity and continuity. If $\rho(t)>0$, the earlier large component lies in the later largest one with high probability. Any competing component at step $j$ must either lie elsewhere or use only the difference in sizes within the later largest, for small enough $\varepsilon$. Letting $\varepsilon$ decrease proves the second claim. When $\rho(t)=0$ the first claim suffices.

## 3. The cost of leaving the minimum tree

### 3.1. Exact factorization

For a connected network with positive edge weights, including possible parallel edges, write $L$ for its Laplacian, the sum of $w_e b_e b_e^\top$ where $b_e$ is a difference of coordinate vectors for the ends. A principal cofactor is the total weight of spanning trees with product weights. Indeed, delete the grounding row in the incidence matrix with columns $\sqrt{w_e}b_e$ and take the determinant of its product with its transpose. Expanding multilinearly gives a sum of squared maximal minors (repeated columns vanish and the permutations of each column set give the other determinant). Cycles give dependent columns. A tree gives unweighted determinant of absolute value one by successively expanding at a nongrounded leaf. A forest on $n$ vertices with $n-1$ edges is connected, since each accepted forest edge reduces the component count by one. This proves the formula. The product of the $n-1$ positive eigenvalues is $n$ times that cofactor, by computing the linear coefficient of $\det(L+x\,\mathrm{Id})$ in two ways. At unit weights on $K_n$ these eigenvalues are all $n$, giving the claimed $N$.

Put
$$
F=\log Z(\beta)+\beta H(T_*)=-\log B_n
$$
where the last equality uses §5.1. Retain the edges of $T_*$ successively in Kruskal order. Conditional on retaining the earlier edges, the Gibbs tree on contracting them has the product-weight law, since every spanning tree of the contraction lifts uniquely with the fixed edges reinstated. Keep parallel edges distinguished and drop loops.

At the next merger $f$ of components $A,B$ of sizes $a\le b$, divide all conductances by $w_f$ and set $p=U_f$. Each other edge between current components has normalized weight $x_e=\exp(-\beta(U_e-p))$. Write $P_f$ for the other edges directly joining $A$ to $B$. Delete all direct edges between $A$ and $B$, and let $R_f$ denote the effective conductance in the remaining network, defined as the current out of $A$ at voltage one there, zero at $B$, and zero net current elsewhere. It is zero if only two components remain.

Ground $B$ in the full network. The interior matrix on the other nodes apart from $A,B$ is positive definite when nonempty, since its quadratic form sums squared voltage differences with both boundary values zero. Eliminate these interior rows and columns, leaving their determinant times the scalar
$1+\sum_{e\in P_f}x_e+R_f$.
Indeed solving the interior voltage equations is exactly the elimination with value one at $A$. The interior determinant does not depend on the direct edges, so the fraction of tree weight containing $f$ is the reciprocal of this scalar, by the cofactor formula. Multiplying conditional probabilities gives

$$
F=\sum_{f\in T_*}\log\left(1+\sum_{e\in P_f}x_e+R_f\right).
\tag{8}
$$

Let $W(C,D)$ denote total normalized weight between components after deleting all edges between $A$ and $B$. Let $W_C$ be the total at $C$ in this reduced network. Interior voltages lie in $[0,1]$ since they are weighted averages of their neighbors' voltages. Conservation and the bounds at the two terminals imply

$$
R_f\le\min(W_A,W_B),\qquad
R_f\le\sum_{C\ne A,B}\min\{W(A,C),\, W_C-W(A,C)\}.
\tag{9}
$$

Indeed the current into $C$ from $A$ must leave it along the remaining edges, whose total conductance is the second bound on this individual current.

### 3.2. Direct alternatives and error estimate

For an edge $e\notin T_*$ let $m_e$ be the maximum label on the tree path joining its endpoints. Then $e$ belongs to exactly the group $P_f$ where $U_f=m_e$, since that merger first connects its endpoints. Its gap is $g_e=U_e-m_e>0$. Ignoring all indirect alternatives in (8) gives

$$
F_0=\sum_f \log\left(1+\sum_{e\in P_f}e^{-\beta g_e}\right).
$$

In each group consisting of $f$ and $P_f$ choose one edge. The result is a tree since, in merger order, every choice gives the same partition after each step. Its excess cost is the sum of the chosen gaps, taking zero for $f$. Thus $e^{F_0}$ is the total weight of these distinct trees relative to $T_*$. Allowing unrestricted subsets of the unused edges as a formal comparison gives relative weight $e^D$ with

$$
D=\sum_{e\notin T_*}\log(1+e^{-\beta g_e}).
$$

**Lemma 1.** If $\beta/n\to\infty$, then
$$
0\le F-F_0,\quad 0\le D-F_0,\qquad
(F-F_0)+(D-F_0)=o_p(n^2/\beta). \tag{10}
$$

**Proof.** Stop counting terms after $p=1/2$. By (7) at $t=n\log 2$ the probability of disconnection there is at most $Cn e^{-t/6}$, since disconnection entails a component of size at most $n/2$. Thus it suffices to prove the stated error in mean for the truncated sums, including only groups with merger label at most $1/2$.

At a merger condition on the edge history through $p$, recording the labels read so far and the identities of those edges, without revealing future labels. The unread labels are independent uniform on $[p,1]$. This follows from the joint constant density, since the only constraints on those coordinates are the individual lower bounds. It applies at the random merger by splitting according to the rank and identities of the prefix. Every edge between components except $f$ was unread. In particular

$$
\mathbb E[x_e^\alpha\mid\text{history}]\le \frac{2}{\alpha\beta}\qquad(\alpha>0).
\tag{11}
$$

For nonnegative $x_i$ the difference $\sum\log(1+x_i)-\log(1+\sum x_i)$ lies between zero and $\sum_{i<j}x_ix_j$. Adding one item when the current sum is $u$ increases the difference by $\log(1+ux_i/(1+u+x_i))$. Also $\log(1+y)\le y$. Hence in a group with $a\le K$, the conditional expected difference for $D-F_0$ is at most $2(Kn)^2/\beta^2$ by independence. The sum over at most $n-1$ groups is $o(n^2/\beta)$ for fixed $K$. For $a>K$ bound the difference by $\sum x_i$, of conditional mean at most $2an/\beta$. Its total normalized contribution vanishes by (5). All sums of conditional bounds here can be taken by indexing the at most $n-1$ successive mergers, with the cutoff measurable at each.

By (8), $F-F_0\le\sum_f R_f$. Again $a>K$ is handled by (5), (9) and (11). Fix $K$ and take $K'\ge K$. When $a\le K$ and $b\le K'$, the two terminal weight sums are independent after removing direct edges. Use $\min(u,v)\le\sqrt{uv}$ and $\sqrt{\sum x_i}\le\sum\sqrt{x_i}$. Then (11) gives conditional mean at most $16KK'n^2/\beta^2$ for $R_f$. When $b>K'$, apply the same argument to the two disjoint sums for each $C$ in the second bound of (9). Components $C$ of size $j\le K'$ contribute in conditional mean at most $16K j^2 n/\beta^2$ each. As $\sum j^2\le K'n$ over these components, all the bounds so far with fixed cutoffs sum to $o(n^2/\beta)$ apart from the large-$a$ tail.

For the remaining components write $r_f$ for the fraction of all vertices in components other than $A,B$ of size $>K'$. Bounding their currents by their direct conductances from $A$ costs in conditional mean at most $2Kn r_f/\beta$. We claim

$$
\lim_{K'\to\infty}\limsup_n\frac1n
\mathbb E\sum_{f:\,a\le K,\ b>K'}r_f=0. \tag{12}
$$

To see this use the exponential clocks from §2. At fixed time let $u$ be the fraction of vertices in components of size $>K'$ outside one designated largest component. For a proposed pair of components $A,B$ in the sum, if $B$ is that largest one, then $r_f\le u$. Otherwise an endpoint of the proposed edge belongs to the fraction $u$. The total instantaneous expected contribution per vertex given the graph is at most $2u$, since each missing pair has rate $1/n$ and the sum is divided by $n$. This integrand tends to zero in expectation in the successive limits by §2.1. For $t\ge10$ it is dominated in expectation by $C e^{-t/6}$ from (7), since each vertex outside the largest lies in a component of size at most $n/2$. More explicitly, for any fixed lower cutoff $K_0$ the integrand for all $K'\ge K_0$ is bounded by twice the analogous fraction for $K_0$. On a finite time interval one can take the upper limit in $n$ under the integral as an upper bound by integrating the decreasing suprema over $n\ge m$ and letting $m$ grow. Now let $K_0$ grow and use the integrable tail. This proves (12). Letting $K'$ grow at fixed $K$, then $K$ grow, proves the truncated mean bound. Markov's inequality completes the proof. $\square$

## 4. The minimum, its competitors and the cold ranks

For a given tree with its labels fixed, it is the minimum tree if and only if each unused label exceeds its path maximum (up to null ties). Necessity follows by exchanging with that maximum. For sufficiency, when an unused edge is read its endpoints are already connected by earlier edges, so Kruskal never accepts it. Conditioning on these individual inequalities leaves the gaps $g_e$ independently uniform on $[0,1-m_e]$, as in [1, Lemma 3.2]. This conditioning on the final tree is different from the prefix conditioning in (11). By (7) with $t=18\log n$, all $m_e\le18\log n/n$ with probability tending to one.

### 4.1. Poisson limits and the full set of low costs

For clarity, a homogeneous Poisson process of rate $r$ has independent counts on disjoint bounded intervals with Poisson means $r$ times length. It can be constructed by taking such counts independently on successive unit intervals and sampling that many independent uniform locations in each. Splitting an interval gives the claimed independent counts by multiplying the multinomial probabilities by the Poisson probabilities. This calculation also gives independent uniform locations conditional on the count on any bounded interval.

On $[0,L]$, for fixed $L>0$, the points $n^2g_e$ converge to $\Pi_{1/2}$. In fact, conditional on $T_*$ and its edge labels on the high probability event just established, the inclusion probabilities are $L/(n^2(1-m_e))$, uniformly $(1+o(1))L/n^2$. There are $M-n+1$ independent trials. For independent Bernoulli trials of probabilities $p_i$, the law of their sum differs from Poisson of mean $\sum p_i$ by at most $C\sum p_i^2$ in total variation. Indeed compare each with Poisson of mean $p_i$ at zero, one and the remaining tail, coupling their common masses identically and using a union bound. The sum of independent Poisson counts is Poisson by the binomial expansion. Here the error vanishes, the mean tends to $L/2$, and the selected locations given their identities are independent uniform points. Thus one may couple these finite lists to coincide with probability tending to one.

If $\beta/n^2\to a\in(0,\infty)$, the conditional expected contribution to $D$ from $n^2g_e>L$ on the same event is at most
$$
\frac{2M}{\beta}e^{-\beta L/n^2}.
$$
The limiting tail has expectation at most $\int_L^\infty e^{-ax}\,dx/2$, by the construction of the process. The two tail estimates and the bounded-interval coupling give
$$
D\ \Rightarrow\ \sum_{x\in\Pi_{1/2}}\log(1+e^{-ax}).
$$
For example a bounded Lipschitz test changes by at most its Lipschitz constant times the expected discarded tail on the good event, plus twice its bound times the failure probability. By (10) the same holds for $F$, giving the $B_n$ distributional assertion in this window.

At $\beta=n^2$ the differences $e^F-e^{F_0}$ and $e^D-e^{F_0}$ tend to zero in probability, since the three logarithms are bounded in probability and their differences vanish. Each omitted tree or omitted subset with scaled gap at most $L$ would contribute at least $e^{-L}$ to one of those differences. Thus with probability tending to one the full list of scaled tree excesses up to $L$ agrees exactly with the list of subset sums up to $L$ from the unused-edge gaps. The event concerns costs alone. Together with the point coupling this proves the first assertion of Theorem 3. In the limit only finitely many points can contribute below any finite level. Subset sums are distinct almost surely by conditioning on one uniform location in a symmetric difference and then taking a countable union. There are infinitely many points since the probability that all unit intervals after any fixed integer are empty is zero.

For general $\beta/n^2\to a>0$ finite, all the unnormalized tree weights beyond the cutoff have total at most
$$
e^F-e^{F_0} + e^{-\beta L/(2n^2)} e^{D(\beta/2)} .
$$
Here $D(\beta/2)$ uses the same gaps and the halved inverse temperature. The first term vanishes in probability, and the second vanishes in the successive limits since $D(\beta/2)$ is bounded in probability. The limiting subset weights have the analogous bound by expanding the convergent product with exponent $a/2$. On bounded intervals the coupled weights converge coordinatewise with finite list lengths. Truncating on both sides and then sending $L$ to infinity proves convergence for the sum norm by bounded Lipschitz tests. Indeed, if the discarded norm is $R$, then the change in the expectation of a test $g$ is at most $\operatorname{Lip}(g)\eta+2\|g\|_\infty\Pr(R>\eta)$ for every $\eta>0$. Division by the sum is continuous for these lists since they all include one. This proves Theorem 3.

For fixed $k$, the limiting sum of the top $k$ normalized weights has no atom at $q\in(0,1)$. Restrict first to $D_k<L$ with $L$ a positive integer. The numerator is then determined by the points up to $L$. In the denominator condition on the first occupied unit interval beyond $L$, its count and every location except one independently indexed point there. The remaining point is uniform and the product is strictly monotone in its location. Taking a union over $L$ proves the assertion. Thus passage to the probabilities of $k_q\le k$ in the limit is valid, by continuous upper and lower approximations to the indicator away from $q$. The limiting list has total normalized mass one so its crossing rank is finite. This proves (4).

For either rate in (1), conditioning on the number of points in $[0,L]$ gives the mean of the finite product as
$$
\exp\left(-r\int_0^L \frac{dx}{1+e^{cx}}\right).
$$
The logarithmic sum converges almost surely by its finite expected absolute value. The integral tends to $(\log 2)/c$ by substituting $e^{-cx}$, proving the means in (1) whenever the indicated distributional convergence holds, since the variables are bounded. The minimum-tree probability $B_n$ is nondecreasing in $\beta$ because its reciprocal is the sum of the relative weights. Comparing with fixed positive multiples of $n^2$ and then sending the multiple to zero or infinity proves the two endpoint claims for $B_n$ in mean and probability. This proves the final regime of Theorem 2 as well.

### 4.2. Information and growing ranks

Suppose an item is drawn from a random finite probability list and let $J$ be minus the log of its conditional probability. If $(J-c_n)/l_n\to0$ in joint probability with deterministic $l_n\to\infty$, then
$$
\log k_q=c_n+o_p(l_n) \tag{13}
$$
for the list ranked by decreasing probability. Indeed for fixed $\varepsilon>0$ the conditional mass outside $|J-c_n|\le\varepsilon l_n$ tends to zero in probability, by taking expectations. The typical items number at most $e^{c_n+\varepsilon l_n}$ with total mass eventually exceeding $q$ with high probability. Any $\lfloor e^{c_n-2\varepsilon l_n}\rfloor$ items have typical mass at most $e^{-\varepsilon l_n}$. These two bounds imply (13).

When $n\ll\beta\ll n^2$ put $l_n=M/\beta\to\infty$. Conditional gap independence and the uniform bound on $m_e$ above give
$$
\mathbb E[D\mid T_*,(U_f)_{f\in T_*}]
=\sum_{e\notin T_*}\frac{\int_0^{\beta(1-m_e)}\log(1+e^{-x})\,dx}
{\beta(1-m_e)}
=(I+o(1))l_n
$$
on that event, with conditional variance at most $\log 2$ times the mean. Thus $F/l_n\to I$ in probability by (10). The integral for $I$ equals $\sum_{j\ge1}(-1)^{j+1}/j^2$ by the logarithm series (absolute integrals sum to a finite value). To evaluate it, for $0<r<1$ the sum $\sum_{j\ge1}(-1)^{j+1}r^j\sin(jt)/j$ is the argument of $1+re^{it}$, by the same power series. On $0<t<\pi$ it tends to $t/2$ and is bounded by $\pi/2$. Integrating from zero to $\pi$ and passing to the limit gives twice the odd reciprocal-square sum equal to $\pi^2/4$. The even sum is one fourth the total, hence the alternating sum is $\pi^2/12$.

For a Gibbs draw let $Y=\beta(H(T)-H(T_*))$. Conditionally on the environment,
$$
\log\mathbb E_\beta e^{uY}=F((1-u)\beta)-F(\beta).
$$
For each fixed $|u|<1$ this divided by $l_n$ tends in probability to $I/(1-u)-I$, whose derivative at zero is $I$. It follows that $Y/l_n\to I$ in joint probability. Explicitly, to bound the upper tail at $I+\varepsilon$, choose $u>0$ so small that the limiting expression is less than $u(I+\varepsilon/2)$. With high probability the conditional exponential bound on that tail is at most $\exp(-u\varepsilon l_n/4)$. A small negative $u$ gives the lower tail by reversing the comparison before multiplying by $u$. This argument also applies below whenever a centered conditional log moment generating function divided by $l_n$ has a differentiable limiting function at zero. Now $J=F+Y$ and $2M/n^2\to1$, proving (3) by (13).

## 5. Identifying possible errors in discovery order

### 5.1. The walk and its tree

We include the weighted first-entrance law to justify comparison with $B_n$ for every fixed start. Write $d_x=\sum_y w_{xy}$. Consider states consisting of a tree oriented toward a current root $x$. Move to $y$ with probability $w_{xy}/d_x$, add the arrow $x\to y$ and erase the former outgoing arrow of $y$. This gives a tree toward $y$, since the cycle created by the new arrow contains that erased arrow.

Mass proportional to $d_x\prod_{e\in T}w_e$ is stationary. For a target tree toward $y$ the preceding root $x$ must be a child of $y$. Remove $x\to y$ and add $y\to z$ for any $z$ in the detached subtree at $x$. These are exactly its predecessors, and after multiplying by the transition probability each contributes the target tree product times $w_{yz}$ with the same normalization. The subtrees partition all vertices except $y$, giving the required factor $d_y$.

Start this chain in that law. The root walk alone is stationary and reversible since $d_x(w_{xy}/d_x)=w_{xy}$. Conditional on its last vertex being the prescribed start, its reversal for any finite duration is the usual walk from that start, by multiplying transition probabilities. If the trajectory covers the graph, the final arrows away from nonroot vertices record the last departures, hence the first entrances in reverse. For fixed labels and fixed $n\ge2$ the reversed walk covers with probability tending to one as duration tends to infinity, since from each vertex a prescribed tour visiting all vertices has positive probability, with a uniform positive minimum over the finitely many starts. The conditional terminal tree has product law at every duration. Passing to the limit proves the claim. The case $n=1$ has a single empty tree and no moves.

### 5.2. Active adjacent ranks

Let $e_1,\ldots,e_M$ denote the edges in increasing order of label, with $u_j=U_{e_j}$, and let $G_i$ contain the first $i$ edges. The permutation is uniform and independent of the ordered labels by symmetry of the joint density. Fix the start. Kúsz [1, §3.1, (8)] compares each chosen label to the next one in the global order. We need to distinguish when that next label really competes. Call $j<M$ **active** if Prim chooses $e_j$ and at that step $e_{j+1}$ also crosses the boundary of the visited set. Denote the set of such $j$ by $\mathcal J$.

Two features of Prim will be useful. Component intervals in Prim order occur in the work of Broutin and Marckert [8, 9]. The path comparison below is closely related to [1, Lemma 2.11]. We give the argument directly in terms of label ranks so it also covers equal conductances when $\beta=0$. At any fixed threshold, a component of edges below the threshold, once entered, is completely explored before another component is entered. Indeed while it is unfinished, an internal boundary edge is available and every intercomponent edge is more expensive. This argument inducts over the successive components. In particular the traversal inside each component uses only its internal edges until completion.

Just before Prim chooses $f=e_j$, the visited set $W$ is a union of whole components of $G_{j-1}$, and the latest vertex lies in the last one explored, say $S$. The visited endpoint of $f$ lies in $S$. Otherwise $f$ was available at the move entering $S$, which used a rank larger than $j$ and so could not have been chosen. If $j$ is active, the visited endpoint of $g=e_{j+1}$ lies there as well. Otherwise $g$ was available at that move, which used neither $f$ nor $g$ and had rank at least $j$, again impossible. Thus both endpoints on the visited side are connected to the latest vertex inside $W$ by edges of rank strictly less than $j$.

### 5.3. Counting the active ranks

**Lemma 2.** In probability,
$$
|\mathcal J|/n\ \longrightarrow\ 1/9. \tag{14}
$$
The same holds if one retains only active pairs whose visited endpoints are connected in $G_{\max(0,j-1-l)}$, with $l=\lceil(\log n)^2\rceil$.

**Proof.** Let $C_j$ be a largest component of $G_{j-1}$, resolving ties by the least vertex. Let $X_j$ indicate that both $e_j,e_{j+1}$ have precisely one endpoint in $C_j$. Given the first $j-1$ edges, the next two are a uniform ordered pair without replacement. All $d_j=|C_j|(n-|C_j|)$ edges of its cut are still available, so
$$
p_j=\mathbb E[X_j\mid G_{j-1}\text{ and its order}]
=\frac{d_j(d_j-1)}{(M-j+1)(M-j)}.
$$
For any deterministic sequence $2j/n\to t$ finite, $p_j$ converges in mean absolute difference to $4\rho(t)^2(1-\rho(t))^2$ by §2.3 and boundedness.

We show that for the same sequence the two indicators in the lemma each agree with $X_j$ with probability tending to one. The chance that both ranks touch a common component other than $C_j$ is at most $C\sum_{S\ne C_j}|S|^2/n^2$, conditionally on the prefix, because at most $n|S|$ edges touch $S$ and $M-j$ is of order $n^2$. The bound tends to zero in mean by the second-largest assertion. By §5.2 this controls active pairs with $X_j=0$. If $\rho(t)=0$ this suffices for both comparisons.

Suppose $\rho(t)>0$. We must account for the possibility of visiting vertices outside $C_j$ before entering it. From the given prefix generate an independent uniform ordering of all remaining edges as a preliminary continuation. Run Prim until the first entrance into $C_j$. The number of vertices visited strictly before that entrance is $o_p(n)$. Indeed Prim treats the prefix components as units. At each step between units, conditional on the identities and labels of the prefix and the earlier choices between units, the next target vertex is uniform over all remaining vertices. To see this, give the remaining edges independent continuous uniform priorities. Every earlier choice imposed comparisons with every then-available edge. Permuting the targets among still unvisited vertices on the edges from any one visited vertex preserves these inequalities, since those edges all became available together. The internal exploration of a visited component uses only prefix edges. Thus every remaining target vertex has equal probability. As long as $|C_j|/n\ge \rho(t)/2$, the number of units before hitting it has a geometric upper tail with success parameter $\rho(t)/2$, also allowing a start inside it. All other units are $o_p(n)$ in maximum size.

Now independently of this preliminary continuation, draw a uniform ordered pair of distinct nonprefix edges and move them to the front of that continuation in the drawn order, keeping the rest in relative order. This produces exactly the required conditional permutation. The chance that either moved edge touches any vertex visited strictly before entry in the preliminary run is $o(1)$, by the preceding size bound and the count $n$ of possible incident edges per vertex as an upper bound. If neither does, all choices through entrance are unchanged, since at each earlier step both moved edges had both endpoints unvisited. The traversal of $C_j$ is then completed using its prefix edges. When $X_j=1$, both moved edges are now on the boundary and the first must be chosen. This proves the reverse comparison, including the direction of both crossings.

For the extra restriction, a largest component of $G_{\max(0,j-1-l)}$ lies in $C_j$ with probability tending to one and the size difference is $o_p(n)$ by §2.3 at both indices, since $l=o(n)$ and the limit is positive. The two uniform nonprefix edges miss this difference with probability tending to one. Hence the two visited endpoints are connected already in this earlier graph.

For fixed $T>0$ the discrepancies summed over $1\le j\le Tn/2$ are $o_p(n)$, by taking expectations. The error probabilities tend uniformly to zero there, since any contrary sequence admits a subsequence with $2j/n$ convergent. The same compactness argument using continuity of $\rho$ applies to the mean absolute errors of $p_j$. The centered variables $X_j-p_j$ are bounded by one and have zero cross moments at index distances at least two, by conditioning on the later prefix. Thus their sum over this range divided by $n$ tends to zero in mean square. The resulting limit for either count divided by $n$ is
$$
2\int_0^T \rho(t)^2(1-\rho(t))^2\,dt .
$$
Every active rank beyond the cutoff is a Kruskal acceptance, since Prim gives the same final tree. Their number is bounded by the number of components remaining at the cutoff minus one, at most $n$ minus the largest size. Dividing by $n$ and taking $T\to\infty$ makes this negligible. Finally $x=\rho(t)$ on $t>1$ gives $t=-\log(1-x)/x$ and
$$
\int_1^\infty \rho(t)^2(1-\rho(t))^2\,dt
=\int_0^1 \big[x(1-x)+(1-x)^2\log(1-x)\big]\,dx
=\frac16-\frac19=\frac1{18}.
$$
The logarithmic integral follows by parts. This proves (14). $\square$

## 6. The discovery probability

### 6.1. Current at a discovery step

Given agreement to a particular step, start the walk at the latest discovered vertex $v$ in the Prim prefix $W$. Future transitions have the original law, by conditioning on every possible past trajectory up to that discovery. Ground all vertices outside $W$ and inject unit current at $v$. Write $V(x)$ for the resulting voltage, zero outside. This is the expected number of visits to $x\in W$ before exit divided by $d_x$, because the visit counts satisfy the incoming transition equations, giving
$$
\sum_y w_{xy}(V(x)-V(y))=\mathbf 1_{\{x=v\}}\qquad(x\in W).
$$
Expected visits are finite by a positive minimum exit probability on the finite set. The grounded matrix is positive definite by its edge energy expression. The probability of exiting along a particular boundary edge $xy$ from $x$ is $w_{xy}V(x)$ by counting traversals. The maximum voltage is at $v$ by the averaging equations, and every edge carries current of absolute value at most one. For the latter assertion put a level strictly between its unequal endpoint voltages and sum the equations on vertices above it. The outward currents are nonnegative and sum to one. In particular a path of resistances $1/w_e$ bounds the absolute voltage difference between its endpoints by their sum.

If the next desired edge is $f=e_j$ with visited endpoint $x$, then $w_f V(x)\le1$. By §5.2 the path from $v$ to $x$ can use fewer than $n$ edges of conductance at least $w_f$, so $V(v)\le(n+1)/w_f$. The conditional success probability at this step is $w_f V(x)$. Multiplying these probabilities over steps gives $A_n$.

### 6.2. The product approximation

Assume first $\beta\ge b_0 n^3$ for fixed $b_0>0$. Put $h=10\log n/(b_0 n^3)$ and $p_*=18\log n/n$. With probability tending to one all Prim labels are at most $p_*$ by (7). Also with probability tending to one there are no three distinct labels in $[0,p_*+h]$ of range at most $2h$. The expected number of such triples is at most $C M^3(p_*+h)h^2=o(1)$ by integrating over their minimum. On these events, at a step with label $u_j$, all boundary competitors at distance greater than $h$ above it have total exit probability at most $M(n+1)e^{-\beta h}$.

If there is a boundary competitor within $h$, it must be the next global rank and unique, by the triple exclusion. For this active pair, all earlier ranks have labels below $u_j-h$, by the same exclusion. The two paths in §5.2 therefore give
$$
w_f|V(x)-V(y)|\le 2n e^{-\beta h},
$$
where $y$ is the visited endpoint of the competing edge. Since the two exit probabilities sum to one up to the preceding error bound, the desired probability differs from $(1+e^{-\beta(u_{j+1}-u_j)})^{-1}$ by at most $(M(n+1)+2n)e^{-\beta h}$. If no competitor is within $h$, the probability differs from one by at most $M(n+1)e^{-\beta h}$. Including even the active pairs with larger gaps in the product costs at most another $n e^{-\beta h}$. A telescoping comparison of products of numbers in $[0,1]$ now gives
$$
A_n-\prod_{j\in\mathcal J}(1+e^{-\beta(u_{j+1}-u_j)})^{-1}
\ \longrightarrow\ 0 \quad\text{in probability}. \tag{15}
$$

Let $E_0,\ldots,E_M$ be independent mean-one exponentials, independent of the permutation, with sum $S$. The $M+1$ uniform spacings, including both ends, have the distribution of $(E_i/S)_{i=0}^M$, with $E_j$ corresponding to the spacing after rank $j$. Indeed the ordered labels have constant density $M!$ on their simplex, and taking successive differences has unit Jacobian. The exponential change of variables to sum and proportions has Jacobian $S^M$, giving the same constant after integrating $S^M e^{-S}$ by parts. Also $S/M\to1$ in probability by the variance bound.

For any selection of ranks made from the permutation alone with size divided by $n$ tending in probability to $1/9$, the points $(n^3/M)E_j$ on these ranks converge on bounded intervals to $\Pi_{1/18}$. Conditional on the permutation the probability of falling below $L$ is $1-\exp(-LM/n^3)$ and the conditional density there approaches the uniform density in integral absolute difference. The Bernoulli coupling of §4.1 and the convergence in probability of the conditional mean count to $L/18$ prove the assertion (couple each of the bounded-in-probability many locations by the common part of its densities). Replacing $M$ by $S$ multiplies every location by a factor tending to one, regardless of dependence. Work first on $[0,2L]$ and exclude a shrinking neighborhood of $L$, which has arbitrarily small limiting probability of containing any point. This proves convergence of the ordered finite lists for the actual scaled gaps $n^3(u_{j+1}-u_j)$.

For $\mathcal J$ and its restricted version in Lemma 2 there are at most $n$ selected ranks. On $S/M\in[1/2,2]$ the logarithmic tail in (15) beyond scaled location $L$ is bounded by the sum over $(n^3/M)E_j>L/2$ of $\exp(-b_0(n^3/M)E_j/2)$. Its expectation is at most
$$
n\frac M{n^3}\int_{L/2}^\infty e^{-b_0 x/2}\,dx.
$$
This tends to zero as $L$ grows, uniformly in $n$. The Poisson limit has the analogous tail bound. The product approximation and finite-list convergence prove the $A_n$ law for $0<b<\infty$. If $\beta/n^3\to\infty$, the same estimate with $L=0$ and $b_0$ in the integrand replaced by $\beta/n^3$ proves convergence to one.

### 6.3. Below the discovery window

There is no need to assume monotonicity of ordered agreement. If $\beta/n^2\to0$, then $A_n\le B_n$ suffices. Otherwise it remains by subsequence extraction to handle $\beta\ge c_0 n^2$ with $c_0>0$ fixed and $\beta/n^3\to0$.

Use the restricted ranks of Lemma 2. With probability tending to one every sum of $l$ consecutive $E_i$ is at least $l/2$, since the lower-tail probability for each is at most $(e^{1/2}/2)^l$ by the exponential moment at $-1$ and there are at most $M+1$ sums. Also $S\le 2M$ with high probability. For a restricted pair the visited endpoints lie in a component of the earlier graph contained in $W$, since $W$ is a union of $G_{j-1}$ components. If the earlier graph has no edges the endpoints coincide. Otherwise each resistance on the connecting path is at most $w_f^{-1}\exp(-\beta l/(4M))$. Thus $w_f|V(x)-V(y)|=o(1)$ uniformly, even though there might be other competitors. Since the two exit probabilities sum to at most one, the desired probability at each such pair of scaled spacing at most $L$ is at most
$$
\frac{1+o(1)}{1+e^{-\beta L/n^3}}=\frac12+o(1)
$$
for fixed $L$. Distinct ranks correspond to distinct steps. Their number converges to a Poisson count of mean $L/18$ by Lemma 2 and §6.2. Given any fixed integer $k$, the limiting probability of fewer than $k$ such steps tends to zero with $L$ by the Poisson formula. On the complementary event $A_n\le(1/2+o(1))^k$. Sending $k$ to infinity proves $A_n\to0$ in probability and completes Theorem 1. $\square$

## 7. Ranks when $\beta$ is proportional to $n$

Set $X_e=nU_e$ and use conductances $e^{-sX_e}$ with $s$ in any compact subinterval $[s_0,S_0]$ of $(0,\infty)$. We construct a deterministic function $f(s)$ satisfying
$$
f_n(s)=n^{-1}\log Z(ns)\ \longrightarrow\ f(s)
\quad\text{in mean absolute difference}. \tag{16}
$$

### 7.1. Small eigenvalues

Let $N_L(x)$ count eigenvalues in $(0,x]$ of the weighted Laplacian $L$. Write $c_a$ for the number of components of the graph of edges with $X_e\le a$, $0\le a\le n$. By (7) and $-n\log(1-a/n)\ge a$ for $a<n$,
$$
n^{-1}\mathbb E(c_a-1)\le C e^{-a/6},
$$
enlarging $C$ for $a<10$. For $a=n$ the left side is zero. We will use the following deterministic estimate for any weights at least $w>0$ on those edges, with all other weights positive:
$$
N_L(x)\le c_a-1+C n\sqrt{x/w}. \tag{17}
$$
To prove it take a tree in each component, walk around it by traversing each edge once in each direction in depth-first order and include the starting position. In a component of size $m$ this lists $2m-1$ positions, with one position for a singleton. Partition the list into consecutive groups of $R$ positions (only the last may be shorter) and require a test vector to vanish at the first vertex of each group. Each squared value in a group is at most $R$ times the sum of squared successive differences there by Cauchy–Schwarz. Thus the total squared norm is at most $2R^2/w$ times its Laplacian energy, since every vertex appears and every tree edge occurs twice. The number of linear conditions is at most $c_a+2n/R$. Take $R=\lfloor\sqrt{w/(4x)}\rfloor$ when this is at least two. If the space of eigenvectors at eigenvalues at most $x$, including the constant, had dimension exceeding that count, it would contain a nonzero vector satisfying the conditions, a contradiction. Otherwise when $x>w/16$ a sufficiently large $C$ bounds the full dimension. This proves (17).

For $0<x<1$ take $a=\min(n,\log(1/x)/(2S_0))$ and $w=e^{-S_0a}\ge\sqrt x$. Consequently for some $0<\gamma<1$ uniformly in this temperature interval
$$
n^{-1}\mathbb E N_L(x)\le C x^\gamma .
\tag{18}
$$
For instance take $\gamma=\min(1/4,1/(12S_0))$. For $0<t<1$ set $f_{n,t}=n^{-1}\log\det(L+t\,\mathrm{Id})$. By §3.1,
$$
f_{n,t}-f_n(s)=\frac{\log(nt)}n+
\frac1n\sum_{\lambda>0}\log(1+t/\lambda),
$$
with the sum over positive eigenvalues. The expectation of the last term is at most $C't^\gamma$ by integrating $t N_L(x)/(nx(x+t))$ over positive $x$, using (18) through one and $N_L(x)\le n$ thereafter. Indeed after scaling $x=tu$ the first bound uses $\int_0^\infty u^{\gamma-1}/(1+u)\,du<\infty$.

### 7.2. A deterministic prescription for $f$

Here is a sequence of finite operations and limits specifying the function, without requiring a random infinite network. For fixed $t$ keep only edges $X_e\le R$, then delete all edges incident to vertices whose degree before this second deletion exceeded $D$ in the retained graph. Use integer $D\ge1$ and $n>R$. Denote the resulting Laplacian by $L'$. Removing any positive semidefinite sum $H$ of edge matrices changes the normalized regularized log determinant by at most $\operatorname{tr}(H)/(nt)$. This follows by integrating its derivative on adding back $uH$, $0\le u\le1$, since the inverse has norm at most $1/t$. The derivative formula follows by expanding $\det(\mathrm{Id}+vB)=1+v\operatorname{tr}B+O(v^2)$ at zero. The expected trace removed divided by $n$ is at most
$$
e^{-s_0R}/s_0+2(R+R^2)/D.
$$
The first term integrates $2e^{-s_0 x}/n$ per edge over $x>R$ and divides by $n$ after summing. The second uses $\mathbb E[d\mathbf1_{d>D}]\le\mathbb E d^2/D$ for $d$ binomial with parameters $n-1,R/n$.

The spectrum of $L'$ lies in $[0,2D]$ by $(v_i-v_j)^2\le2(v_i^2+v_j^2)$. Use the polynomials
$$
P_b(y)=\log(t+2D)-\sum_{l=1}^b\frac{1}{l}
\left(\frac{2D-y}{t+2D}\right)^l .
$$
They converge uniformly to $\log(t+y)$ there by the geometric bound on the series tail. For a polynomial, obtain the limiting normalized expected trace by linearity from the following numbers for powers $l$. For $l=0$ use one. For $l\ge1$ expand a closed walk of $l$ matrix entries. At an off-diagonal step the edge between the indices has sign minus. At a diagonal step keep the index and choose a distinct neighbor to supply one edge with sign plus. List all equality patterns of the indices and chosen neighbors meeting those conditions, counting each pattern once by naming vertices in order of first appearance. For a pattern let $v$ count vertices and $h$ distinct edges, let $m_e$ count occurrences, and let $d_i$ count distinct incident edges at vertex $i$.

Keep only patterns with $h=v-1$. Sum, with the product of the indicated signs, the quantities
$$
\prod_e\left(\int_0^R e^{-s m_e x}\,dx\right)
\prod_i\left(e^{-R}\sum_{j=0}^{D-d_i} R^j/j!\right).
\tag{19}
$$
An empty sum is zero. Indeed the graph is connected, so $h\ge v-1$. For fixed $l$ there are finitely many patterns. Each gets $n(n-1)\cdots(n-v+1)/n$ choices after normalization and each required edge yields its integral times $1/n$. Conditional on these edges, the probability of any extra edge within these $v$ vertices at cutoff $R$ is at most $v^2 R/n$. Otherwise external degrees use independent binomials with parameters $n-v,R/n$, whose probabilities through each fixed cutoff converge by the binomial formula to those in (19). These degrees are before the second deletion. This proves the rule, including the disappearance of patterns with extra cycles.

Apply this rule to $P_b$ and take successively $b\to\infty$, $D\to\infty$, $R\to\infty$ and $t\downarrow0$. The result is $f(s)$. To justify existence, for each fixed truncation the inner limit follows from the uniform polynomial error. For fixed $R,t$ the degree error tends to zero uniformly for $n>R$, so the limiting numbers are Cauchy as $D$ grows and give the large-$n$ limit without the degree cutoff. The same comparison with the first trace error removes $R$. Finally (18) gives the Cauchy comparison as $t$ decreases after $n\to\infty$. In particular the limit of the means in (16) exists.

For fixed $t$, replacing a label by an independent copy changes $f_{n,t}$ by at most $2(w_e+w'_e)/(nt)$. Its variance is bounded by the sum of the expected squared replacement differences. Indeed expose labels one by one and subtract consecutive conditional expectations. The differences are orthogonal by conditioning, and each equals the conditional expectation of the replacement difference given the exposed prefix. Squaring and averaging proves the bound. Since $\mathbb E w_e^2\le1/(2s_0 n)$, the variance is $O(1/(nt^2))$. The regularization bound now proves (16).

### 7.3. Differentiability and positivity

Write $L^{-1}$ on the subspace perpendicular to the constants, and work on this subspace in trace formulas involving that inverse. By differentiating the cofactor formula in an individual log weight, the probability of including an edge is $p_e=w_e b_e^\top L^{-1}b_e$. For the Laplacian $H$ made of edges with $X_e>u$,
$$
\sum_{X_e>u}p_e=\operatorname{tr}(L^{-1}H)
\le N_L(t)+t^{-1}\operatorname{tr}H .
$$
Indeed in an eigenbasis the contribution per eigenvalue is at most one by $H\le L$ as quadratic forms. On eigenvalues above $t$ use the second bound. With $t=e^{-s_0u/2}$, (18) and the trace integral of §7.2 imply $\mathbb E\sum_{X_e>u}p_e\le Cn e^{-cu}$ for $u>0$. Integration against $2u$ gives $\mathbb E\sum_e X_e^2p_e\le Cn$.

Differentiating twice in $s$, with primes for these derivatives, gives
$$
0\le n f_n''(s)
=\operatorname{Var}_{ns}\left(\sum_{e\in T}X_e\right)
=\sum_e X_e^2p_e-\operatorname{tr}\big((L^{-1/2}L'L^{-1/2})^2\big)
\le\sum_e X_e^2p_e .
$$
The first identity is from the finite tree sum, the second from differentiating the determinant, using $(L^{-1})'=-L^{-1}L'L^{-1}$. Thus $g_n=\mathbb E f_n$ has locally uniformly bounded second derivative, exchanging differentiation and expectation at fixed $n$ by bounded labels. For interior $s$, $g_n'(s)$ differs from a forward difference quotient of step $v>0$ by at most $Cv/2$. Passing to limits first for the quotient and then shrinking $v$ shows the derivatives are Cauchy. Their limit is locally Lipschitz by the same bound on second derivatives. Passing to the limit in the linear approximation with quadratic error proves that it is $f'$. For any $s_n\to s>0$, $f_n(s_n)\to f(s)$ in mean, since $\mathbb E|f_n'(s)|=-g_n'(s)$ is locally bounded (and $f_n$ is nonincreasing). By convexity, bounding $f_n'(s_n)$ between its two secants of fixed small step, then shrinking the step, gives $f_n'(s_n)\to f'(s)$ in mean as well. For example the positive part of the excess over $f'(s)$ is bounded by the positive part for the upper secant, and the other part by the lower one.

For a draw at $\beta=ns_n$, conditional information $J$ from (13) has mean divided by $n$ equal to $f_n(s_n)-s_n f_n'(s_n)$. Its variance after division by $n$ is $s_n^2 f_n''(s_n)/n$, with expectation tending to zero. Hence $J/n\to h(s)$ in probability. To see $h(s)>0$ it suffices to work at $s_n=s$. The probability of a given tree equals the squared volume of the columns $\sqrt{w_e}L^{-1/2}b_e$ for its edges on the constant-perpendicular subspace. Indeed the squared volume before applying $L^{-1/2}$ is $n\prod_{e\in T}w_e$ by summing the $n$ squared incidence minors, and the determinant of $L$ there is $nZ$. Orthogonalizing the columns can only reduce each successive length, so $P_{ns}(T)\le\prod_{e\in T}p_e$. Thus the conditional mean of $J$ is at least $\sum -p_e\log p_e\ge\sum p_e(1-p_e)$.

Holding all other labels fixed, $p_e(x)$ at $X_e=x$ has form $1/(1+C_e e^{sx})$ with $C_e\ge0$, by separating trees using the edge. Integration gives
$$
\mathbb E[p_e(1-p_e)]=\frac{\mathbb E[p_e(0)-p_e(n)]}{sn}.
$$
The mean of $p_e(n)$ is at most $2/n$ by monotonicity, symmetry and the tree size. At $x=0$ testing $b_e^\top L^{-1}b_e$ by a coordinate vector at an endpoint (subtract its constant part) gives $p_e(0)\ge1/(1+d)$ by Cauchy–Schwarz, where $d$ sums the other incident conductances. Since $\mathbb E d\le1/s$, a second Cauchy–Schwarz bound gives $\mathbb E p_e(0)\ge s/(1+s)$. Summing and taking limits yields $h(s)\ge 1/(2(1+s))$. This completes the proof at scale $n$ by (13).

## 8. Ranks when $\beta\ll n$

### 8.1. Approximation of the logarithm

For $u\ge0$ with $u=o(n)$ we have
$$
\log Z(u)=\log N+(n-1)\log m(u)+o_p(n).
\tag{20}
$$
Put $d=n/(1+u)$, so $d\to\infty$. We have $d\le nm(u)\le 2d$ by $e^u\ge1+u$ and $m(u)\le\min(1,1/u)$ for $u>0$. Normalize the Laplacian with weights $e^{-u U_e}$ by dividing by $nm(u)$, calling the resulting matrix $Q$. Its expectation $P$ is the projection off constants. Independence gives
$$
\mathbb E\operatorname{tr}((Q-P)^2)
=\frac{4M\,\operatorname{Var}(e^{-uU_e})}{n^2m(u)^2}\le\frac{2n}{d}.
$$
Indeed the squared matrix of each edge outer product has trace four. For the eigenvalues $\lambda$ of $Q$ off constants the average of $(\lambda-1)^2$, dividing by $n$, is therefore $O_p(1/d)$. The logarithms on $\lambda\ge1/2$ contribute $o_p(1)$ to the average absolute logarithm by $|\log\lambda|\le2|\lambda-1|$ there. On $d^{-4}\le\lambda<1/2$ the expected contribution is $O((\log d)/d)$ by the same square bound.

For $0<x\le d^{-4}$ use (17) with $a=\min(n,d\log(1/x)/2)$. The normalized weight on edges with $X_e\le a$ is at least $\sqrt x/(2d)$. Consequently
$$
\mathbb E N_Q(x)/n\le C x^{d/12}+C\sqrt d\,x^{1/4}
$$
since $c_n=1$ for the full graph, where here $c_a$ denotes the component count of §7.1. The integral of this bound against $dx/x$ up to $d^{-4}$ tends to zero. The initial contribution $4(\log d)\mathbb E N_Q(d^{-4})/n$ also vanishes by the square bound. This controls the missing logarithms by integrating each $-\log\lambda$ from its cutoff. Taking the product of eigenvalues proves (20).

For $u\to0$ we have the sharper error $O_p(|u|+u^2)$ in (20), also for real $u$ of either sign (boundedness in probability after dividing by that scale, with zero error at zero). The eigenvalues lie between $e^{-|u|}$ and $e^{|u|}$ by comparing each normalized weight to its mean. The preceding square trace has expectation $O(u^2)$ by the range of the weights. The trace $\operatorname{tr}(Q-P)$ itself is a sum of independent centered terms of variance in total $O(u^2)$ by the same edge calculation. Apply $\log\lambda=(\lambda-1)+O((\lambda-1)^2)$.

### 8.2. Information away from the central window

Write $l(u)=\log m(u)$ and $r_n=n\min(\beta^2,1)$. In the second regime of Theorem 2, $r_n\to\infty$. For each fixed $|v|<1/2$, (20) at $\beta$ and $(1-v)\beta$ has error $o_p(r_n)$, using the sharper estimate when $\beta\to0$ and otherwise extracting subsequences bounded below. With $Y=\beta H(T)+(n-1)\beta l'(\beta)$, we obtain
$$
\log\mathbb E_\beta e^{vY}
=(n-1)\big[l((1-v)\beta)-l(\beta)+v\beta l'(\beta)\big]+o_p(r_n).
$$
The bracket is at most $C v^2\min(\beta^2,1)$. In fact $l''(u)$ is the variance of $x$ under density $e^{-ux}/m(u)$ on $[0,1]$, bounded by one and, for $u>0$, by $1/u^2$ on differentiating $l(u)=\log(1-e^{-u})-\log u$. Thus small fixed $v$ of each sign give $Y=o_p(r_n)$ under the joint law by the tail argument of §4.2. Combining with (20), $J=\log Z(\beta)+\beta H(T)$ satisfies (13) with center $\log N-(n-1)d(\beta)$ and scale $r_n$. This proves (2).

### 8.3. The central window

For a uniformly selected tree let $W=(H(T)-(n-1)/2)/\sqrt{n/12}$. We show that its conditional distribution function tends to $\Phi$ in probability at each real argument, and that for $\beta\sqrt n\to z$ the Gibbs distribution function of $W$ tends to $\Phi(x+z/\sqrt{12})$ at $x$.

Under the joint law, the uniform tree cost is a sum of $n-1$ independent uniforms. Its standardized characteristic function tends to $e^{-t^2/2}$, since the centered factor is $1-t^2/(2n)+O_t(n^{-3/2})$ by Taylor expansion. For two conditionally independent uniform trees the expected overlap is $M(2/n)^2$ by symmetry. Replacing the common labels for the second tree by fresh ones changes the standardized cost in mean absolute value by at most $\sqrt{12/n}\, M(2/n)^2$. After replacement the costs are independent under the joint law, since their conditional laws given the two trees are independent and fixed. This gives joint characteristic function convergence to the product.

For completeness these characteristic function estimates give convergence on rectangles by adding independent normal noise of variance $\varepsilon^2$ per coordinate. The smoothed densities are the inverse Fourier integrals of the characteristic functions times the integrable Gaussian factor, by averaging the Fourier integral of the normal density. The latter follows in one dimension by the Gaussian integral and integration by parts giving the characteristic function derivative $-t$ times the function, then by multiplication. Bounded convergence on compact rectangles and the uniform second moment bound for the tails give convergence for the smoothed vectors. Squeeze the original rectangles between those enlarged and shrunk by $\sqrt\varepsilon$, allowing the probability that the noise exceeds $\sqrt\varepsilon$ in any coordinate, and let $\varepsilon$ decrease to zero. Normal boundary probabilities vanish. Applying the one- and two-tree conclusions to the first and second moments of the conditional distribution function proves the uniform-tree claim.

For the tilted distribution weight by $\exp(-\beta\sqrt{n/12}\, W)$. Its second moment under the joint uniform-tree law is bounded uniformly by expansion of the one-edge exponential moment at bounded multiples of $1/\sqrt n$. Truncation to $|W|\le R$ therefore costs arbitrarily little in expected absolute error as $R$ grows by Cauchy–Schwarz and the second moment bound on $W$. On a fixed compact interval approximate the weights uniformly by step functions with a breakpoint at the queried argument. Conditional numerator and denominator converge in probability to the corresponding normal integrals, the denominator strictly positive. Completing the square proves the shifted claim.

In particular the standardized cost at rank $k_q$ lies with probability tending to one between any two fixed numbers strictly bracketing $\Phi^{-1}(q)-z/\sqrt{12}$, by the strict increase of the limiting tilted distribution function. The uniform fractions up to those two costs bound $k_q/N$. Let the bracket shrink. This proves Theorem 2, including the uniform case $\beta=0$. $\square$

## Verification Scope

The proofs are analytic. No finite computation supplies an asymptotic estimate. The accompanying exact Python checks test the constants, the uniform target law at fixed prefixes and the finite trace expansion. They also compare cofactor and tree sums, validate (8)–(9) and simultaneous direct choices, check mass ranks, and compare two independent exit-probability calculations against the active-rank rule. Details and limitations are recorded in the audit. The tests include deterministic cost ties in addition to examples with distinct tree costs. The random model itself has no ties almost surely.

OpenAI Codex and parallel AI agents carried out the derivation and internal review. There has been no human peer review or proof-assistant verification. The logarithmic estimates for growing ranks do not assert relative error on the ranks themselves.

## References

1. Á. Kúsz, [The diameter of random spanning trees interpolating between the UST and the MST of the complete graph](https://arxiv.org/pdf/2410.18269v2), arXiv:2410.18269v2, 26 November 2024. Theorems 1.4–1.5, Problem 2, Lemma 3.2 and §§3.1–3.3. [First version](https://arxiv.org/pdf/2410.18269v1), 23 October 2024.
2. L. Makowiec, M. Salvi and R. Sun, [Random spanning trees in random environment](https://arxiv.org/pdf/2410.16830), arXiv:2410.16830, [first version](https://arxiv.org/html/2410.16830v1) 22 October 2024, Question 6. See also v4, 17 May 2026, p. 6.
3. N. Read, [Minimum spanning trees and random resistor networks in d dimensions](https://arxiv.org/pdf/cond-mat/0504268), arXiv:cond-mat/0504268v2, 2005, §II.F, especially the discussion preceding (25)–(26).
4. P. S. Dey and G. Terlov, [Random optimization problems at fixed temperatures](https://arxiv.org/pdf/2402.07825), arXiv:2402.07825v2, 2026, Theorems 2.2, 2.4 and 2.7 and §4.
5. Z. Kabluchko, [Distribution of levels in high-dimensional random landscapes](https://arxiv.org/pdf/1005.3207), *Annals of Applied Probability* 22 (2012), Theorem 3.
6. L. Makowiec, [Local limits of random spanning trees in random environment](https://arxiv.org/pdf/2410.16836), arXiv:2410.16836v4, 2026, Theorems 1.1, 1.3 and 1.4.
7. Á. Kúsz, [The local limit of weighted spanning trees on balanced networks](https://arxiv.org/pdf/2512.25001), arXiv:2512.25001v2, 2026, §§1.2–1.3 and §3.
8. N. Broutin and J.-F. Marckert, [A new encoding of coalescent processes. Applications to the additive and multiplicative cases](https://arxiv.org/pdf/1409.4266), arXiv:1409.4266, §4. The use of Prim order for random graph components.
9. N. Broutin and J.-F. Marckert, [Convex minorant trees associated with Brownian paths and the continuum limit of the minimum spanning tree](https://arxiv.org/pdf/2307.12260), arXiv:2307.12260, discussion around Lemma 1.6. Merging intervals and conditional endpoints.
