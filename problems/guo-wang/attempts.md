# Guo and Wang, Conjectures 6.1–6.4

The project audit agent recorded the initial entries below. The final section records the lead's work.

## December 15, 2026

I read Conjecture 6.3 of [Guo and Wang, arXiv:1701.07016](https://arxiv.org/abs/1701.07016) before studying their proof. The abstract identifies the known integrality in the range of nonnegative $j$ through $m$. I also looked at the conclusion of [arXiv:2605.28012](https://arxiv.org/abs/2605.28012), on different Guo conjectures, for the possibility of reducing the number of factors. My proposed new argument for the single-factor case uses repeated summation by parts.

Let $\xi_k=q^{-k}[k]^2$ and $T_{s,k}=[n]![n-1]!/([n+k-s]![n-k]!)$. Then
$T_{s+1,k}-T_{s+1,k+1}=q^{n-k}[2k-s]T_{s,k}$ and
$\xi_k-\xi_{k-d}=q^{-k}[d][2k-d]$.
Summation by parts at $m=1,j=0$ replaces the initial weight $\xi_k^r$ by the complete homogeneous polynomials
$h_{r-s}(\xi_k,\ldots,\xi_{k-s})$ at the $s$th stage. Their difference at successive integers removes the two extreme variables with the factor $\xi_k-\xi_{k-s-1}$, shifting the summation kernel. The boundary at $k=s+1$ gives a positive term. This predicts
$$
S_{n,r}^{(0)}=\sum_{s=0}^{\min(r,n-1)}
 q^{-n(s+1)}[s]!\frac{[n-1]!}{[n-s-1]!}
 h_{r-s}(\xi_{s+1},\ldots,\xi_1).
$$
The proposed extension to all $m$ would use Guo–Wang's own reduction in the number of factors, after checking it has positive coefficients. Reciprocity exchanges $j$ and $m-j$.

For all integral $j$, the denominator $[n_1]{n_1+n_m\brack n_1}$ is squarefree in cyclotomics, since at orders dividing $n_1$ the Gaussian has no carry. At a primitive $d$th root $\zeta$, the values of $\xi_k$ distinguish $k$ up to sign modulo $d$. Therefore $q^{jk^2}$ at $\zeta$ is a polynomial in $\xi_k$ by interpolation over the finite set of values. Every moment at $j=0$ vanishes at $\zeta$ in the unnormalized sum by Guo and Wang's known result. Thus the numerator vanishes at every denominator root for every integral $j$.

Prior searches for Guo–Wang 6.3 did not immediately locate a solution. Before making a claim, check the original recurrence, later papers, the analogous 6.1, 6.2 and 6.4, and direct small tests.

## December 15, 2026, after checking the source

The Guo–Wang reduction (3.5) and (3.6) is indeed positive. It covers the entire induction away from the base and uses the same reciprocity as above. Their equation (2.1) proves a stronger one-factor divisibility by a subtraction. Normalizing that equation with $\xi_n-\xi_k=q^{-n}[n-k][n+k]$ gives
$$
 S_{n,r}/[n]=q^{-n}([n]S_{n,r-1}-[n-1]S_{n-1,r-1}).
$$
Inserting the expansion above gives the same positive sum with $r$ replaced by $r-1$ and an extra $q^{-n}[s+1]$ in each term. Propagating the divisor from the **last** entry in (3.5) works for all $m>2$. For $m=2$, (3.6) reduces to Gaussian coefficients times $S_{\ell,r}/[\ell]$. This proves the stronger positivity of $S_{n_1,\dots,n_m;r,j}/[n_m]$ for every $r\ge1$. In particular it proves Conjecture 6.1 for $s=t=1$ in its full positivity range.

I first tried to combine successive factors in Conjecture 6.4 by pairing $n_i$ with $n_{i+1}+1$ in the Vandermonde convolution, but the path normalization left denominators. For $(n_1,n_2)=(1,2)$ the coefficient indexed by $(1,2)$ still had a factor $1/[2]$. I then considered primitive $d$th roots and paired residues $k=s+ld$ with $(l+1)d-s$ for $0<s<d/2$. At a node with residue $a=n_i\bmod d$ the two Gaussian weights use both $a$ and $a+1$. If $a=s-1$ one of these passes the threshold $s$ while the other does not. Following this obstruction for $s=1$, $d=3$, I obtained $(n_1,n_2)=(3,1)$, where the unique term $k=1$ yields $q^{j-r-1}[5][4]/([2][3])$. Direct visual inspection of p. 8 of the cited arXiv PDF confirmed the denominator. For $(N,1)$ the same cancellation gives $q^{j-r-1}[N+2][N+1]/([2][3])$, a pole at primitive cube roots if $3\mid N$. This refutes Conjecture 6.4 as printed. The position of $n_1$ matters.

For Conjecture 6.2 the same interpolation as for 6.3 works from their Corollary 5.6. For 6.1, writing the sum in terms of (1.4) leaves divisors $[m]^{s-1}[n]^t$ in the denominator. This is enough at all orders prime to both $q$-integers. If $d\mid m$ and the super Catalan normalization has a zero at a primitive $d$th root, the residue $b=n\bmod d$ must be at least $d/2$. In the pairing above, the two $m$ Gaussian factorial denominators have identical products of ordinary factorials after removing multiples of $d$ as well as the same residues. The $n$ Gaussian is either zero, or $b\ge d-s$ and has the same property. The weighted terms cancel by the parity restriction. Swap $m,n$ for the other exceptional case. This proves the integrality claim for all $j$. General positivity in 6.1 and 6.2 remains under investigation.

### Literature checks

I read the original PDF of [Guo and Wang](https://arxiv.org/pdf/1701.07016), Theorems 1.1 and 1.2, equations (2.1), (3.4)–(3.6), the reciprocal formula after (3.6), Proposition 4.1, Corollary 5.6 and Section 6. [Ji-Cai Liu](https://arxiv.org/abs/2605.28012) discusses deletion and reciprocity for a different family. I inspected statements of [Guo and Jiang](https://arxiv.org/abs/1703.00003), Section 3, and the second [Guo and Wang paper](https://arxiv.org/abs/1705.06236), Section 7, as related targets. I searched for the authors with conjecture numbers, positive Laurent coefficients, complete homogeneous polynomials, $q$-Catalan triangle, $q$-Narayana and counterexamples, and queried OpenAlex for citations to DOI 10.1080/10236198.2017.1355366, 10.11650/tjm/180601, 10.1007/s10801-021-01096-w and 10.1016/j.jnt.2017.01.009. The [Li–Wang abstract](https://doi.org/10.1007/s13398-026-01867-9) requires care. It reports a partial result on a conjecture of Guo and the second author. Check its scope further before claiming priority. Database coverage may miss publications. No claim of sole priority is made.

## December 15, 2026, direct tests and Narayana transfer

The first run of check.py found a second disproof in the positivity clause of 6.1. At $m=n=2$, $s=1,t=2,r=j=0$, the normalized answer is $q^{-4}(1-q+q^2+q^3+q^5)$. More generally, put $r=j=0$, $s+t=2h-1\ge3$. Since $B_{2,1}=1+q^2$ and $B_{2,2}=1$, the answer is
$$
 q^{-2h}\frac{1+q^h(1+q)(1+q^2)^{2h-2}}{[3]}.
$$
The coefficient at $q^{1-2h}$ is always $-1$. The all-$j$ integrality part survives. For the stronger 6.3 divisor the denominator $[n_1][n_m]{n_1+n_m\brack n_1}$ may have a double zero at orders dividing both endpoints. Every numerator term then already has a zero, from $[k]^{2r}$ for $d\mid k$, or the last Gaussian otherwise. Thus interpolation still supplies the extra zero.

For 6.2 I tried independently collapsing each pair $(n,n+1)$ by Vandermonde. The fully collapsed path coefficient can retain a denominator, e.g. $n=4$, $(\ell_i)=(1,2,1)$ at order 3. Next I considered multiplying a single state $T_\ell=[\ell]![\ell-1]!/D_\ell$ by a Narayana factor and merging with $n$ and then $n+1$. Here $D_b=[b+k]![b-k]!$. Direct divisibility tests failed first at $n=4,\ell=2,v=1$. The key change is to keep the full initial coefficient in the state, replacing $T_\ell$ by
$$
 R_\ell=\frac{[n]![n-1]!}{[n-\ell]![n+1-\ell]!D_\ell}.
$$
This conjugation gave zero failures in the initial floor tests for all $n\le15$ and all three merge orders. Writing out the first merge order via $\ell,n\mapsto u$, $u,n+1\mapsto v$, the resulting transition is
$$
 {2n\brack n-\ell}{2n+1\brack n-u}
 {n+1-v\brack n+1-\ell,\ell-u,u-v}/[n+1-v]
$$
apart from a monomial. For any order dividing $n+1-v$ either the multinomial vanishes or $n-\ell,n-u$ both have residue $-1$. Then one of the two Gaussian factors vanishes. The numerator is symmetric unimodal, hence its polynomial quotient by one $q$-integer is positive. The initial ratio $R_\ell/T_\ell={n-1\brack\ell-1}{n\brack\ell-1}/[\ell]$ works by the same test. Each Vandermonde merge can either consume one power of $q^{k^2}$ or, by reciprocity, none. This gives every exponent in 6.2. The same idea applies to Conjecture 3.2 of Guo and Jiang with initial numerator $[n]![n+1]!$ replacing $[n]![n-1]!$, bilateral $k$, and the ordinary finite $q$-binomial cancellation as base.

## December 15, 2026, final form and scope

The transfer works for a varying list with $n_1=n_m=x$. Write $D_b(k)=[b+k]![b-k]!$. The state at node $a$ is $[x]![x-1]!/([a-\ell]![a+1-\ell]!D_\ell(k))$. On moving from $a$ to $b$ and merging through $u$ to $v$, factor the coefficient as
$$
 {a+b\brack a-\ell}{a+b+1\brack a-u}
 {a+1-u\brack\ell-u}{b-v\brack u-v}/[a+1-u].
$$
The same consecutive Gaussian test proves positivity, this time for $d\mid a+1-u$. For the quotient criterion I used [Guo–Krattenthaler, Lemma 5.1 and the proof of Theorem 3.1](https://arxiv.org/pdf/1301.7651). The expansion includes 6.2. I simplified 6.1 integrality to a single residue pairing by observing that a high residue paired with a smaller one requires the smaller residue to be zero for nonvanishing.

Post-derivation searches repeated the four numbers with the two authors, counterexamples, $q$-Catalan triangle, $q$-super Catalan, Laurent positivity, $q$-Narayana, transfer and Vandermonde. [MathDB 335152](https://mathdb.com/p/335152/a-q-narayana-positivity-conjecture) records 6.2. The [Li–Wang public preview](https://link.springer.com/article/10.1007/s13398-026-01867-9) only identifies a partial divisibility result. I could not access the full theorem or the published Guo–Wang text through the journal sites, so overlap, changes of statement and priority are unresolved. The calculations target the arXiv v2 formulas independently checked on p. 8, including both endpoint conventions. The Guo–Jiang application is reserved for separate work.

## December 15, 2026, exact pole criterion and positive multiples

I checked the arXiv v2 text, including the definition of $B_{n,k}$ and the two counterexamples. Extending the agent's residue pairing gave the five values $-2,-1,0,1,2$ for the combined denominator floor shifts for $D_a D_{a+1}$. Symmetrizing the order calculation over each edge revealed three possible surviving classes according to the absolute value. My first version predicted strict alternation for the middle boundary class. A small check of the edge inequality exposed an extra edge when $d=2p+1$. The endpoint condition forces $p=1$, so the additional transition occurs exactly at order three. This is why lists of odd length can also have a pole. For a nonzero pole contribution each pair of weights differs by a strictly positive multiple of a fixed complex number. This prevents cancellation between different blocks for every moment index and every integral phase parameter.

The audit agent arrived at the same criterion while extending the residue method to [Guo and Jiang](../guo-jiang/). The two derivations within the project share the original paired-residue idea. They do not constitute external review. The main statement and proof are collected here. Additional residue checks are in the companion folder. My further searches used the two author pairs, conjecture numbers, Narayana divisibility, counterexamples, exact denominators and positivity. The [Li–Wang preview](https://link.springer.com/article/10.1007/s13398-026-01867-9) mentions a partial result. Its precise scope remains uncertain.

I derived the positive multiple by retaining the two missing endpoint constants in the transfer. The two possible path orientations do not by themselves prove positivity after minimal denominator clearing. For $(2,6)$ individual path coefficients in the forward expansion can have order-five poles even though the final result is integral. Reversal leaves other path poles. A natural next step is to group paths with the same last index or to build a transfer using the first and last nodes together. In a direct check of 6,953 values, including moment and phase choices outside the positivity range, the reduced denominators matched exactly. In the positivity range I found no negative coefficient after minimal clearing. This last observation is experimental.
