# Eventown scope and prior work

This search record covers indexed material checked through 30 December 2026. It does not exclude concurrent or unindexed work.

## Statements and prior results

* [Jason O'Neill, *A short note on supersaturation for oddtown and eventown*](https://doi.org/10.1016/j.dam.2023.03.003). In the [open manuscript, p. 2](https://arxiv.org/pdf/2109.09925#page=2), Theorem 1 treats $s=1,2$ and Conjecture 1 asks for the lower bound $Rs/2$ for families of at least $R+s$ even subsets, $3\le s\le R-2^{\lfloor n/4\rfloor}$. Here $R=2^{\lfloor n/2\rfloor}$.
* [Antipov and Cherkashin](https://arxiv.org/abs/2201.01379) give a theta-function approach. [Wei, Zhao, Zhang and Ge](https://doi.org/10.1137/23M1586781) prove the sharp bound for $s\le2^{\lfloor n/8\rfloor}/n$ when $n$ is sufficiently large and obtain half the conjectured bound in general. Their refutation of a conjecture of O'Neill concerns **Oddtown**, the distinct odd-set problem.
* [Han, Zhang and Zhao, *Supersaturation for Eventown via Generator Switching*, Theorem 1.2](https://arxiv.org/pdf/2608.16321#page=3) prove the lower bound for $1\le s\le R/26$. They record the conjecture as Conjecture 1.1 and discuss prior work.
* [Niu, Hang and Cao, *Constructions for supersaturation of eventown problems*, Theorem 1.3](https://arxiv.org/pdf/2607.20812#page=2) give constructions attaining $Rs/2$ through $s=R-2$. The words “constructions” and “extremal” in that paper should not be read as an unrestricted lower bound.

## Related geometric result

Write $q=2^d$ for the square root of the size of the binary symplectic quotient and let $u$ count its selected nonzero points. The tight-set inequality in polar spaces, attributed to Drudge in [Bamberg, Kelly, Law and Penttila, Section 3](https://doi.org/10.1016/j.jcta.2007.01.009), gives in this case the quadratic lower bound
$$
\frac{qu(u-q+1)}{4(q-1)}
$$
on nonorthogonal pairs. This bound is attained at multiples of $q-1$ by unions of disjoint generators. It also follows here from ordinary positive semidefiniteness by assigning value $u/(q-1)$ at zero. If $u=\ell(q-1)+t$, the formula in the manuscript exceeds that quadratic by $qt(q-1-t)/(4(q-1))$. Attainment at the two endpoints alone does not bound the intervening sizes below by the straight line joining them. Rounding the old bound to an integer does not close this gap. For example $q=16$ and $u=22$ give an old lower bound $616/15$, with ceiling $42$, while the minimum is $56$.

The finite-field spread used for equality is standard. See [Abdukhalikov](https://doi.org/10.1007/s10801-014-0565-y). The main step here is a lifting lemma for bounded integer vectors satisfying a Walsh congruence. It supplies the residue correction in the integer symplectic inequality. Adjusting the value at the isolated zero vector and treating radical fibers by weighting then gives the entire piecewise linear minimum.

## Search coverage

The search combined O'Neill, Han, Zhang, Zhao, Niu, Hang, Cao, Wei and Ge with variants of “Eventown”, “supersaturation”, “odd-intersection pairs”, “generator switching”, “symplectic graph”, “minimum induced edges”, “polar spaces”, “tight sets”, “Walsh matrix” and “integer lifting”. It included web and arXiv literature searches, domain-filtered searches on indexed Hexagon, aiXiv and GitHub material, [MathDB](https://mathdb.com/p/383095/o-neill-s-eventown-supersaturation-conjecture) and [Emergent Mind](https://www.emergentmind.com/open-problems/oneill-eventown-supersaturation-conjecture). The problem lists are secondary checks. The text and ranges above were checked against the research papers. No prior proof of the full conjecture, all-size formula or the stated lifting lemma was identified. This conclusion is provisional.
