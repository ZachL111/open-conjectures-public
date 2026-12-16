# Minimum elliptic Sombor index of trees with given matching number

[Combined paper (PDF)](../elliptic-trees/elliptic-trees.pdf) · [LaTeX](../elliptic-trees/main.tex) · [Stronger fixed-degree rule](../elliptic-trees/README.md)

**Candidate solution of Problem 2.1.1, 2026-12-15.** [Ali, Gutman, Réti, Albalahi and Hamza, Discrete Math. Lett. 17 (2026), p. 103](https://doi.org/10.47443/dml.2026.056) ask for all minimizers at order $n$ and matching number $\beta$ with $n>2\beta$. Here $\beta$ denotes the largest number of pairwise vertex-disjoint edges. The trees are finite and simple and the objective is

$$I(T)=\sum_{uv\in E(T)}f(d_u,d_v),\qquad f(x,y)=(x+y)\sqrt{x^2+y^2}.$$

## Characterization

If $\beta=1$, only the star is possible, since two disjoint edges would occur on any path of length three. At $\beta=0$ the singleton is forced. Suppose $\beta\ge2$. Put

$$m=n-1,\qquad m=q\beta+h,\quad 0\le h<\beta,\qquad l=\beta-h.$$

Since $n>2\beta$ we have $q\ge2$.

1. Label $l$ of $\beta$ vertices by $q$ and the other $h$ by $q+1$. Write $d_i$ for their labels.
2. Give each vertex one unit of degree, then allocate $\beta-2$ further units, never exceeding a label. Fill the vertices labeled $q$ first, in any order or distribution, before using the other vertices. Denote the resulting degrees by $t_i$.
3. Take **any** tree on these vertices with degrees $t_i$. Subdivide each edge once. Attach $d_i-t_i$ leaves to each original vertex.

These and only these trees minimize $I$. For $A(d)=df(d,1)$ and $B(d)=f(d,2)-f(d,1)$, their common value is

$$l A(q)+h A(q+1)+z B(q)+(2\beta-2-z)B(q+1),\qquad
z=l+\min\{\beta-2,l(q-1)\}.$$

**Feasibility.** The spare capacity is $m-\beta\ge\beta$, enough for step 2. Every positive integer list of length $\beta$ and sum $2\beta-2$ is realizable as tree degrees. Indeed for length greater than two one can remove a one, decrement an entry at least two, realize recursively and add back the leaf. There are $m-2\beta+2=n-2\beta+1$ new leaves, giving the desired order. The original vertices form a vertex cover, so the matching number is at most $\beta$. Root the initial tree at a vertex receiving a leaf. Match that root to the leaf and each other original vertex to the subdividing vertex on its edge toward the root. This attains $\beta$. The value follows by counting the two types of neighbors of each original vertex.

## Proof of optimality

### Counting relative to a cover

Choose a minimum vertex cover $C$ containing no leaves. It has size $\beta$ by [Kőnig's theorem](https://www2.math.ethz.ch/education/bachelor/lectures/fs2016/math/graph_theory/graph_theory_notes.pdf#page=32), since a tree is bipartite. Any leaf in a minimum cover may be replaced by its neighbor, which is a nonleaf here. Put $U=V(T)\setminus C$. There are no edges inside $U$. Write $x$ for the number of edges inside $C$, and

$$e=\sum_{v\in U:\ d_v\ge3}(d_v-2).$$

For $u\in C$, let $t_u$ count its nonleaf neighbors. We have $1\le t_u\le d_u$ since no vertex is the center of a spanning star. The degree sum on $C$ is $m+x$ and that on $U$ is $m-x$. Thus $\sum_{v\in U}(d_v-1)=\beta-1-x$, so there are $\beta-1-x-e$ nonleaves in $U$. It follows that

$$\sum_{u\in C}t_u=2x+2(\beta-1-x-e)+e=2\beta-2-e.$$

Set $E=\sum_{v\in U:\ d_v\ge3}\sum_{u\sim v}[f(d_u,d_v)-f(d_u,2)]$. Then

$$I(T)\ge\sum_{u\in C}\big(A(d_u)+t_u B(d_u)\big)+E-x f(2,2). \tag{1}$$

In the sum over $C$, each nonleaf neighbor is charged as a vertex of degree two. The correction for neighbors in $U$ is exactly $E$. For edges within $C$ with degrees $a,b\ge2$, the correction is $f(a,b)-f(a,2)-f(2,b)\ge-f(2,2)$ since $f_{xy}>0$.

### A supporting line for the cover degrees

Direct differentiation gives

$$f_x\ge2x,\qquad f_{xx}>0,\qquad 0<f_{xy}=\frac{x^3+y^3}{(x^2+y^2)^{3/2}}\le1.$$

The first bound uses $\sqrt{x^2+y^2}+x^2/\sqrt{x^2+y^2}\ge2x$. Therefore $B$ is strictly increasing with $0<B'\le1$ and $B(d)\ge B(2)>1$ for $d\ge2$.

Choose $j=q$ if $\beta-2\le l(q-1)$, and $j=q+1$ otherwise. Put $\lambda=B(j)$ and define on integers $d\ge2$

$$H(d)=\min_{1\le t\le d}\big(A(d)+t(B(d)-\lambda)\big)
=\begin{cases}d f(d,2)-d\lambda & d\le j,\\
A(d)+B(d)-\lambda & d\ge j.
\end{cases}$$

The two expressions agree at $j$. For $d\ge3$ we claim that $H(d+1)-2H(d)+H(d-1)\ge3d$. Indeed $(x f(x,a))''\ge4x$ for $a=1,2$, so the central second difference is at least $4d$ by integration against the unit triangular kernel. On the right branch the second difference of $B$ is at least $-1$ by its slope bounds. At $d=j$ the value at $j+1$ differs from the extension of the left branch by $-j(B(j+1)-B(j))\ge-j$, proving the claim.

Let $\eta=H(q+1)-H(q)$. For either choice of $j$ this is at least $A(q+1)-A(q)\ge(q+1)^3-q^3\ge19>f(2,2)$, using $A'(x)\ge3x^2$. Define

$$R(d)=H(d)-H(q)-\eta(d-q).$$

Strict discrete convexity gives $R(d)\ge0$, with equality just at $q,q+1$. Moreover, for $2\le d<q$ the immediate preceding slope is at least $3q$ below $\eta$, so $R(d)\ge3q(q-d)$.

The constructed trees attain the minima defining $H(d_i)$ at every original vertex. This is immediate from the filling rule. Consequently their common value is $I_*=\beta H(q)+\eta h+\lambda(2\beta-2)$. Substituting the preceding estimates into (1) yields

$$I(T)-I_*\ge (\eta-f(2,2))x+\sum_{u\in C}R(d_u)+E-\lambda e. \tag{2}$$

### Paying for high degrees outside the cover

For each $v\in U$ of degree $a\ge3$ put $\rho_v=(a-2)/a$. For a neighbor of degree $d$ the edge correction satisfies

$$f(d,a)-f(d,2)>(a-2)B(d)\ge3\rho_v B(d)$$

by strict convexity in the second argument. Distribute $\lambda(a-2)$ equally over the $a$ incident edges. Since $j\le q+1$, monotonicity and the slope bound on $B$ give

$$\lambda-3B(d)\le\max(0,q-d).$$

Indeed for $d\le q$ use $B(q+1)-B(d)\le q+1-d$ and $2B(d)>1$, and for $d>q$ use $j\le d$. Thus all possible shortfalls at one cover vertex sum to at most $d\max(0,q-d)\le R(d)$. This proves $\sum_{u\in C}R(d_u)+E\ge\lambda e$, strictly if $e>0$.

By (2) equality requires $x=e=0$, and then all $R(d_u)$ must vanish. Hence the cover degrees are $q,q+1$ with the stated multiplicities. Equality in the definition of $H$ forces the filling rule. Every nonleaf outside the cover now has degree two, and suppressing these vertices after deleting the leaves gives a tree on $C$ whose degrees are exactly the $t_u$. This recovers precisely the asserted construction. $\square$

## Verification and research record · 2026-12-15

The cited survey is the problem source. Its Theorem 2.1.5, crediting [Tang, Li and Deng](https://shahindp.com/Electron_J_Math/v7/EJM24_v7_pp19-34.pdf), addresses the maximum. The survey notes that a path minimizes when $n=2\beta$. Searches for elliptic Sombor, Problem 2.1.1, matching number, independence number, prescribed matching, vertex cover, tree minima, 2026, solutions and errata found no indexed proof of this minimum problem. Priority remains uncertain.

The derivative observations build on the adjacent [maximum-degree-count investigation](../elliptic-count/README.md). I initially considered replacing internal cover edges and splitting high-degree exterior vertices directly. Those moves could change the matching number. Instead the proof uses a minimum cover for accounting, a discrete supporting line chosen according to the spare capacities and a local charge for correction terms. These steps and the code were developed here.

Run `python3 check.py` and compare with [check.txt](check.txt). The test generates every unordered rooted tree up to order 13 by listing the multiset of rooted child trees in canonical order. Every tree admits such a rooting. The matching number is computed recursively by permitting or forbidding one child edge at each root. At each order 3 through 13 every case $2\beta<n$ passed. Equality was tested by reconstructing the two color classes and testing the label and capacity rules, independently of the supporting-line bound. Unequal radical sums are separated using integer square-root intervals. These are finite self-tests only. Next action is independent audit of (1), (2) and the change of slope at $j$.
