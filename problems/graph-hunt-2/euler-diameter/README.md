# Maximizing the Euler–Sombor index at fixed order and diameter

[Paper (PDF)](euler-diameter.pdf) · [LaTeX](main.tex) · [Finite checks](check.py)

**[Lean-verified solution](lean/) of the maximum part of Problem 3.1.6(i), 2026-12-15.** A [companion paper](../euler-minimum/) treats the minimum at large diameter. Independent review and priority confirmation are pending.

[Khanra and Das, 2025, p. 546, open problem (1)](https://match.pmf.kg.ac.rs/electronic_versions/Match94/n2/match94n2_525-548.pdf#page=22) ask for both extrema at prescribed diameter. [Ali, Gutman, Réti, Albalahi and Hamza, 2026, Problem 3.1.6(i), p. 109](https://doi.org/10.47443/dml.2026.056) make the order constraint explicit. We treat their maximization question for connected finite simple graphs.

## Claim and extremal value

Fix $n\ge2$ and $1\le d\le n-1$. For any $0\le\lambda<2$ let

$$f(x,y)=\sqrt{x^2+\lambda xy+y^2},\qquad I_\lambda(G)=\sum_{uv\in E(G)} f(\deg u,\deg v).$$

At $\lambda=1$ this is the Euler–Sombor index and at $\lambda=0$ the ordinary Sombor index. Up to isomorphism the unique maximizer at order $n$ and diameter $d$ is the following graph.

* If $d=1$, take $K_n$. Its value is $\binom n2 f(n-1,n-1)$.
* If $d\ge2$, start with the path $v_0,\ldots,v_d$. Replace $v_i$ with a clique of size $s=n-d$ and make every member adjacent to both former neighbors. Use $i=1$ when $d=2,3$ and $i=2$ when $d\ge4$. Reversing the path gives the same graph.

For $d\ge2$, set $D=s+1$. The value is

$$\binom{s}{2}f(D,D)+H(i-1)+H(d-i-1),$$

where

$$H(r)=\begin{cases}
s f(D,s), &r=0,\\
s f(D,D)+f(D,1), &r=1,\\
s f(D,D)+f(D,2)+(r-2)f(2,2)+f(2,1), &r\ge2.
\end{cases}$$

If singleton graphs are allowed, the only graph at order one has diameter zero and index zero.

## Proof

The cases $d=1$ and $d=n-1$ force the complete graph and the path respectively. Assume henceforth $d\ge2$ and $s\ge2$.

### Reduction to complete layers

Fix a diametral pair and partition the vertices into distance layers $0,\ldots,d$ from one endpoint. Every edge lies inside one layer or between consecutive layers. Add all missing edges of those types. This keeps diameter $d$ since the original endpoints are still at least $d$ steps apart. Adding an edge strictly increases the index, since $f$ is positive and strictly increasing on the positive quadrant. Thus any maximizer already has all those edges. Its last layer must be a singleton too. Otherwise place all but one of its vertices in the penultimate layer and complete the layers again. This keeps every existing edge and adds edges to layer $d-2$ with diameter unchanged.

Let $a_j$ be the layer sizes, with $a_0=a_d=1$, taking missing outside sizes as zero. Every layer-$j$ vertex has degree $q_j=a_{j-1}+a_j+a_{j+1}-1$. The objective is

$$\sum_{j=0}^d\binom{a_j}{2} f(q_j,q_j)+
\sum_{j=0}^{d-1}a_ja_{j+1}f(q_j,q_{j+1}).$$

### Concentrating the excess in one layer

Suppose two nonconsecutive layers $i,j$ both have size greater than one. Hold their total fixed and vary $a_i$ continuously between one and that total minus one. Treat the objective above as a function on this interval.

The function $f$ is a norm from a positive definite quadratic form, hence convex along affine segments. A term with constant multiplicity is therefore convex. At layer $i$ itself the internal term is a positive constant times $a_i(a_i-1)(a_i+c)$ with $c=a_{i-1}+a_{i+1}-1\ge1$, so it is strictly convex for $a_i\ge1$. The same holds at $j$. In a cross term incident to layer $i$, the other layer size is fixed. The two degree arguments as functions of $a_i$ have slopes one and either one or zero. A zero slope occurs for the shared neighbor when $|i-j|=2$. Thus the weight is a convex increasing function of $a_i$, and multiplying by $a_i$ preserves convexity, as is seen by differentiating twice. The same reasoning in $a_j$ applies at $j$, and $a_j$ is affine in $a_i$. Consequently the whole expression is strictly convex. Some endpoint has a strictly larger value, contradicting maximality. All endpoint choices still have positive integer sizes.

The only remaining possibility with two enlarged layers is an adjacent pair. Their two outside neighbors are singletons. The enlarged layers together induce a clique and all its vertices have degree equal to the sum of the two sizes. Its internal contribution is constant under a transfer between the two layers. Each of the two exterior links has contribution of the form $x f(C,x+c)$ in its incident enlarged size $x$, with $C$ fixed. This is strictly convex because $f$ is convex and strictly increasing with positive derivative in the second argument. All other terms have constant multiplicities and affine degree arguments. Strict convexity again rules out an interior maximum.

### Location of the clique

Exactly one layer has size $s$. Counting the edges on either side gives the displayed formula for $H$. Since the two tail lengths sum to $d-2$, it suffices to compare $J(r)=H(r)-r f(2,2)$. It is constant for $r\ge2$, and

$$J(1)>J(2)>J(0).$$

Indeed,

$$J(1)-J(2)=f(2,2)-f(2,1)-\big(f(D,2)-f(D,1)\big)>0$$

because $D\ge3$ and $f_{xy}(x,y)=(\lambda^2-4)xy/(4 f(x,y)^3)<0$. Also,

$$J(2)-J(0)=s\big(f(D,D)-f(D,s)\big)+f(D,2)+f(2,1)-2f(2,2)>0.$$

The first term is positive. For the rest, $f(x,y)\ge \sqrt{2+\lambda}(x+y)/2$ follows by squaring. Apply this to $(D,2)$ and $(2,1)$ and use $D\ge3$.

For tail sum zero or one there is just one unordered choice. For sum two the optimum is $(1,1)$, and for larger sums it is $(1,d-3)$, uniquely up to reversal. This proves both the value and the characterization. $\square$

## Extension in the paper

Theorem 2 of the paper replaces the quadratic norm by any positive symmetric edge weight increasing strictly in each coordinate and discretely convex along rows, columns and both diagonals. The proof uses the product rule for forward differences. The only variable with three or more position choices is the location of the enlarged clique. For diameter at least six and a genuine enlargement, the sign of $f(2,2)-f(2,1)-f(D,2)+f(D,1)$ completely determines those choices. Thus the elliptic Sombor index and the linear endpoint of the family have different sets of maximizers. The definition of the elliptic weight comes from [Ali et al., p. 102](https://www.dmlett.com/archive/v17/DML26_v17_pp101-112.pdf#page=2).

## Research record and checks · 2026-12-15

* The statement and Euler weighting come from the two cited papers. [Sekar et al., 2026](https://match.pmf.kg.ac.rs/electronic_versions/Match95/n3/match95n3_759-776.pdf) treat maximization for **unicyclic** graphs. The survey also catalogs tree cases. [Filomat 40 (2026), 1513–1539](https://www.pmf.ni.ac.rs/filomat-content/2026/40-4/40-4-23-175.pdf) treats ordinary Sombor maximization for **bipartite** graphs. The layer-completion observation follows directly from distances and is standard. The two-stage convexity argument and the tail comparison above were derived here. The order of the two stages matters because adjacent transfers in the presence of unequal outside layers need not have constant clique contributions.
* Searches included “Euler Sombor”, “Euler–Sombor”, “EUSO”, “maximum Sombor index”, “3.1.6”, “BID indices”, “given diameter”, “clique path”, “connected graphs”, “extremal” and 2026 variants. No broader result, direct prior solution or applicable erratum was located in the indexed material checked. This cannot establish priority.
* Run `python3 check.py` and compare with [check.txt](check.txt). All 27,475 connected labeled graphs on two through six vertices and 8,190 complete layer chains with first layer singleton on three through fourteen vertices passed at $\lambda=0,1,2$ and for the elliptic weight. Each edge set in the first range and each composition of the last $n-1$ vertices in the second is represented by its binary mask. Scores are computed from actual edges. Strict inequalities are certified by integer square-root intervals and equalities by sums of like radicals. For identifying maximizers the checker uses sizes of actual distance layers and saturation of the edge count. The code was written here. These are finite self-tests only.
* A second proof pass confirmed that the shared neighbor when moving layers are two apart has constant degree. The quadratic family was [checked from the actual graph predicate in Lean](lean/Euler.lean). The extension to general weights remains a candidate. The minimum at fixed diameter needs a different method because adding edges increases this index.

Additional searches for elliptic Sombor, convex degree-based indices, four-direction convexity, prescribed order and diameter, and layer chains did not locate the general location criterion. The bipartite paper by [Bašić et al.](https://doi.org/10.2298/FIL2604513B) also uses distance layers and convex optimization in its own setting.
