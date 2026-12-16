# A shorter error term by grouping levels from the bottom

**Candidate improvement, 2026-12-15.** This is a modification of this project's [parallel trees](CONSTRUCTION.md). Keep the graph, height and branch arguments there. Change only the choice of which links receive separators. Write $b=\Delta-1$ and $L=\log_b n$. The resulting error is $O_\Delta(n\log L)$ on both sides of the proposed asymptotic formula.

Fix $H=\lceil\log_b((b-1)n+1)\rceil+1$ before choosing $t$. For each internal node of depth $d$, assign the unique power of two $s$ such that

$$s\le H-d<2s.$$

All $1\le t\le n$ are covered, since the node of zero-based breadth-first index $i$ has depth $\lfloor\log_b((b-1)i+1)\rfloor$. Put a separator on exactly those internal links where the two powers differ. This decision depends only on $n,\Delta$ and the index, so adding one internal node still increases the order by a bounded positive amount. Choose the largest feasible $t$ as before. There are at most $1+\lfloor\log_2 H\rfloor$ distinct bands along a route.

The important change is to sum the cost of the exceptional cells over sources. A band for $s$ runs from depth $p=\max(0,H-2s+1)$ to depth $q=H-s$. Each cell in that band is rooted at depth $p$ and has at most $O_\Delta(b^{q-p})$ internal nodes. The same bound holds for its edges and vertices, including all incident separators, links and leaf blocks. There are at most $b^p$ such cells. Each source has only its containing cell exceptional, or the two incident cells if it is in a separator. Hence all exceptional charges for one band together number at most

$$O_\Delta(b^p b^{2(q-p)})=O_\Delta(b^{2q-p})=O_\Delta(b^{H-1})=O_\Delta(n).$$

Here $p\ge H-2s+1$ also covers the band truncated at the root. The previous off-route argument was local and made no use of equal spacing. Summing the exceptional costs and the $O_\Delta(\log H)$ ancestor separator costs per source, and charging at most two ordinary links per ancestor level, gives at most $2nL+O_\Delta(n\log L)$ disagreements in total. Each disagreement costs two in the Mostar lower estimate. Bounded padding and the two missing degrees cost $O_\Delta(n)$. With [the opposite bound](BOUNDED.md), this gives

$$\max_G\mathrm{Mo}(G)=\frac{\Delta}{2}n^2-4n\log_{\Delta-1}n+O_\Delta(n\log\log n).$$

This argument counts all orders and treats fixed $\Delta\ge3$. It uses a new schedule within this project. No claim of historical priority has been established.
