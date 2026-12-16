# Lean proof of Gowda's Mostar index conjecture

**Kernel-checked on 2026-12-15.** The statement is [Gowda v2.0, §5, Conjecture 14](https://github.com/nathanorlandogowda/mostar-bounded-degree/blob/b762d69879cc07c1e4464c857c3a60f7514e358f/paper/paper.tex#L218-L227). The theorem [Mostar.conjecture14](Mostar.lean) proves both the proposed bound and the stronger statement that equality characterizes trees.

The assumptions are finite vertices and edges of an undirected simple graph, with a proof of connectivity. Mathlib connectivity includes nonemptiness. Each edge is an unordered pair in `G.edgeSet`. At that edge the two counts are cardinalities of sets defined by strict comparisons of ordinary graph distances. Equidistant vertices contribute to neither count. The minimum is over all vertices. The theorem includes the graph with one vertex.

[Mostar.mostar_le](Mostar/Weighted.lean) extends the bound to nonnegative real vertex weights. [Mostar.eq_iff](Mostar/Equality.lean) proves the equality characterization for strictly positive weights. [Mostar.tree_eq](Mostar/Tree.lean) gives equality for every tree even with zero weights.

## Reproduction

Lean 4.33.1 and [Mathlib at 0df444a](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474) are pinned. With an existing prebuilt Mathlib dependency tree at that commit, run the following from this directory. The argument is the directory containing `mathlib` and its sibling packages.

```sh
./verify.sh /path/to/project/.lake/packages
```

The check uses a fresh temporary directory for all local proof objects, one thread, and warnings as errors. It leaves the dependency tree untouched. That is the route used for [lean-check.txt](lean-check.txt). A standalone Lake project is also provided for obtaining dependencies on a fresh checkout.

```sh
lake update
lake exe cache get
LEAN_NUM_THREADS=1 lake build
./verify.sh
```

The kernel reports only the standard axioms `propext`, `Classical.choice`, and `Quot.sound`. No topology-specific assumption, finite table, unproved subgoal or external decision procedure is admitted.

## Formal argument

This formalization uses the oriented cost and level cuts from the [project proof](../README.md). The lead agent suggested projecting balls onto a bridge tree. I replaced tree construction with a minimization over maps on the original vertices. Both the map argument and the equality test below were developed in this project. Background and the status search appear in [the research log](../LOG.md). Formal verification checks the mathematical claim and does not establish priority.

1. **[Cuts](Mostar/Cuts.lean).** For each oriented edge from $u$ to $v$ charge $1+d(x,v)-d(x,u)$ to $x$. Write $b_x$ for its total, twice the budget in the project proof. Count thresholds crossed by $d(x,z)+d(x,y)-d(y,z)$. All $2d(x,y)$ thresholds separate $x$ and $y$. A sole crossing forces all shortest paths across that cut through its endpoints. Call such a distance decomposition a gate. If a shortest path from $x$ to $y$ visits $p,q$ in order and no gate separates $p,q$, another $2d(p,q)$ crossings are necessary. Thus $b_x+b_y$ is at least $2d(x,y)+2d(p,q)$.
2. **[Projection](Mostar/Projection.lean).** Among maps $f$ with $2d(x,f(x))≤b_x$ and the preceding path property for distinct images, minimize the sum of all distances between images. Start with the identity. If a gate splits the image, moving all images on one side onto the opposite gate endpoint decreases this sum and preserves the path property. Both possible moves must violate a radius. The two witnesses and the pair bound imply $d(x,u)+d(x,v)≤b_x$ for every $x$, where $u,v$ are the adjacent gate endpoints. If no gate splits the image, minimize $b_y-2d(y,f(y))$. The stronger pair bound gives the same conclusion with $u=v=f(y)$.
3. **[Weighted sum](Mostar/Weighted.lean).** The weighted sum of charges is least when each edge points to the endpoint with at least as much strictly closer weight. Its minimum is total weight times edge count minus the weighted Mostar index. The preceding two-center estimate gives the bound after summation.
4. **[Trees](Mostar/Tree.lean).** Orient toward a minimum-transmission vertex. Its budget is zero. Moving across a bridge changes only that edge's charge, by at most two. A shortest walk proves the reverse bound.
5. **[Converse](Mostar/Equality.lean).** With positive weights, equality forces each two-center bound to be exact. Distinct adjacent centers are impossible because their edge costs two at its tail. For a single center, the budget there is zero. If two edges had the same tail, both would cross the first level cut from that tail toward the center, forcing strict inequality. Hence edge tails inject into the vertices other than the center. The connected edge-count characterization gives a tree.

The formalized claim concerns the general Mostar inequality and equality characterization. It makes no claim about the separate bounded-degree asymptotic question.
