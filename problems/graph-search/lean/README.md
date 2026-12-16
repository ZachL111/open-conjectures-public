# Sharp ratio for the previously refuted Graffiti.pc 422b inequality

**Lean kernel check passed on 2026-12-15.** The [original database](https://www.uhd.edu/academics/sciences/mathematics-statistics/wowii/) asks for a universal inequality. [An earlier counterexample family](https://gist.github.com/siddhantdubey/22f22a7a23db5174ee59e32eaa8724aa) already disproves it. The question of the exact worst ratio at every order, the double-star construction and the idea of finding a maximum-degree vertex missed by two centers come from this project's [research note](../README.md). Its status search addresses priority. The Lean proof below extends the upper bound to disconnected graphs and removes the parity split. Formal verification does not establish novelty.

For a finite nonempty simple graph $G$ of order $n$, write $M$ for the vertices of maximum degree and $Q=V(G)\setminus M$. Put $a=\alpha(G[M])$, $s=\gamma(G[Q])$ and $i$ equal to the minimum cardinality of a maximal independent set of $G$. [Graffiti.sharpRatio](Ratio.lean) proves

$$\frac{i}{a+s^2}\le\max\left\{1,\frac{p}{5}\right\},\qquad p=\left\lfloor\frac{n-2}{2}\right\rfloor,$$

with equality attainable by a connected graph at every order. Natural subtraction is truncated at zero for $n=1$. [Graffiti.firstFailure](Ratio.lean) proves that a connected graph violating $i\le a+s^2$ exists at order $n$ exactly when $n\ge14$.

## Formal argument

1. [Basic](Ratio/Basic.lean) uses Mathlib's simple graphs, maximum degrees and maximal independent sets. It takes the maximum size of an independent subset of $M$ and the minimum size of a subset of $Q$ dominating all of $Q$, using the original adjacency relation on both subsets. Every independent set extends to a maximal one by finite maximization.
2. [Start](Ratio/Start.lean) bounds the size of an extension by excluding all neighbors of the starting set. At most $a$ members lie in $M$. With maximum degree $\Delta\le2$, every minimum dominating set of $G[Q]$ is independent. Otherwise one endpoint of an edge in the set can be removed since it has no other neighbor. This replaces the path or cycle case of the original argument.
3. [Pair](Ratio/Pair.lean) treats an adjacent dominating pair $x,y$ in $Q$. It proves $i\le a+1$ or $i<a+p$. Suppose both assertions fail and put $k=i-a$. Then $k\ge2$, $i\ge k+1$ and $n\le2k+3$. Starting with $x$ gives $k\le |Q\setminus N(x)|\le |N(y)|<\Delta$. Starting with a maximum-degree vertex gives $i+\Delta\le n$. Thus $|N(x)\cup N(y)|\le2\Delta-2<n$. Choose $z$ outside that union. The pair dominates $Q$ and is adjacent, so $z\in M$. Starting with $z,x$ forces some $u\in Q$ other than $x$ to miss both of them, since otherwise the extension has size at most $a+1$. Hence $u$ neighbors $y$. Starting with $z,y$ now excludes $N(z)$ and two further distinct vertices $x,u$. This gives $n\ge i+\Delta+2\ge2k+4$, a contradiction.
4. [Upper](Ratio/Upper.lean) converts these facts to the scaled inequality $5i\le\max(5,p)(a+s^2)$. An independent dominating set of size $s$ in $Q$ gives $i\le a+s$. The remaining case beyond the pair has $s\ge3$ and $\Delta\ge3$, so $a+s^2\ge10$ and $i\le n-3\le2p$.
5. [Frame](Ratio/Frame.lean) constructs the double star with an extra vertex on any given finite vertex type when $p>5$. [Example](Ratio/Example.lean) proves $a+s^2\le5$ and $i\ge p$ directly. The upper bound then forces equality. For $p\le5$ the complete graph suffices.

## Reproduction

This project pins Lean 4.33.1 and [Mathlib at 0df444a](https://github.com/leanprover-community/mathlib4/tree/0df444a360eaa60ab8c11dca51a86af692955474). The [recorded check](lean-check.txt) used an existing prebuilt dependency directory containing Mathlib and its sibling packages. From this directory run

```sh
./verify.sh /path/to/project/.lake/packages
```

The script creates fresh local proof objects, uses a single thread, treats warnings as errors and leaves the dependency tree unchanged. Lean reports only the standard axioms `propext`, `Classical.choice` and `Quot.sound`. All proof code was written for this project. To obtain the dependencies independently on a fresh checkout, use the standalone Lake project.

```sh
lake update
lake exe cache get
LEAN_NUM_THREADS=1 lake build
./verify.sh
```
