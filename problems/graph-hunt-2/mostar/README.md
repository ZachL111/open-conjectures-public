# The Mostar index and twice the minimum transmission

**[Manuscript](mostar.pdf) · [LaTeX](main.tex) · [Lean proofs](lean/Mostar/) · 2026-12-15**

Lean has checked the [complete statement and the converse equality case](lean/Mostar.lean) from the graph definitions. The manuscript gives a second center argument and a candidate sharp asymptotic theorem. The proof below is the original bridge-splitting approach.

This note addresses Conjecture 14 in §5 of N. O. Gowda's [December 12 preprint, v2.0](https://doi.org/10.5281/zenodo.25114595), [exact statement in the source](https://github.com/nathanorlandogowda/mostar-bounded-degree/blob/b762d69879cc07c1e4464c857c3a60f7514e358f/paper/paper.tex#L218-L227). It also characterizes equality and allows arbitrary positive vertex weights. See [research log](LOG.md) for provenance and checks. Independent review is pending.

## Statement

Let $G=(V,E)$ be a finite simple connected undirected graph on $n\ge1$ vertices with $m$ edges. Write $d$ for ordinary graph distance. For an edge $uv$, let $n_u(uv)$ count vertices strictly closer to $u$ than to $v$. The conjecture asks for

$$\mathrm{Mo}(G)=\sum_{uv\in E}|n_u(uv)-n_v(uv)|\le nm-2\min_{v\in V}\sum_{x\in V}d(v,x),$$

including equality on trees. Here and below an edge appears just once. We prove the following more general claim.

Give each vertex $x$ weight $w_x>0$ and put $W=\sum_x w_x$. Replace each count in the Mostar index with the total weight of the counted vertices, obtaining $\mathrm{Mo}_w$. Write $\sigma(v)=\sum_x w_xd(v,x)$ and $s=\min_v\sigma(v)$. Then

$$\mathrm{Mo}_w(G)\le Wm-2s,$$

**with equality exactly for trees**. Unit weights recover the original claim.

## Proof

By the transmission identity in Gowda Lemma 5 in §2, extended by linearity, the contribution of an edge $uv$ is $|\sigma(u)-\sigma(v)|$. Indeed, the two distances from $x$ to adjacent endpoints differ by $0$ or $\pm1$, according to which endpoint, if either, is closer. Orient every edge $u\to v$ so $\sigma(u)\ge\sigma(v)$, breaking ties arbitrarily. For each vertex $x$ set

$$b_x(u\to v)=\frac{1+d(x,v)-d(x,u)}2,\qquad B_x=\sum_{e\in E}b_x(e).$$

All these terms are nonnegative. Summing over vertices and then edges gives

$$D(G):=\frac{Wm-\mathrm{Mo}_w(G)}2=\sum_x w_x B_x.$$

It remains to compare $D(G)$ with $s$.

### Graphs without bridges

For distinct vertices $x,y$ write $L=d(x,y)$ and $f(z)=d(x,z)-d(y,z)$. The function $f$ is integer-valued, with $f(x)=-L$ and $f(y)=L$. For each integer $j$ from $-L$ through $L-1$, at least two edges leave the set $\{z:f(z)\le j\}$. The set separates $x$ from $y$, and a sole crossing edge would be a bridge. Each edge crosses exactly $|f(u)-f(v)|$ of these cuts, since $|f|\le L$ by the triangle inequality. Hence

$$B_x+B_y\ge\sum_{e\in E}|b_x(e)-b_y(e)|=\frac12\sum_{uv\in E}|f(u)-f(v)|\ge2L.$$

Choose $y$ minimizing $B_y$. Now $B_x\ge (B_x+B_y)/2\ge d(x,y)$ for all $x$, including $y$ by nonnegativity. Therefore $D(G)\ge\sigma(y)\ge s$.

Equality would force $B_x=d(x,y)$ for every $x$ since all weights are positive. In particular $B_y=0$, so every edge points one step closer to $y$. Choose one edge toward $y$ at each $x\ne y$. They form a spanning tree because following them decreases the distance to $y$ until it reaches zero. For each $x$, all $d(x,y)$ edges of its chosen path contribute one each to $B_x$. Any extra edge with tail $x$ also contributes one to $B_x$, a contradiction. Thus equality here requires a tree, necessarily a singleton in the absence of bridges. A singleton has equality.

### Splitting at a bridge

Suppose deleting the bridge $uv$ leaves components $A$ containing $u$ and $C$ containing $v$, of original weights $a$ and $c$. Relabel if necessary so $a\ge c$. In $A$ add weight $c$ at $u$ and in $C$ add weight $a$ at $v$. Use subscripts $A,C$ for quantities with these augmented weights. Both total weights are now $W$.

Every vertex in $C$ compares endpoints of an edge in $A$ just as $u$ does, since every path from $C$ into $A$ goes through $u$. The reverse statement holds as well. The bridge itself contributes $|a-c|$ to $\mathrm{Mo}_w$, giving

$$D(G)=D(A)+D(C)+c.$$

The same identity holds for minimum transmissions. In $C$ the weight at $v$ is at least half the total, so $\sigma_C(v)=s_C$. Indeed moving to any vertex at distance $h$ increases the contribution of the mass at $v$ by at least $Wh/2$ and saves at most that much elsewhere. By splitting distances at the bridge,

$$\sigma(z)=\begin{cases}
\sigma_A(z)+c+\sigma_C(v) & z\in A,\\
\sigma_C(z)+a+\sigma_A(u) & z\in C.
\end{cases}$$

Consequently the minimum on $A$ is $s_A+c+s_C$ and that on $C$ is at least this value. Thus $s=s_A+s_C+c$. Subtracting shows that the gap $D-s$ adds exactly across the bridge. Induction on the order proves the bound and equality statement, since adding a bridge between two trees gives a tree and every cycle stays in one component. $\square$

## Consequence for bounded degree

The factor two is optimal by equality on trees. For fixed $\Delta\ge3$, a ball of radius $r$ has at most $1+\Delta\sum_{j=0}^{r-1}(\Delta-1)^j$ vertices in any graph of maximum degree at most $\Delta$, by counting paths without immediate reversals. Put $R=\lfloor\log_{\Delta-1}n\rfloor$. Summing the numbers outside these balls for $0\le r<R$ gives a lower bound of $nR-O_\Delta(n)$ on each unweighted transmission. Since $m\le\Delta n/2$, for every such connected graph we get

$$\mathrm{Mo}(G)\le\frac{\Delta}2n^2-2n\log_{\Delta-1}n+O_\Delta(n).$$

This gives the improvement anticipated in Gowda §5. A separate pair of candidate arguments gives coefficient four via a [stronger bound](BOUNDED.md) and a [matching construction](CONSTRUCTION.md). A [variable separator schedule](DYADIC.md) reduces the error to $O_\Delta(n\log\log n)$ in the paper.
