# Minimum consensus times under a degree cap

**Candidate follow-up, 2026-12-15.** [Paper](capped-consensus.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Output](check.txt)

On a connected simple graph of order $n$ with all initial labels distinct, choose a vertex uniformly and a uniform neighbor at each update. Let $D$ cap the maximum degree. For $3\le D\le n-1$ put $a=n/D$ and $L=\log n$. The smallest expected number of updates, counting all attempted copies, has the following proposed orders.

| Rule | Minimum |
|---|---|
| The neighbor copies the vertex | $\Theta(n(a+L^3/\log^2(2+L^3/a)))$ |
| The vertex copies the neighbor | $\Theta(n(a+L))$ |

Both have order $n^3$ at cap two. The estimates persist for uniform random placements and the worst placements when no label occupies more than a fixed fraction below one of the vertices. The exact minimizing graphs remain unknown here.

## Derivation and sources, 2026-12-15

* [Brewster et al., Table 1 and Discussion](https://arxiv.org/pdf/2503.09841#page=17) pose the unrestricted problem. The cap is our own extension. The [companion paper](../consensus/) gives the stationary collision test, the high-degree survival test and geometric layers. Keeping the factor $n/D$ in the survival norm makes the birth–death lower bound adapt to the cap.
* Applying the original pair estimate directly to all starting pairs charges an extra logarithm when the reversible mass is large. Theorem 2 separates the relaxation and typical target times. It applies a killed product estimate to one path and $k$ others, then schedules removals in geometrically decreasing groups. [Oliveira, Proposition 3.2 and §4](https://arxiv.org/pdf/1009.0664#page=13) supplies the restricted removal method and group idea. His Theorem 1.1 also supplies our degree-two upper bound. Corollary 3 turns the product estimate into an upper bound using a quantile of stationary hitting times. [Kanade, Mallmann-Trenn and Sauerwald](https://arxiv.org/abs/1611.02460) provide related discrete-time comparisons.
* [Friedman’s theorem as stated by Bordenave, Theorem 1](https://arxiv.org/pdf/1502.04482#page=2) supplies a cubic expander at every sufficiently large even size. The parallel paths for death–birth, the variable layer sizes, the bounded-degree attachments and the separate terminal mass estimate for birth–death were derived here. The first terminal layer choice left some final vertices without a cross edge in 36 samples below its asymptotic regime. Including $n/4^J$ in $W$ fixes this without changing the limiting estimates.
* Searches before and after derivation covered degree-constrained voter consensus, invasion processes, fastest coalescence, minimum and maximum copying times, typical hitting targets, quantile and median hitting estimates, relaxation, mixing, meeting and coalescence bounds. No matching prior cap formula surfaced. Priority is uncertain. No outside code was copied.

## Checks

Run the following here with Python 3.9 or newer.

~~~sh
python3 -B check.py | diff -u check.txt -
~~~

The checker uses integer Schur complements for 182 killed product inequalities on connected labeled graphs with two through four vertices and both generators. It separately checks 756 size choices and all 30,229 cyclic block joins in a finite box. Size sampling uses floating point for logarithms and exponentials, followed by integer load checks. The tests are separate from the proof. Next steps are external mathematical review and sharper leading constants, especially at the transition between the two terms.
