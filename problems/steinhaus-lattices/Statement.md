# The measurable Steinhaus problem for arbitrary lattices in dimension at least three

**Theorem 1.** For every full-rank lattice $\Lambda\subset\mathbb R^d$, $d\ge3$, there is no Lebesgue measurable set $S$ satisfying

$$
\sum_{k\in\Lambda}1_S(x+A k)=1
$$

for almost every $(x,A)\in\mathbb R^d\times SO(d)$, using Lebesgue and Haar measure. There is no arithmetic assumption on the Gram matrix.

**Scope.** This rules out a measurable common fundamental domain for almost all rotations of any full-rank lattice in the indicated dimensions. The theorem leaves open the pointwise problem without measurability where that problem remains unsettled. It does not address the plane.

**Key estimate.** Let $\Gamma\subset\Lambda$ have rank three and define $\mu=\sum_{k\in\Gamma\setminus\{0\}}|k|^{d-3}\sigma_{|k|}$ using probability measures on spheres. For each bounded ball $D$ and each measurable $Y$ of volume at most one sufficiently far from the origin, Proposition 7 gives

$$
\|\mu*1_Y\|_{L^2(D)}^2\ll_{D,\Gamma,d}|Y|^{8/5}.
$$
