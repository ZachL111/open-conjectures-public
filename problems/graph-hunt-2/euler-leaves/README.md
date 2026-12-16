# Minimum Euler–Sombor index with a prescribed number of leaves

[Paper (PDF)](euler-leaves.pdf) · [LaTeX](main.tex) · [Exact solver](solver.py) · [Threshold checks](thresholds.py)

**Candidate constructive solution of Problems 3.1.5 and 3.1.1, 2026-12-15.** [Ali, Gutman, Réti, Albalahi and Hamza, 2026, p. 109](https://doi.org/10.47443/dml.2026.056) ask which connected simple graphs of fixed order $n$ with exactly $k$ leaves minimize

$$I(G)=\sum_{uv\in E(G)} f(d_u,d_v),\qquad f(x,y)=\sqrt{x^2+xy+y^2}.$$

The same survey, Theorem 3.1.5, credits [Su and Deng](https://match.pmf.kg.ac.rs/electronic_versions/Match95/n1/match95n1_179-192.pdf) with the tree minimum for $3\le k\le\lfloor(n+2)/3\rfloor$. The tree rule below also addresses the complementary range $\lfloor(n+2)/3\rfloor<k\le n-2$ asked in Problem 3.1.1. This is also the minimum half of [Khanra and Das, problem (3)](https://match.pmf.kg.ac.rs/electronic_versions/Match94/n2/match94n2_525-548.pdf#page=22) for $n\ge3$. We give a structural rule through mean internal degree 16, a strictly convex search for very few internal vertices, and an exact recursive characterization for all remaining parameters. The latter is an algorithmic answer. Independent review and priority checks are pending.

## Reduction to trees

For $n\ge3$ and $2\le k\le n-1$ **all minimizers are trees**.

Deleting an edge while retaining connectivity strictly reduces $I$ since $f$ is positive and increasing. A spanning tree retains all original leaves. If it has too many leaves, choose a leaf $x$ and a vertex $u$ of degree at least three. Such a vertex exists while the leaf count exceeds $k\ge2$. Move an edge $uz$ off the $u$–$x$ path to $xz$, where $z$ is a neighbor other than the first step toward $x$. This gives a tree with one fewer leaf. The moved edge strictly decreases in weight. The remaining edges at $u$ together lose at least one in weight, since

$$\tfrac12<f_x(x,y)=\frac{2x+y}{2 f(x,y)}<1\qquad(x,y>0).$$

The old leaf edge gains less than one when the leaf's degree goes up. If that edge also touches $u$, change the two arguments in succession. Thus $I$ strictly drops at each step, proving the reduction.

Write $p=n-k$ and $M=2n-2-k$. The $p$ nonleaves have degrees at least two summing to $M$. Let $q=M/p=2+(k-2)/p$.

## Shape at given degrees

For any proposed list of internal degrees at least two with sum $M$, append the $k$ ones, sort in decreasing order and root at a vertex of maximum degree. Use the following rule for the edges.

> If a parent of strictly higher degree and a parent of strictly lower degree are compared, every child of the former must have degree at least that of every child of the latter.

Exactly the trees obeying this rule minimize for the given degree list. The fixed-list greedy optimum is known for de-escalating functions, see [Zhang, Zhang, Bass and Wang, Theorem 1.2](https://match.pmf.kg.ac.rs/electronic_versions/Match78/n2/match78n2_307-322.pdf#page=4). Here is a direct proof including ties. Make an ordered list of parent slots, one per child, hence $d$ copies of the root degree and $d-1$ copies of each other degree $d$. Pair them in decreasing order with the descending list of nonroot degrees. This minimizes the sum even among arbitrary pairings, since $f_{xy}=-3xy/(4f^3)<0$ makes any strict inversion improvable by swapping. Pairings without strict inversions give the same sum. In decreasing vertex order this assignment is feasible. The first $j$ internal vertices have at least $j+1$ slots, so the parent assigned to each nonroot internal vertex precedes it. The leaves follow all internal vertices. This constructs a tree and proves necessity and sufficiency. Write $C$ for this sorted-pair sum as a function of the internal degree list.

## Sharp departure from balanced degrees

For $q\le15$ all optimal internal degrees are as equal as possible. For $15<q\le16$ set $r=M-15p$. When $r<15$ take $t=0$. Otherwise set

$$t=\max\left(0,\min\left(\left\lfloor\frac{p-2}{16}\right\rfloor,\left\lfloor\frac{15r+2-p}{14}\right\rfloor,\left\lfloor\frac{r+3}{17}\right\rfloor\right)\right).$$

Use $t$ copies of 17, $r-2t$ of 16 and $p-r+t$ of 15. This list is forced. In particular the first order at which balancing fails is **269**, at 251 leaves. The full proof is in [the paper](euler-leaves.pdf), §§3–5. The older, simpler bound below is retained as a first derivation. The new step chooses a vertex of degree at most one among the vertices of maximum degree and then tracks how the first segments of the two sorted lists overlap. Run `python3 -B thresholds.py` and compare with [thresholds.txt](thresholds.txt).

## Initial degree rule for $q\le14$

Every minimizer has its internal degrees equal to $\lfloor q\rfloor$ and $\lceil q\rceil$ in the multiplicities determined by their sum. Thus the shape rule above gives all extremizers and $C$ is the minimum value. When $p=1$ the star is forced regardless of $q$.

**Proof.** Suppose the largest and smallest internal degrees are $a,b$ with $a\ge b+2$. Choose corresponding vertices $u,v$ and transfer an edge $uz$ off the $u$–$v$ path to $vz$. The leaf count is unchanged. For each of the $a$ original edges at $u$, the drop in its corresponding weight is at least $f(a,a)-f(a-1,a)$, counting the new edge as the replacement of $uz$. Indeed the other endpoint has degree at most $a$, marginal increases decrease in the other argument, and the new degree $b+1$ at $v$ is at most $a-1$. If $uv$ is an edge first decrease $u$'s argument.

Among the original $b$ edges at $v$, one goes toward $u$ and has a nonleaf at the other end of degree at least $b$, even after $u$'s decrease. Their total increase is at most $b-1+f(b+1,b)-f(b,b)$. Put $\alpha=\sqrt3/2$. Since $f(t,t+1)^2=3(t+1/2)^2+1/4$, the net drop is bounded below by

$$a\alpha-(b-1)-\alpha-\frac{a/(a-1/2)+1/(b+1/2)}{8\sqrt3}.$$

This uses $\sqrt{r^2+1/4}\le r+1/(8r)$ for $r>0$. For $2\le b\le13$ and $a\ge b+2$ the bound is at least

$$14\alpha-12-\frac{8/7+2/5}{8\sqrt3}>0.$$

Indeed the linear part is smallest at $b=13$ after substituting $a=b+2$, and $a\ge4$. When $q\le14$ any nonconstant list has $b\le13$. Thus a gap of two or more forces an improvement, proving the claim.

## Few internal vertices

When $p\ge2$ and $q>p-2$, consider each integer $a$ from $\lceil q\rceil$ through $k$. Take one copy of $a$ and balance the remaining $p-1$ degrees as evenly as possible with sum $M-a$. Keep exactly the lists giving the smallest $C$ and apply the shape rule. Proposition 5 of the paper proves strict discrete convexity in $a$, allowing binary search. This suffices because $a\ge p-1$ lets the root accept all other internal vertices. The sorted-pair sum for fixed $a$ becomes

$$(a-p+1)f(a,1)+\sum_{i=2}^p \big((d_i-1) f(d_i,1)+f(a,d_i)\big).$$

The summand is strictly convex in $d_i\ge2$ by direct differentiation. Hence smoothing any pair of the other degrees that differ by at least two improves the sum. The upper bound $a\le k$ follows from $M-2(p-1)=k$.

**Why the balanced rule cannot just be extrapolated.** At $(n,k)=(272,254)$ the 18 uniform internal degrees 16 give $272\sqrt3+254\sqrt{273}$. A 17-center with 16 neighbors of degree 16 and one of degree 15, filled out by leaves, gives $16\sqrt{817}+\sqrt{769}+240\sqrt{273}+14\sqrt{241}$, strictly less. This comparison is certified in the tests below.

## Recursive characterization for arbitrary parameters

Here is a finite rule yielding every minimizer, including when the two preceding degree shortcuts do not apply. Use the tree induced by the nonleaves, called the core. Label each core vertex by its degree $d$ in the full tree. Any core tree with labels $2\le d\le k$ summing to $M$ and core degrees at most their labels gives a tree of the right kind by filling each deficit with leaves. The number of leaves added is $M-2(p-1)=k$. Conversely every tree under consideration arises this way. Its cost is the sum of vertex terms $h(d)=d f(d,1)$ and core edge terms $g(d,u)=f(d,u)-f(d,1)-f(u,1)$.

Define $F(j,y,u)$ as the smallest cost for a rooted core branch of size $j$, label sum $y$, root label $u$ and one slot reserved for its parent. The edge to that parent is excluded. Let $H(d,j,y,t)$ be the cost of a forest of exactly $t$ branches of total size $j$ and label sum $y$ attached to a parent labeled $d$, including the $t$ attachment edge terms. Use infinity for impossible entries and $H(d,0,0,0)=0$ as the only finite empty forest.

$$F(j,y,u)=h(u)+\min_{0\le t\le\min(j-1,u-1)} H(u,j-1,y-u,t).$$

For $t>0$,

$$H(d,j,y,t)=\min_{i,z,u}\big(F(i,z,u)+g(d,u)+H(d,j-i,y-z,t-1)\big),$$

taking $1\le i\le j$, $0\le z\le y$, $2\le u\le k$. Compute $F$ before $H$ at the same size, and sizes in increasing order. The desired value is

$$\min_{2\le d\le k,\ 0\le t\le \min(p-1,d)}\big(h(d)+H(d,p-1,M-d,t)\big).$$

**All minimizers** are obtained by retaining every tying choice at each minimum starting from this last expression, attaching each selected forest to its parent and filling deficits with leaves. Forget root and child order. Decomposing any labeled rooted tree into its first child branch and remaining forest proves these recurrences by induction on size. A nonminimal subchoice can be replaced without affecting its parent label, its size or its contribution to the total label sum. Conversely every minimizing choice assembles to the displayed value. There are $O(n^4)$ table entries and $O(n^7)$ arithmetic and comparison operations suffice before enumerating ties. This is a real-arithmetic operation count, with no assertion of polynomial bit complexity for exact radical comparisons.

The implementation can narrow the label interval. If $a\ge b+2$, the transfer argument already gives a total loss at $u$ of at least $a\alpha-a/(8\sqrt3(a-1/2))>0.866a-0.09$, against an increase less than $b$ at $v$. Thus in a minimizer $b>0.866a-0.09$. A nonconstant list also has $a\ge\lfloor q\rfloor+1$ and $b\le\lceil q\rceil-1$. The program includes the balanced list in addition to the interval from these bounds.

## Zero or one leaf and small orders

For $n\ge3$ and $k=0$, the cycle is the unique minimum since every degree is at least two and there are at least $n$ edges.

With one leaf, $n\ge4$ and $m\ge n$. Since $f(x,y)\ge\alpha(x+y)$, any graph with $m\ge n+1$ has index at least $\alpha\sum d_v^2\ge 4\alpha(n+1)^2/n$. This exceeds the value $2f(3,2)+f(3,1)+(n-3)f(2,2)$ attained by a cycle with one direct leaf, by substitution. At $m=n$ the degree sum forces a unique vertex of degree three and all remaining nonleaf degrees two, so the graph is a cycle with one attached path. For attachment length at least two the index drops by $f(3,1)+f(2,2)-f(3,2)-f(2,1)>0$ by the negative mixed derivative. Thus all such graphs with attachment length at least two minimize when $n\ge5$. At $n=4$ only the direct attachment is possible. The singleton and the two-vertex edge are forced for $(1,0)$ and $(2,2)$ respectively.

## Verification

Run `python3 -B solver.py 272 254` for an exact value in squarefree radicals or `python3 -B check.py` for [the finite tests](check.txt). The numerical implementation returns a minimum, with one witness core in the recurrence. The mathematical tie rule above specifies the full family. See [LOG.md](LOG.md) for derivation, references and limitations.
