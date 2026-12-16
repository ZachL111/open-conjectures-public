# Elliptic Sombor extrema with a prescribed count of maximum-degree vertices

[Combined paper (PDF)](../elliptic-trees/elliptic-trees.pdf) · [LaTeX](../elliptic-trees/main.tex) · [Stronger fixed-degree rule](../elliptic-trees/README.md)

**Candidate solution of Problem 2.1.2, 2026-12-15.** [Ali, Gutman, Réti, Albalahi and Hamza, Discrete Math. Lett. 17 (2026), p. 104](https://doi.org/10.47443/dml.2026.056) ask for both extrema over trees of fixed order with a specified number of maximum-degree vertices. We give explicit rules when that number is fixed. The surrounding survey text and [Ahmad and Gutman's molecular-tree result](https://pisrt.org/psrpress/j/odam/2025/2/sharp-bounds-on-elliptic-sombor-index-of-molecular-trees-with-given-number-of-vertices-of-given-maximum-degree.pdf) motivate also treating the interpretation in which the degree itself is prescribed. In that version the minimum uses a finite rule over smaller trees in one range, detailed [separately](FIXED.md). Independent review is pending.

For a tree $T$ of order $n$, put

$$F(x,y)=(x+y)\sqrt{x^2+y^2},\qquad I(T)=\sum_{uv\in E(T)}F(d_u,d_v).$$

We use $r$ for the number of vertices attaining maximum degree $D$. For $n=1,2$ there is just one tree, with $r=n$. For $n\ge3$, either $r=n-2$ and the tree is a path, or $1\le r\le\lfloor(n-2)/2\rfloor$. In the latter case $D$ may be any integer from 3 to $D_*:=1+\lfloor(n-2)/r\rfloor$. Indeed the total degree excess above one is $n-2$, and prescribing $r$ copies of $D$ spends $r(D-1)$ of it. The remaining $s=n-2-r(D-1)$ units can all be placed on distinct vertices of degree two.

## Maximizers

Take $D=D_*$ if only $n,r$ are specified, or use the prescribed $D\ge3$. Build a list of degrees from $r$ copies of $D$, followed by $\lfloor s/(D-2)\rfloor$ copies of $D-1$, one copy of $1+(s\bmod(D-2))$ if the remainder is positive, and ones to fill all $n$ positions.

Root a tree with this list at a vertex of degree $D$. It is a maximizer exactly when no parent of strictly higher degree has a child of strictly lower degree than a child of a lower-degree parent. To compute the value, form one list of parent slots with $D$ copies of the root's degree and $d-1$ copies of each other degree $d$, and a second list of all nonroot degrees. Sort each decreasingly, pair corresponding entries, and sum $F$ on the pairs.

**Proof.** For positive arguments, $F_x,F_{xx}>0$ and

$$F_{xy}=\frac{x^3+y^3}{(x^2+y^2)^{3/2}}>0.$$

The fixed-list greedy principle and the non-strict comparison by majorization are known, see [Zhang, Zhang, Bass and Wang, Theorems 1.1 and 2.1](https://match.pmf.kg.ac.rs/electronic_versions/Match78/n2/match78n2_307-322.pdf). We include the strict argument to classify every extremizer, including changes to the root.

A strict inversion of parent and child degrees decreases the sum compared with matching them in the same order, by integrating $F_{xy}>0$ over the corresponding rectangle. An assignment without strict inversions attains the sorted value. The sorted pairing is feasible in decreasing vertex order because the first $j$ nonleaves provide at least $j+1$ slots, so every nonroot vertex is assigned an earlier parent.

For a sorted degree list, consider raising degree $A$ by one at position $i$ and lowering $B$ by one at position $j>i$, where $A\ge B\ge2$ and the changed list stays sorted. First update the child list with old parent slots. If $i>1$, the change is nonnegative by monotonicity of $F_x$ in both coordinates. If $i=1$, only the child decrease occurs, losing at most $F_x(A,A)=2\sqrt2 A$.

Now update the parent list, provisionally keeping the old ordering of slots. One old slot of degree $B$ changes to $A+1$. Each of the $B-2$ other affected slots of degree $B$ drops to $B-1$. Pair each such drop with one old slot raised from $A$ to $A+1$. Its child degree is at least that at the dropping slot because the changed child list is still sorted. Thus each pair gives a nonnegative change by the same derivative monotonicity. The first slot changed from $B$ to $A+1$ gives a strict gain. In the root case, at least $A-(B-2)\ge2$ raised slots remain unpaired, each gaining at least $2A$ since $F_x(x,y)\ge2x$ by $\sqrt{x^2+y^2}+x^2/\sqrt{x^2+y^2}\ge2x$. This covers the possible root loss. Sorting the updated parent slots can only increase the sum.

Our proposed list majorizes every admissible list. Before the packed excess is exhausted it fills each position to its cap, $D-1$ units for the first $r$ and $D-2$ for later positions. These caps also dominate the corresponding caps for any smaller maximum degree. Afterward its prefix includes all $n-2$ excess units. To see that unit transfers suffice, take the first differing position of the current list and raise it. Decrease the entry where the prefix excess of the target over the current list first returns to zero. The recipient starts below its target and the donor above its own. The donor must end a run of equal degrees, or the next prefix difference would be negative. The new list remains sorted and majorized by the target. Repetition reaches the target, strictly improving the sorted value at every step. Intermediate lists need only be tree degree lists. $\square$

## Minimizers when only the count is fixed

In the nonpath range all minimizers have $D=3$. For $r=1$, take a star with three leaves and place all $s=n-2-2r$ degree-two vertices on a single edge. For $r\ge2$, choose any tree on the $r$ distinguished vertices of maximum degree at most three and fill their degrees to three with leaves. Subdivide exactly $\min(s,r-1)$ distinct edges between distinguished vertices, distributing all $s$ subdivisions among those edges, each chosen edge at least once. These are exactly the minimizers.

**Proof.** Dividing $I$ by $\sqrt2$, an edge contributes at least $(x+y)^2/2\ge4(x+y)-8$. Summing and using $\sum d_v^2=4n-6+\sum_{d_v\ge3}(d_v-1)(d_v-2)$ gives

$$I(T)/\sqrt2\ \ge\ 8n-16+4\sum_{d_v\ge3}(d_v-1)(d_v-2).$$

If $D\ge4$ this is at least $8n-16+24r$. For a comparison tree of maximum degree three, suppress the two-valent vertices. There are $r-1$ edges of type $(3,3)$ and $r+2$ of type $(3,1)$, contributing respectively $18$ and $4\sqrt5<9$ each in normalized units. Inserting a degree-two vertex on an edge $xy$ costs exactly $F(2,2)=8\sqrt2$ plus

$$F(x,2)+F(2,y)-F(x,y)-F(2,2).$$

The extra cost is strictly negative on $(3,3)$ and strictly positive on $(3,1)$ by $F_{xy}>0$, and zero on already subdivided edges. The positive extra cost on $(3,1)$ is less than $\sqrt2$ by substitution. The proposed trees thus give $I/\sqrt2\le18(r-1)+9(r+2)+8s+1=8n-15+11r$, strictly better than any $D\ge4$. The signs of the extra costs then force exactly the stated subdivisions. $\square$

## Status and tests

The [fixed-degree supplement](FIXED.md) gives additional minimum results. The rules apply only to feasible parameter sets. Run `python3 check.py` and compare with [check.txt](check.txt). Every Prüfer word for orders three through eight was decoded. For every nonpath tree the code tested both prescribed $n,r$ and prescribed $n,r,D$, including the equality rules. It compared sums of square roots by grouping equal squarefree parts and certifying strict gaps by integer square-root intervals. See [research record](LOG.md) for sources and scope.
