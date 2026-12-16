# Super q-Narayana polynomials

**2026-12-15.** A [candidate proof of Conjecture 1 and strictness with one exception](unimodality/unimodality.pdf) is available with [reproducible checks](unimodality/verify.sh). The [candidate proof of Conjecture 2](unimodality/c2/log-concavity.pdf) also determines the exact support of the difference. Its [certificate runner](unimodality/c2/verify.sh) includes both finite sweeps. See the [two boundary proofs](audit.md). No priority claim.

Let $[a]=1+q+\cdots+q^{a-1}$, $[a]!=\prod_{b=1}^a[b]$ and $G(a,b)=[a]!/([b]![a-b]!)$. For integers $0\le m\le n$, $r=n-m$, $0\le k\le r$ and $l=r-k$, [Rodelet–Causse and Tevlin, Definition 5, (87)](https://arxiv.org/pdf/2505.09821#page=18) give

$$
F_k=F(k,l;m)=\frac{G(2m,m)G(n,k)G(n,k+m)}{G(n,m)}
=\frac{[2m]![k+l]![m+k+l]!}{[m]![k]![l]![m+k]![m+l]!}.
$$

[Section 6.4, Conjectures 1 and 2](https://arxiv.org/pdf/2505.09821#page=24) ask whether

1. the coefficients of every $F_k$ weakly increase and then weakly decrease,
2. $F_k^2-F_{k-1}F_{k+1}$ is coefficientwise nonnegative for $1\le k<r$, keeping $m,n$ fixed.

The constant term of the difference is zero, so positivity is weak. Proposition 15 supplies nonnegative integral coefficients and symmetry. The factorials give $F_k=F_{r-k}$ and degree $m^2+2kl$.

[Tevlin, §6](https://arxiv.org/pdf/2611.15811#page=15) gives row unimodality across indices. Conjecture 1 concerns the coefficients inside one entry. The classical $q=1$ result in [arXiv:2610.19548](https://arxiv.org/abs/2610.19548) addresses Conjecture 3. Searches on 2026-12-15 for the authors' names with “q-log-concavity”, “super q-Narayana”, “unimodality”, “proof” and “erratum” found no settlement of 1 or 2. Coverage of recent work is uncertain.

At $k=l$, cancellation gives $F(k,k;m)=T_kG(m+2k,k)$ with $T_k=[2m]![2k]!/([m]![k]![m+k]!)$. Unimodality follows from [Qin, Theorem 1.1](https://arxiv.org/abs/2611.38062), taken as an external input, and classical Gaussian unimodality. When $k=m$, $F=G(k+l,k)G(2k+l,k)$, so the latter alone suffices. We claim no separate novelty for these consequences.

## Attempts

With $H_l=F(1,l;m)$ and $C=G(2m,m)/[m+1]$, the single step $H_l-qH_{l-1}=C[m+2l+1]$ fails to preserve unimodality. For $m=4,l=3$ the coefficients at indices 10, 11, 12 are 13, 12, 13. Taking two steps supplies the missing $1+q$ factor. The [proof](audit.md) covers $\min(k,l)\le1$ for the first conjecture and $\min(k,l)=1$ for the second.

To extend the second proof, group the products in (117) by the sum $t=i+j$ of the two summation indices. Ignoring the common factor $([2m]![r]!/[m]!)^2$, the square term is $W_i U_i V_i$ with $j=t-i$ and

$$
W_i=\frac{q^{i(i+m)+j(j+m)}}{[i]![j]![m+i]![m+j]!},\quad
U_i=\frac{1}{[k-i]![k-j]!},\quad V_i=\frac{1}{[l-i]![l-j]!}.
$$

A negative factorial argument means the reciprocal is zero. The neighbor product instead uses $W_i U_{i+1} V_{i-1}$, with $j$ adjusted inside each shifted sequence. Reflection extends (117) to all indices. A rearrangement argument is tempting, but individual factors here are rational. Clearing a common polynomial denominator would not justify coefficientwise comparison after dividing back.

## Reproduction

Run `python3 check.py 42` here. The Gaussian recurrence splits subsets by their largest element. Since $F_k(1)\le2^{2m+2n}$, the evaluation base $2^{8(42+1)}$ exceeds every coefficient even in a product of two factors. The same bound works with 42 replaced by the supplied limit. The code checks exact division, symmetry and evaluation at one. Reflection supplies the other half of each row.

| Test | Triples including reflections | Result |
|---|---:|---|
| Conjecture 1 | 14,190 | pass |
| Conjecture 2 | 12,341 | pass |
| Shift the neighbor product by 1, 2, 3 or 4 | 12,341 per shift | pass |

For a separate implementation see [audit.py](audit.py). The checks give finite evidence. Both scripts were written for this investigation.

The supplementary command `python3 grouped.py 25` checks the refinement by $t$ above with the original nonnegative summands from (117). All 11,570 groups in the lower half, including the central index, passed. Each coefficient in a partial convolution is bounded by the corresponding total. The base used by check.py exceeds twice that bound, so the most significant bit of a digit in the difference detects the first negative coefficient, unless the entire evaluated difference is already negative. This refinement is an experimental question posed here.
