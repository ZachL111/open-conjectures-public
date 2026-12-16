# Strict increase for all interior entries

**2026-12-15 · Candidate strengthening.** Use the notation and the weak unimodality proved in the [full argument](full.md). For $k,l\ge1$, all first differences $[q^j](1-q)F(k,l;m)$ with $1\le j\le\lfloor d/2\rfloor$ are strictly positive with the single exception

$$(m,k,l,j)=(3,1,1,5).$$

At that triple the coefficients are $1,2,3,5,7,7,7,7,5,3,2,1$. In odd degree the forced equality of the two central terms is outside the indicated range.

## The reduced range

For $1\le k\le l<m$ and $m\ge200$ the Fourier integral in §7 of the full argument is strictly positive. The small-index estimate in §2 is strict for $2\le j\le2057$, since the partition check in core.py gives $p(j)-p(j-1)>3p(j-201)$ there. The term $j=1$ follows from the coefficient of $q$ in $G(k+l,k)$, which is one. For $m<200$, finite.cpp also tests for zero first differences before the midpoint, accepting exactly the exception displayed above. The equivalence of signed and modular tests follows from the magnitude bound in §8.

## Transfer of strictness

For a symmetric unimodal polynomial of degree $a$ with positive constant term, the coefficient of the interval $q^u[a-2u+1]$ in its centered interval decomposition is its first difference at $u$, taking the coefficient at $-1$ to be zero. In a product of two such polynomials with degrees $a,b$, positive interval coefficients at $u,v$ give a strictly positive first difference at every index in

$$[u+v,\ u+v+\min(a-2u,b-2v)].$$

This follows by multiplying intervals. All other summands have nonnegative first differences in the lower half. In particular the two leading intervals cover $0,\ldots,\min(a,b)$.

Use induction on $n=m+k+l$, swapping $k,l$ as necessary. At $m=0$, $F=G(k+l,k)^2$ and the leading intervals suffice. Otherwise the reduced range is settled, so we may assume $k\ge l$ and $k\ge m\ge1$. In [Rodelet–Causse and Tevlin, (110)](https://arxiv.org/pdf/2505.09821#page=21), the term with shift $h_s=s(s+m)$ has factors of degrees

$$a_s=m^2+2s(k-m-s),\qquad b_s=2k(l-s).$$

All terms are symmetric and unimodal about the same center by the weak result. It suffices to find one summand giving a strict increase at each index.

If $k>m+l$, use $s=0,\ldots,l$. For $s<l$ both degrees are at least $2s+m=h_{s+1}-h_s-1$. The leading intervals therefore cover all indices below $h_l$. At $s=l$ the Gaussian factor is one and the other factor is $F(l,k-m-l;m)$. Both inner indices are positive and its total parameter is $k<n$. By induction it supplies every remaining index unless $(m,k,l)=(3,5,1)$. That case passes the direct computation in strict.py.

Suppose instead that $k\le m+l$. Use only the $s=0$ term, namely $G(2m,m)G(2k+l,2k)$. Let $a\le b$ be its two degrees in increasing order, so $\{a,b\}=\{m^2,2kl\}$ as multisets. A Gaussian polynomial with both rectangle sides at least eight has positive first differences at every index from two through its lower midpoint by [Pak and Panova, Theorem 1](https://arxiv.org/pdf/1306.5085#page=1).

* If $l\ge8$ and $m\ge8$, both factors have this property. For $l\ge8$ and $m<8$ the larger factor does and $b-a\ge79$. For $l\le7$ and $m\ge20$ the larger factor is the square Gaussian with $b-a\ge m^2-14(m+7)\ge22$.
* In each of these cases the two leading intervals cover through $a$. For $b-a\le1$ this suffices. For $b-a\ge4$, use $u=0$ and every $2\le v\le\lfloor(b-a)/2\rfloor$ in the larger factor. The resulting intervals $[v,v+a]$ cover through the lower midpoint since $a\ge1$. For $b-a=3$ take $(u,v)=(0,2)$, reaching $a+1$. For $b-a=2$ take $(u,v)=(2,3)$, also reaching $a+1$. Both of these last cases have $a\ge64$ and both Gaussian factors satisfy the hypotheses of Pak and Panova.
* The only remaining region is $1\le m\le19$, $1\le l\le7$, $\max(m,l)\le k\le m+l$. The 609 triples in this region pass strict.py, which expands the original factorial ratio to the midpoint with unbounded integers. Initially every coefficient except the constant is zero. Each numerator factor is applied in descending degree, each reciprocal factor in ascending degree. All steps are exact in the truncated power series ring since the denominators have constant one.

This completes the induction. The strictness argument uses Pak and Panova only in the indicated Gaussian step. The search for possible ties, coverage by overlapping intervals and finite comparisons were developed in this repository. No independent review or priority claim is implied.

### Derivation and prior-work search · 2026-12-15

After observing that the local integrals are strictly positive, a small search found a plateau at (3,1,1). The modular recurrence was modified to detect every zero, including those at positions where just the lowest limb is zero. A second induction tracks the leading centered intervals of (110). The final Gaussian step uses exactly the theorem of Pak and Panova linked above. Searches for the authors, strict unimodality, the q-m-Narayana formulation, positive first differences and related Fourier methods found no prior proof of this strict statement. The result is a proposed refinement. An indexed search cannot establish historical priority.
