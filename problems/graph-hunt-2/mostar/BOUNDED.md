# A lower bound of four on the logarithmic deficit coefficient

**Further candidate theorem, 2026-12-15.** In §5 of [Gowda v2.0](https://doi.org/10.5281/zenodo.25114595) the optimal coefficient of the logarithmic correction in the bounded-degree problem remains open. The following improves on the coefficient two obtained immediately from the [twice-minimum-transmission bound](README.md). The subsequent [parallel-tree construction](CONSTRUCTION.md) gives a matching bound.

Fix an integer $\Delta\ge3$ and let $G$ be a connected simple graph on $n$ vertices with maximum degree at most $\Delta$. Write $b=\Delta-1$ and $L=\log_b n$. Then as $n\to\infty$,

$$F:=\frac{\Delta n^2}{2}-\mathrm{Mo}(G)\ \ge\ 4nL-O_\Delta(n\log L).$$

## Proof

We may assume $F\le4nL$. Use the unweighted notation of the [main proof](README.md). Define $\delta(e)=n-|n_u(e)-n_v(e)|$ for $e=uv$. We have

$$F=\frac n2\sum_{v\in V}(\Delta-\deg v)+\sum_{e\in E}\delta(e),\qquad
\sum_e\delta(e)=2\sum_x B_x.$$

In particular at most $8L$ vertices have degree less than $\Delta$. Each $\delta(e)$ is twice the smaller strict-side count plus the number of ties. Put $R=\lfloor L-7\log_b L\rfloor$, which is positive for large $n$. Every ball of radius $R$ contains $O_\Delta(n/L^7)$ vertices by the elementary degree bound.

### Few nearby pairs

Consider any unordered pair of distinct vertices $x,y$ at distance at most $2R$. Take a shortest path and one of its middle edges $uv$ such that both path segments left after removing the edge have length at most $R$. Each endpoint of the path strictly prefers the nearer endpoint of the edge, and these preferences differ. Fix a smaller strict side of each edge, breaking equal counts arbitrarily. The pair is specified by the edge, the path endpoint on the smaller side, and the other endpoint, which is in a radius-$R$ ball about the opposite end of the edge. Thus the number of such pairs is at most

$$O_\Delta(n/L^7)\sum_e\delta(e)/2=O_\Delta(n^2/L^6).$$

This step uses a midpoint edge to control the number of possible partners of a charged endpoint.

### Controlling bridges

Remove all bridges. The resulting components are bridgeless, since a nonbridge belongs to a cycle and that cycle survives. Contracting these components gives a tree, with each node weighted by its number of original vertices. If there are no bridges, skip this paragraph and the next.

There are $O_\Delta(L)$ leaves in this tree. Indeed, a leaf component containing a vertex of degree below $\Delta$ accounts for one of at most $8L$ such vertices. If all its vertices have full degree, it cannot be bipartite. The sums of internal degrees on its two sides would otherwise be equal, although the two sums would be a multiple of $\Delta$ and a multiple of $\Delta$ minus one, due to the unique exiting bridge. Thus it contains an odd cycle. For any vertex $x$ of $G$, at least one edge on that cycle has its endpoints equidistant from $x$, since otherwise distance parity would alternate around the cycle. Its edges therefore contribute at least $n$ in total to $\sum_e\delta(e)$ by counting ties over all $x$. Distinct leaf components are disjoint, so at most $4L$ leaves can be of this type.

Call a bridge heavy if both sides contain at least $n/L^3$ vertices. Its deficit is twice the size of its smaller side, so there are at most $2L^4$ heavy bridges. Exclude all vertices at distance at most $R$ from any endpoint of a heavy bridge. This excludes $O_\Delta(n/L^3)$ vertices. Also exclude every smaller side of every remaining bridge. These exclusions add $O_\Delta(n/L^2)$ vertices in total. To see this, root the contracted tree at a weighted centroid, a node for which each branch has at most half the total weight. Such a node exists by moving into an overweight branch while one exists, which never reverses a step. Each smaller side under consideration is a descendant subtree. The maximal ones are disjoint and each contains a distinct leaf.

### Double counting distances inside bridgeless components

For two vertices $x,y$, let $d_0(x,y)$ be the number of nonbridge edges on a shortest path between them. This is the sum of distances inside components along the unique route between their nodes of the contracted tree. A shortest path cannot leave and re-enter a component via a bridge. For every component on this route, the two ends of the internal path segment compare distances to edges inside that component exactly as $x,y$ do, because the intervening bridges are mandatory. Applying the two-cut estimate from the [main proof](README.md) to the internal endpoints and summing over components gives

$$B_x+B_y\ge2d_0(x,y).$$

The cut estimate works for any orientation and does not require recomputing transmissions within components.

All but $O_\Delta(n^2/L^2)$ ordered pairs satisfy $d_0(x,y)\ge2R$. Indeed discard pairs involving an excluded vertex, pairs at distance at most $2R$, and the diagonal. For a remaining pair within one component the assertion follows from its distance. Otherwise every separating bridge is heavy, and the segments before the first bridge and after the last each have length greater than $R$ by the endpoint exclusions. Hence

$$\sum_x B_x\ \ge\ \frac1n\sum_{x,y}d_0(x,y)\ \ge\ 2nR\bigl(1-O_\Delta(L^{-2})\bigr).$$

Now $F\ge2\sum_x B_x$ proves the claimed estimate. $\square$

## Checks and remaining question

The cut bound applies separately to each nontrivial segment, including when the first or last component is the same as the source component of the chosen internal endpoint. A zero-length segment contributes zero. The size of the excluded set uses the leaf count only for light bridges. Heavy bridges may be nested arbitrarily. The midpoint argument uses only a shortest path, never uniqueness of one. The estimate concerns fixed $\Delta$, so its constants may depend on the degree cap.

The two new ingredients here are the midpoint bound on the number of short pairs and the reduction to nonbridge distances by controlling the leaf components. This half of the argument does not use a construction.
