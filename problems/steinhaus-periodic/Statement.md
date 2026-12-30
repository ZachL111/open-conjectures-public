# Statements and scope

Let $d\ge2$. Let $\Lambda$ be a full-rank lattice in $\mathbb R^d$ and $\Gamma=\bigcup_{i=1}^M(\Lambda+b_i)$, where $M\ge1$ is finite and the offsets represent distinct classes modulo $\Lambda$. Use Lebesgue measure for $x$ and normalized Haar measure on $SO(d)$ for $A$.

**Theorem 1.** For every fixed positive integer $m$ there is no Lebesgue measurable $S$ such that

$$
 \#(S\cap(x+A\Gamma))=m
$$

for almost every $(x,A)$.

**Theorem 2.** For $w_i>0$, $L_0>0$ and $\delta_0>0$, there is no nonnegative measurable $f$ bounded below by $\delta_0$ almost everywhere on $\{f>0\}$ such that

$$
 \sum_{i=1}^M w_i\sum_{k\in\Lambda+b_i} f(x+A k)=L_0
$$

for almost every $(x,A)$.

Theorem 1 follows by taking $f$ to be an indicator and $w_i=1$. In particular this gives a negative answer to the measurable Steinhaus problem for every full-rank lattice in every dimension at least two, without a moment or Diophantine hypothesis. A measurable set cannot be a common fundamental domain for almost every rotation of any such lattice. An incidence condition for all rigid motions implies the almost-everywhere condition. The argument makes no claim of nonexistence for nonmeasurable transversals.

The positive gap above zero in Theorem 2 is material. The introduction gives examples with arbitrarily small positive values. The restriction $d\ge2$ matters too, as half-open intervals already handle one-dimensional lattices.

The written proof uses the discrete nonlinear projection estimate of [Raz and Zahl, Proposition 3.4](https://arxiv.org/pdf/2108.07311v3#page=18) in dimension two. No theorem from the author's previous preprints is assumed. The computational checks are supplementary and do not certify the analytic estimates.

**Theorem 13.** Both nonexistence statements remain valid if the almost-everywhere condition is imposed only on $\mathbb R^d\times U$ for any nonempty open $U\subset SO(d)$. For fixed data the set of tiling rotations is closed and nowhere dense. The theorem makes no claim that this set has Haar measure zero.
