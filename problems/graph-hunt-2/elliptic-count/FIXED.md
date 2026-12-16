# Supplement when the maximum degree itself is fixed

Use the parameters and weight $F$ of the [main result](README.md). Fix a feasible $D\ge3$ as well as $n,r$ and put $s=n-2-r(D-1)$. Maximization is already covered. The following gives all minimizers by a rule whose finite search size depends only on $r$. In large parameter ranges it has a direct form.

* For $r=1$ take a star of degree $D$, with all $s$ subdivisions on one edge.
* For $r\ge2$ and either $D\le18$ or $s\le r-1$, take any tree on $r$ distinguished vertices of maximum degree at most $D$, fill each degree to $D$ with leaves, and put the $s$ subdivisions on exactly $\min(s,r-1)$ internal edges.
* For other parameters apply the finite rule below. The cutoff 18 cannot be increased uniformly in the second statement.

## Proof of the reduction

Put $c=F(2,2)$, $g(x)=F(x,2)-c$ and

$$h(x,y)=F(x,y)-F(x,2)-F(2,y)+c,\quad
P(x)=xg(x)+(x-2)g(1),\quad Q(x)=-h(x,1).$$

The number of leaves equals $2+\sum_{d_v\ge3}(d_v-2)$. Summing the decomposition of $F$ gives

$$I(T)=(n-1)c+2g(1)+\sum_{d_v\ge3}P(d_v)
+\sum_{uv:\ d_u,d_v\ge2}h(d_u,d_v)
-\sum_{\text{leaves }x}Q(d_{\text{neighbor of }x}).$$

Because $1/\sqrt2\le F_{xy}\le1$ by the formula in the main proof (or the usual comparison of two- and three-norms), $h$ is nonnegative and nondecreasing in both arguments on $[2,\infty)^2$, with $h(x,y)\ge(x-2)(y-2)/\sqrt2$. Also $Q$ is increasing on $[2,\infty)$ with $0\le Q(x)\le x-2$. For $x\ge2$ we have $g(x)\ge0$, $g(1)>-5$, and $F_x(x,2)\ge2x$. Therefore $P'(x)>2x^2-5$. In particular for integers $d>j\ge2$,

$$P(d)-P(j)>(d-j)Q(d),\qquad P(d)>d Q(d)\quad(d\ge3).$$

For the first inequality, convexity of $P$ makes the smallest secant slope from $j$ to $d$ occur at $j=2$, and $P(d)/(d-2)\ge d(d+2)+g(1)>d$ by integrating $F_x(x,2)\ge2x$. This also proves the second inequality.

Mark all $r$ vertices of degree $D$. Suppose first $r\ge2$, and let $K$ be the minimal subtree joining them. Each unmarked vertex of $K$ has degree at least two in $K$. Replace every off-$K$ branch at a marked vertex by a single leaf, and delete every off-$K$ branch at an unmarked vertex. Reinsert the saved vertices by subdividing any edge of $K$. This preserves $n,r,D$. No internal interaction $h$ can increase, since retained degrees weakly decrease and newly subdivided edges have zero interaction. At an unmarked vertex of $K$ with degree reduced from $d$ to $j$, at most $d-j$ direct leaves can be lost, and their lost discount is strictly covered by $P(d)-P(j)$ when $d>j$. At deleted nonleaves of degree $d\ge3$ the cost $P(d)$ strictly covers all their leaf discounts. Degree-two neighbors contribute no discount. Any nontrivial off-$K$ branch at a marked vertex additionally earns $Q(D)>0$ by its replacement. Thus every minimizer has only leaves outside $K$, each attached directly to a marked vertex.

For $r=1$ all off-center branching costs strictly cover their own leaf discounts by $P(d)>dQ(d)$, and all internal interactions are nonnegative. If $s>0$ the center can have at most $D-1$ direct leaves, attained without any other branching by subdividing a single edge. Equality forces precisely that form. The case $s=0$ is a star.

## Finite rule

For $r\ge2$, suppress the degree-two vertices of $K$. The resulting tree $S$ has the $r$ marked vertices, now of degrees one through $D$, and some unmarked vertices with degrees $d_i\in[3,D-1]$. Their count is at most $r-2$, since the leaves of $S$ must be marked. Thus enumerate only trees on at most $2r-2$ vertices with such markings and degrees. Label each marked vertex by $D$ and each unmarked vertex by $d_i$. Put

$$u=s-\sum_i(d_i-1).$$

Discard choices with $u<0$. Fill marked vertices up to degree $D$ with leaves. Put $u$ subdivisions on the $\min(u,|E(S)|)$ edges with largest $h$ of the endpoint labels, breaking ties in all possible ways. Give each chosen edge at least one subdivision. This is optimal since each first subdivision removes the entire positive interaction and further subdivisions cost the same constant already included in $(n-1)c$.

Among the retained choices take exactly those with smallest score

$$\sum_i \big(P(d_i)-(d_i-2)Q(D)\big)+
\sum_{\text{unsubdivided edges of }S} h(\text{endpoint labels}).$$

Indeed the number of direct leaves is $2+r(D-2)+\sum_i(d_i-2)$, so the decomposition gives this score up to a constant depending only on $n,r,D$. The degree excess identity gives exactly $u$ subdivisions. Every prescribed reconstruction is feasible and every minimizer occurs, by the preceding reduction. The finite comparison involves only integer combinations of square roots.

## When the rule simplifies

For $3\le D\le18$, each unmarked branch has $P(d)/(d-2)\ge P(3)>Q(18)\ge Q(D)$ by convexity and the exact comparisons in [check.py](check.py). Also at least $\max(0,r-1-s)$ edges of $K$ are direct marked–marked edges. To see this, write $U$ for unmarked vertices of $K$, including degree-two vertices, and $e_{UU}$ for edges within $U$. Then $\sum_{v\in U}(\deg_K(v)-1)=s$. Counting edges and incidences in $K$ gives

$$e_{MM}=r-1-s+e_{UU}.$$

Consequently the score is minimized with no unmarked branch vertices and the stated subdivisions. At $D=19$, take $r=3,s=5$. An unmarked three-valent center connected to the three marked vertices with one subdivision on each of the three links gives score $P(3)-Q(19)<0$. With marked branches only, the best score is zero. Thus at degree 19 unmarked branching can indeed be necessary.

Finally suppose $D\ge19$ and $s\le r-1$. Relative to the unavoidable $(r-1-s)h(D,D)$, every edge inside $U$ supplies an additional $h(D,D)$ by the last identity. Allocate half to each endpoint. This is at least $Q(D)$ since $(D-2)^2/(2\sqrt2)\ge D-2$. Allocate the interaction on each marked–unmarked edge to its unmarked endpoint. For an unmarked vertex of degree $d\ge3$, each such edge supplies at least $(d-2)(D-2)/\sqrt2\ge (d-2)Q(D)/d$. Thus all $d$ incidences together cover the entire discount $(d-2)Q(D)$ while leaving $P(d)>0$. Every unmarked branch is strictly suboptimal. With no such branch the rule reduces to the displayed subdivision construction. $\square$
