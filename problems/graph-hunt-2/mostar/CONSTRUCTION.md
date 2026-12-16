# Matching the coefficient four by parallel trees

**Candidate solution of the logarithmic coefficient question, 2026-12-15.** [Gowda v2.0, end of §5](https://github.com/nathanorlandogowda/mostar-bounded-degree/blob/b762d69879cc07c1e4464c857c3a60f7514e358f/paper/paper.tex#L227) leaves the exact coefficient open after proving the order of the error. This construction, together with the [upper bound on the index](BOUNDED.md), would give for each fixed $\Delta\ge3$,

$$\max_G\mathrm{Mo}(G)=\frac{\Delta}2 n^2-(4+o(1))n\log_{\Delta-1}n,$$

where $G$ ranges over connected simple graphs on $n$ vertices of maximum degree at most $\Delta$. Independent review is pending.

## Idea

Write $b=\Delta-1$ and $L=\log_b n$. We construct a bipartite graph consisting of two parallel copies of a branching tree, with local connections at the leaves. Assign a height to each vertex, differing by one along every edge. A source $x$ **disagrees** with an edge if the endpoint higher in this assignment is closer to $x$. The tree path to the root costs at most two disagreements per level, one per copy. The main challenge is to prevent a source in one copy from causing disagreements throughout the other. A small bipartite graph inserted periodically forces the same unit distance difference between two terminals, regardless of the direction of passage through it.

## Two building blocks

To **join** a pair of terminals $p,q$ by a block, take a fresh $K_{\Delta,\Delta}$ minus one edge and attach the two endpoints of the deleted edge to $p,q$, respectively, with one new edge each. This adds $2\Delta$ vertices of degree $\Delta$ and uses one degree at each terminal. It respects any opposite coloring of the terminals.

A **separator** has ports $A,B$ on its parent side and $C,D$ on its child side. Add edges $AB,AC,CD$. Join $B,D$ by one block, and join each of $A,B$ and $C,D$ by $\Delta-3$ additional blocks in the sense just defined. Each port has internal degree $\Delta-1$. The separator is bipartite with $A,D$ on one side and $B,C$ on the other. Its distances satisfy

$$\begin{array}{c|cc}
& C&D\\\hline
 A&1&2\\
 B&2&3
\end{array}$$

by the three-edge path and parity, since there is no edge $BD$. These distances still hold in the complete construction for the same reason.

## Construction of the graph

Take the full rooted $b$-ary tree with $t\ge1$ internal nodes chosen in breadth-first order, so the remaining $(b-1)t+1$ nodes are leaves. Its height $H$ satisfies $H\le\log_b t+O_\Delta(1)$.

* Replace each internal node by an ordered pair $P=(p_0,p_1)$ of vertices, with no edge between them.
* For each edge between internal nodes use two edges, joining corresponding members of the two pairs. There is one modification for each child at a positive multiple of $k$ in depth, where $k\ge1$ is an integer. Replace its two edges from the parent by one separator, attaching the parent pair in order to $A,B$ and the child pair in order to $C,D$, with four edges.
* For each leaf join its parent's pair by a fresh block.

The graph is connected, since every subtree eventually joins its two copies. Give the two vertices in each pair opposite colors. The ordinary links, separators and leaf blocks extend this coloring recursively. All vertices have degree $\Delta$ except the two members of the root pair, which have degree $\Delta-1$.

### Heights

Assign the root pair heights $0,1$. For an ordinary child pair increase both parent heights by one. For a link through a separator, given parent heights $h,h+1$, assign every separator vertex $z$ height $h+1+d_{\rm sep}(A,z)$, using distance inside the separator. In particular the four ports have heights $h+1,h+2,h+2,h+3$ in order. The child pair then has heights $h+3,h+4$. In a leaf block use the minimum of the two parent heights plus the respective distances through their attachment edges into the block.

Write $\ell$ for the resulting height. Adjacent vertices have heights differing by one. For a leaf block the two candidate heights of a vertex agree in parity, and their minimum changes by at most one along internal edges. At the two attached vertices the assigned heights are exactly one above their respective parent heights. All other edges satisfy the claim directly by bipartiteness and the formulas.

The following two facts will localize the disagreements.

1. **Entering a descendant branch.** If $x$ lies outside a child branch attached to a pair $P$ and $d(x,p_1)=d(x,p_0)+1$, then on that entire branch $d(x,z)=\ell(z)+d(x,p_0)-\ell(p_0)$. In fact every path into the branch must pass through the pair, and the height difference lower bounds the remaining distance. Equality is attained because each vertex in the branch can be reached from one member of $P$ by a path increasing the height by one at each step. This follows recursively from the height formulas, using shortest paths from $A$ within separators and the minimizing entrance within a leaf block. The assertion includes the branch's attachment edges. In particular there are no disagreements there.
2. **Crossing a separator.** If $x$ lies on the parent side outside the separator, every path to $C,D$ meets $A$ or $B$. Consequently $d(x,C)=\min\{d(x,A)+1,d(x,B)+2\}$ and $d(x,D)=d(x,C)+1$, by the distance matrix. In the reverse direction a source on the child side satisfies $d(x,B)=d(x,A)+1$. Also, this unit difference passes through any pair of corresponding links in the direction of passage, whenever the links separate the source from the next pair. Indeed, if the current distances are $q,q+1$, the next two are $q+1,q+2$. To reach the second vertex via the first requires at least one additional edge. Thus a source traversing an entire separator in either direction has the prescribed distance difference at the next pair, regardless of the incoming distances.

## Counting disagreements at one source

For clarity, partition the internal nodes into connected subtrees by cutting exactly the tree links carrying separators. Call each subtree a cell. Each cell has at most $1+b+\cdots+b^{k-1}$ internal nodes. Include in its edge count the leaf blocks attached there and all incident separators with their four links, allowing double counting. Thus each cell accounts for $O_\Delta(b^k)$ edges.

Locate a source $x$ at its internal node, at the parent of its leaf block, or on the tree link carrying its separator. Declare the containing cell exceptional, or both incident cells if $x$ belongs to a separator. Count every edge of these cells as a possible disagreement. Follow the unique route from the location of $x$ toward the root in the underlying tree.

* On this route there are at most $2H$ ordinary links and at most $H/k+1$ separators, each with $O_\Delta(1)$ edges including its attachments. Count all of these edges as well.
* At every route node strictly above the exceptional cells, the path from $x$ has crossed an entire separator. By Fact 2 and its propagation through ordinary links the distances at that pair differ by one in the prescribed order. Fact 1 therefore rules out disagreements in every branch leaving the route there.
* An off-route branch leaving one of the exceptional cells is already counted up to and including the first separator on every downward path. Beyond such a separator the child pair has the prescribed distance difference by Fact 2, so Fact 1 applies throughout its descendant branches. If $x$ is itself inside a separator, the cell immediately below it was included among the exceptions, so this argument never relies on crossing a separator containing the source.

These cases exhaust the edges. Uniformly in $x$, the number of disagreements is at most

$$2H+O_\Delta(H/k+1+b^k).$$

## Passing to every order

For the target $n$ sufficiently large, set $k=\lfloor\frac12\log_b L\rfloor$ and hold it fixed while choosing $t$. If $j(t)$ is the number of nonroot internal nodes at depths divisible by $k$, the order is

$$N(t)=2t+2\Delta((b-1)t+1)+(4+2\Delta(2\Delta-5))j(t).$$

One more internal node increases $j(t)$ by zero or one, so $N(t)$ strictly increases with gaps $O_\Delta(1)$. Take the largest $t$ with $N(t)\le n$. Attach the remaining $O_\Delta(1)$ vertices as a single pendant path at the first root vertex, omitting it if unnecessary. This preserves the degree cap. Old distances are unchanged, and new edges can simply be omitted when lower bounding the index.

In the graph before padding, each edge's two strict sides partition the vertices by bipartiteness. Its contribution is at least $N(t)$ minus twice its number of disagreeing sources. This is the oriented counting principle of [Henning, Pardey, Rautenbach and Werner, Lemma 3](https://arxiv.org/pdf/2306.09089#page=2) in the bipartite case. Padding decreases the contribution of each old edge by at most $n-N(t)$. As there are $(\Delta N(t)-2)/2$ old edges and $H\le L+O_\Delta(1)$, the final index satisfies

$$\mathrm{Mo}(G)\ge\frac{\Delta}2 n^2-4nL-O_\Delta\!\left(\frac{nL}{\log L}\right),$$

since $b^k\le\sqrt L$ and $k$ grows proportionally to $\log L$. This matches the leading coefficient of the [opposite bound](BOUNDED.md). $\square$

## Verification

Run `python3 sharp.py` and compare with [sharp.txt](sharp.txt). For each listed parameter triple the test constructs the graph, computes distances from every source by breadth-first search, and checks the exact degrees, port distance matrices, heights, separator effects and locations of all disagreements. It also computes the index by strict side counts. The cases exercise several depth spacings, incomplete last levels and degree caps from 3 to 7. This finite check tests the local structure of the unpadded graphs. The asymptotic claim depends on the proof.
