# How far can Graffiti.pc 422b fail?

[Paper (PDF)](independent-domination.pdf) · [LaTeX](main.tex) · [Lean](lean/)

**Follow-up theorem verified in Lean · 2026-12-15.** The original conjecture already has a [counterexample family](https://gist.github.com/siddhantdubey/22f22a7a23db5174ee59e32eaa8724aa) under “Counterexample exit: WOWII 422b”. This investigation asks for the exact worst ratio at each order. This is a follow-up question posed here. Priority is uncertain.

For a finite simple connected graph $G$ of order $n>3$, let $M$ be its set of maximum-degree vertices. Write $a=\alpha(G[M])$ for the independence number, $s=\gamma(G-M)$ for the ordinary domination number (zero on the empty graph), and $i=i(G)$ for the smallest size of a maximal independent set. [DeLaViña's Written on the Wall II, 422b](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) proposes $i\le a+s^2$.

## Sharp replacement

For each $n\ge4$, put $p=\lfloor(n-2)/2\rfloor$ and $e=n-2-2p\in\{0,1\}$. Then

$$\max_{G:\ |V(G)|=n}\frac{i(G)}{a+s^2}=\max\{1,p/5\},$$

where the maximum is over the connected graphs above. The [formal theorem](lean/Ratio.lean) and [manuscript](independent-domination.pdf) give a shorter proof that also allows disconnected graphs and orders one through three. The original argument follows.

### Upper bound

Put $c=\max\{1,p/5\}$. Every independent set extends greedily to a maximal independent set. A vertex adjacent to the starting set can never enter that extension. In particular $i\le n-\Delta$ by starting with a maximum-degree vertex.

* If $s=0$ then $i\le a$. If $s=1$ start at a vertex dominating $G-M$ and add at most $a$ vertices of $M$.
* If $s\ge3$ then $a+s^2\ge10$. For $n>10$ we have $i\le n-3\le2p$ by the degree bound when $\Delta\ge3$. For $n\le10$ the trivial $i\le10$ suffices in this case. For $n>10$ and $\Delta<3$ the graph is a path or cycle and starting with vertices 2 and 5 in path or cyclic order excludes at least three neighbors.

Let $s=2$ and fix a dominating pair $x,y$ in $G-M$. If they are nonadjacent, $i\le 2+a$. Otherwise write $t=|M|$ and $R=V(G)\setminus(M\cup\{x,y\})$ with $r=|R|=2p+e-t$. One center has at least $\lceil r/2\rceil$ neighbors in $R$. Starting with it gives

$$i\le 1+\lfloor r/2\rfloor + a.$$

If $p\le3$, the last estimate gives $i\le a+4$. Hence assume $p\ge4$.

We claim $i\le p+a-1\le c(a+4)$, the second inequality following from $p\le5c$ and $a-1\le c(a-1)$.

Suppose $i\ge p+a$. Then $r\ge2p-2$ by the bound above. Since $a\ge1$, also $i\ge p+1$. The preceding bounds give $t\le e+2$ and $\Delta\le p+1+e$. The centers each have degree at most $\Delta-1$, are adjacent to each other, and collectively have at least $r$ incident edges into $R$. Consequently

$$p+1\le 2+\lceil r/2\rceil\le\Delta,\qquad
|E(\{x,y\},M)|\le 2(\Delta-2)-r\le t+e-2<t.$$

Choose $z\in M$ adjacent to neither center. Starting with $z,x$ excludes at least $\Delta+1$ vertices since $y$ lies outside $N(z)$. This contradicts $i\ge p+1$ when $\Delta=p+1+e$. Otherwise $e=1$ and $\Delta=p+1$. Here $r\ge 2p-2>\Delta$, so some $u\in R$ lies outside $N(z)$. Start with $z$ and a center adjacent to $u$. This excludes $N(z)$, the other center and $u$, giving $i\le n-\Delta-2=p$, also a contradiction.

### Equality construction

For $p\le5$ a complete graph has ratio one. For $p>5$ take the edge $xy$ and attach $p$ leaves $X$ at $x$ and $p-1+e$ leaves $Y$ at $y$. Add $z$ adjacent to $y$, all of $X$ and exactly $1+e$ vertices of $Y$. Its degree $p+2+e$ strictly exceeds those of both centers ($p+1$ and $p+1+e$) and all other vertices. Thus $a=1$ and $s=2$, since deleting $z$ leaves a double star without a universal vertex.

A maximal independent set containing $z$ must include $x$ and the $p-2$ untouched leaves of $Y$. Those vertices together with $z$ form one such set of size $p$. If $z$ is absent, then omitting $x$ forces all of $X$, and including $x$ forces omission of $y$ and inclusion of all of $Y$. Both cases require at least $p$ vertices. This proves equality.

## Checks and provenance

Run `python3 check.py` with assertions enabled. It builds all 137 double-star examples of orders 14 through 150, checks connectivity, the unique maximum degree, a dominating pair and the absence of any single dominator after deletion, and computes $i$ by branching on vertex inclusion and exclusion. An excluded undominated vertex with no remaining neighbor prunes a branch. The run passed on 2026-12-15. It tests the construction only. The general upper bound rests on the proof above.

* The [official database](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/files/conjectures.json) still labeled 422b open at consultation. Initial idea before reading the worklog was to keep a double star after deleting one high-degree vertex, sharing some leaves with it. A follow-up search identified the earlier counterexample cited above, based on a tripartite graph with a pendant vertex. No credit claimed for refuting 422b.
* The extremal question, optimizing the shared leaves by parity and using a maximum-degree vertex missed by both centers in the upper bound were derived here. All checker code was written here. Searches for “Graffiti.pc 422b”, “WOWII 422b”, “independent domination” with “maximum degree vertices”, “sharp ratio”, “residual domination” and “double star” found no indexed exact optimum. [Graffiti.pc on Independent Domination](https://www.uhd.edu/documents/academics/sciences/dpw-cn2011.pdf) discusses adjacent entries 422a and 422c. The initial argument had no independent review. Priority remains uncertain.
* The first internal audit focused on the exceptional parity case. The first argument used $n\ge22$. The contradiction under $i\ge p+a$ now handles all $a$ at once.

### Earlier screens on 2026-12-15

1. [Wang and Tian's tree-packing conjecture](https://arxiv.org/pdf/2606.28198) suggested uncrossing tight sets and comparing with a full sparse graph. A [prior solution post](https://himbodhisattva.com/blog/wang-tian-tree-packing-conjecture/) surfaced before development. Retired.
2. [Weighted graph burning, Conjecture 3.3](https://arxiv.org/pdf/2612.02839#page=8) suggested testing trees covered by radius-one balls and singletons. A [disproof claim](https://open-research-index.vercel.app/r/palomar/PALOMAR-2026-12-15-000012) surfaced before testing. Retired pending examination of that claim.

### Internal proof review, 2026-12-15

The lead agent checked the degree budgets and reran the construction test. In the exceptional odd case $n=2p+3$ with $a=1$ and $\Delta=p+1$, the count $r\ge2p-2$ gives $r>\Delta$ exactly where needed since $p\ge4$. The chosen center is nonadjacent to $z$ and the two extra excluded vertices are distinct, both outside its neighborhood. When $a\ge2$ equality in the degree budget precludes every edge from either center to $M$, giving the required extra exclusion. The complete graph handles equality at small orders. The smallest strict violation thus has $p=6$, or $n=14$, by this argument. This paragraph records the early internal review. A further check could enumerate all feasible integer degree budgets for fixed $a,s$ to look for stronger conditional results.

The complete Lean proof now avoids a parity split. A second clean build with Lean 4.33.1 matched the [recorded axiom report](lean/lean-check.txt). The sharp ratio and order threshold are machine-verified. The historical [worklog revision](https://gist.github.com/siddhantdubey/22f22a7a23db5174ee59e32eaa8724aa/fdb1276794056c8af4a3ba730383f7e9629bb87c) gives an earlier family, which starts at order 34.
