# Superpolynomial chromatic numbers for congruent ball packings

For a finite set $P \subset \mathbb R^d$ of at least two distinct points, $G(P)$ has vertex set $P$ and joins pairs at the smallest positive distance. For a graph $G$, let $\alpha(G)$ be its independence number and let $\chi_f(G)$ and $\chi(G)$ be its fractional and ordinary chromatic numbers.

**Theorem.** For every real $\varepsilon>0$ there is $d_0$ such that for every integer $d\ge d_0$ there is a finite set of unit vectors $P\subset\mathbb R^d$ of minimum distance one satisfying

$$
\chi(G(P))\ \ge\ \chi_f(G(P))\ \ge\
\frac{|P|}{\alpha(G(P))}
\ \ge\
\exp\!\left(\left(\frac14-\varepsilon\right)\frac{(\log d)^2}{\log\log d}\right).
$$

Here logarithms are natural. The graph is also the minimum Hamming distance graph of a binary constant-weight code of length at most $d$. At most $O((\log d)^3/(\log\log d)^2)$ distinct positive distances occur.

Balls of radius $1/2$ centered at $P$ form a packing with contact graph $G(P)$. They can all touch an additional ball of the same radius centered at the origin. Thus even within this class there is no polynomial upper bound on the chromatic number in terms of $d$.

This rules out the polynomial possibility in [Chen's question](https://mathoverflow.net/q/184908). It leaves open the optimal growth rate and whether a lower bound of $\exp(d^\delta)$ holds for some fixed $\delta>0$. The binary code need not be linear.
