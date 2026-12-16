# Guo–Jiang and related sums

## December 15, 2026

I read [Guo and Jiang](https://arxiv.org/abs/1703.00003), Section 3, while studying Guo–Wang 6.4. I also looked at the abstracts of [Guo and Lian](https://doi.org/10.1007/s10801-021-01096-w) and [Guo](https://doi.org/10.1007/s10801-026-01558-z). The first reports partial endpoint results without the full product of internal divisors in its displayed abstract. The latter considers alternating sums with two different kinds of Gaussian factors. [Li and Wang](https://doi.org/10.1007/s13398-026-01867-9) report partial progress on a related Guo–Wang conjecture. I could not inspect these full texts from the public previews. Prior searches by authors, numbers, the alternating $q$-Narayana sums and congruence keywords did not immediately reveal a full solution.

The normalization of Guo–Jiang 3.3 on edge variables $z_i=n_i+n_{i+1}$ is
$$
 A(\mathbf n,k)=\frac{[n_1]![n_m+1]![z_m+1]!\prod_{i<m}[z_i]![z_i+1]!}
 {\prod_i D_{n_i}(k)D_{n_i+1}(k)},\qquad D_b(k)=[b+k]![b-k]!.
$$
If $n_1=n_m$, the normalized transfer developed for [Guo–Wang 6.2](../guo-wang/attempts.md) applies with $[x]![x+1]!$ in the numerator. The terminal alternating sum is zero except at the last state $v=0$ by the finite $q$-binomial theorem. Thus 3.2 and the equal-endpoint case of 3.3 follow. For $m=2$, say $(a,b)$, brute force on all linear merge orders found a successful order $b,a+1,a,b+1$. Merging first to $\ell$, then $u$, and finally 0 gives
$$
 {a+b\brack b-\ell}{a+b+1\brack a-u}{a\brack u}
 {a+1-u\brack\ell-u}/[a+1-u].
$$
This factor needs a closer divisibility check. For $m=3$ no fixed binary tree of Vandermonde merges or final three-factor Dixon contraction worked termwise for all parameters in $\{1,2,3\}$. Alternating merge orders and shifted unbalanced kernels are other possibilities.

For Guo–Jiang 3.4 I considered the primitive $d$th roots at which $G(n_1+n_m,n_1)/[n_m+1]$ vanishes after dividing away the Narayana factors. Write $a_i=n_i\bmod d$. The closing edge must have $a_m+a_1\ge d$ and $a_m<d-1$. For $k=ld+s$ with $0<s<d/2$ assign
$$
 g(a)=\lfloor(a+s)/d\rfloor+\lfloor(a-s)/d\rfloor,\qquad h(a)=g(a)+g(a+1).
$$
The order of the Narayana product is half the sum of edge costs
$$
 2\,\mathbf1_{a+b\ge d}+2\,\mathbf1_{a+b\ge d-1}-h(a)-h(b).
$$
These are nonnegative. Equality at the closing edge forces both endpoints to have $h=2$. This propagates, forcing every $h$ to be $\pm2$. The surviving factorial quotients are equal at $ld+s$ and $(l+1)d-s$ by the ordinary factorial and residue rule from the [Guo–Wang proof](../guo-wang/main.tex). For the alternating sum use $l\leftrightarrow-l-1$ within a single residue class, giving opposite signs. The zero and half residues require separate checks.

This cost method also classifies the exact denominator of Guo–Wang 6.4. The closing Gaussian divisors are harmless by the same argument. At orders $d\mid n_1$ the residue 0 at the first node has $h=-2$ unless $s=1$. At $s=1$ we have $h=-1$ there. Propagation then requires every node to have residue 0 or $d-2$, alternating unless $d=3$, when adjacent residues 1,1 are allowed. Each node has precisely one shifted and one unshifted pair of factorials. For paired $ld+1$ and $(l+1)d-1$ the unshifted pairs all decrease the value by the positive ratios $(L_i-l)/(L_i+l+1)$ where $L_i=\lfloor n_i/d\rfloor$. Thus all nonzero differences have the same phase and the pole persists for every moment and exponent. Direct tests and an independent derivation are required.

## December 15, 2026, after checking the pairings

The direct comparison at primitive roots works, including the separate half-residue cancellation $k\leftrightarrow-k$ for even $d$. The zero residue is killed in 3.4 by the closing Gaussian's condition $a_m\ne d-1$. The two-node coefficient above is polynomial. At an order dividing $a+1-u$, the last two Gaussian factors force $\ell\equiv u\equiv0$ for nonvanishing. Then $a\equiv-1$ and the second Gaussian forces $b\equiv-1$, so the first Gaussian vanishes. Apply [Guo–Krattenthaler, Lemma 5.1](https://arxiv.org/abs/1301.7651) and the Gaussian symmetry and unimodality used in their proof of Theorem 3.1.

The full proof is in [main.tex](main.tex). I inspected pp. 4–5 of the Guo–Jiang arXiv PDF directly and checked the normalization, integer phase convention and internal edge divisors. Searches on December 15 for the authors, conjecture numbers, alternate phrasings with products of Narayana numbers, alternating sums, polynomial phases, cyclotomic and positivity results have not identified a complete solution. Priority remains uncertain because the public previews above provide limited detail.

### Remaining experiment for 3.3

The file trees.py now includes an experiment with [Guo–Jouhet–Zeng, equations (2.1) and (2.2)](https://arxiv.org/pdf/math/0511635). A three-way merge of $(a,b,c)$ contributes $[a+b+c-u]!$ on top and $[a+b]![b+c]![a+c]![a-u]![b-u]![c-u]!$ below, and consumes one power of $q^{k^2}$. This is the $q$-Pfaff–Saalschütz form of the three-way merge. A final three-way merge at state zero gives the $q$-Dixon evaluation. The code checks whether a single tree gives only termwise polynomial multipliers, by maximizing each cyclotomic exponent of the denominator over all intermediate outputs. A leaf numbered $2i$ is $n_{i+1}$ and a leaf numbered $2i+1$ is $n_{i+1}+1$.

Among 945 binary trees on three nodes (six leaves), none passed the small test. Two trees with a single ternary merge did pass, so the central exponents merit further analysis. The obstacle is positivity after division by two $q$-integers in the same term. In addition, any use of a three-way merge excludes the two extreme exponents. A possible new approach is to sum over the intermediate state before seeking polynomiality. The signed and unrestricted checks go beyond the proved positivity cases.

## December 15, 2026, endpoint factors and verification

The project lead checked the definitions and all four original questions on [pages four and five](https://arxiv.org/pdf/1703.00003#page=4) and the abstract normalization of [Guo and Lian](https://link.springer.com/article/10.1007/s10801-021-01096-w). The [Guo–Wang paper](../guo-wang/) now contains the exact pole classification, which arose in two derivations in this project. The extra tests in poles.py cross-check it.

Keeping the two endpoint constants when expanding the equal-endpoint normalization gives the same positive transition sum with an external ratio $G(x+y+1,y)/G(2x+1,x)$, where $x=n_1$ and $y=n_m$. Reversing the path replaces the denominator by $G(2y+1,y)$. For $y=x+1$ the first ratio is $1+q^{x+1}$. The divisibility matchings in the manuscript give further sufficient conditions depending only on the endpoints. Both identities were checked by direct expansion on 2,840 examples, including 592 adjacent pairs in the new direction.

I tried to deduce positivity by unimodality of the transfer sum before the endpoint correction. Even for two entries this can fail. At $(2,6)$ and $j=1$ the coefficients at degrees 16 to 18 are 68, 66, 67. I also considered merging the two Gaussian factors independently at each edge via Vandermonde. Their common shift varies between edges, so a cyclic product of the remaining Gaussians generally loses its paired factorial arguments. Next test an identity grouping adjacent shifts while retaining the two boundary indices. A renewed search by the two authors, alternating Narayana products and conjecture number found no complete solution of 3.3. Priority is uncertain.
