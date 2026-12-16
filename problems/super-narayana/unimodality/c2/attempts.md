# Failed and incomplete routes to Conjecture 2

2026-12-15. These tests are exploratory.

## Endpoint multipliers

We tried to write $(F^2-F_-F_+)/(1-q)$ as a nonnegative combination of symmetric unimodal endpoint products, where $F_-=F(k-1,l+1;m)$ and $F_+=F(k+1,l-1;m)$. Products centered too early need a compensating shift. This extends the lead researcher's two-ratio idea.

In `endpoint_lp.py` the independent formal variables are $u=q^k$, $v=q^{l-k}$, $z=q^m$, and $q$. A key $(d,y,b,j)$ records $u^d v^y z^b q^j$. We divide out $F^2/(g(u)g(uv))$, where $g(x)=(1-qx)(1-qxz)$, so the square corresponds to $g(u)g(uv)$ and the neighboring product to $(1-u)(1-uz)(1-uv)(1-uvz)$. The choices correspond to these products before division.

| Key | Product |
|---|---|
| p, q | $F^2, F_-F_+$ |
| m, n | $FF_-, FF_+$ |
| h, i | $F(k-1,l)F(k+1,l), F(k,l-1)F(k,l+1)$ |
| A, B | $FF(k-1,l), FF(k,l-1)$ |
| C, D | $FF(k+1,l), FF(k,l+1)$ |
| E, J, K | $F(k-1,l)F(k,l-1), F(k-1,l)^2, F(k,l-1)^2$ |

We used $1\le d\le4$, $0\le b,y\le d$, $0\le j\le d+1$, with additional restrictions on $y$ for sufficient shifts. The command `python3 endpoint_lp.py 4 p q m n h i A B C D E J K` returned an infeasible model in SciPy 1.13.1 (HiGHS, NumPy 2.0.2). This is numerical evidence against this particular ansatz. Other products or multipliers remain possible. Formal independence also rules out coincidences between distinct monomials.

## Beyond the second interior index

For $P=0$, $V=2t-2e$ and $i=t/2+y$, $j=t-i$, the ratio of two neighboring rows in [the transformed inequality](README.md) is
$$
\frac{A_y}{A_{y+1}}=\frac{[m+i+1]}{[m+j]} B,\qquad
B=\frac{(1+q^j)[2j-1][2i+1-e][2i+2-e]}
{(1+q^{i+1})[2i+1][2j-e][2j-e-1]}.
$$
This follows by canceling factorials when $2j-e\ge2$. For $t=4$, $i=j=2$, the kernels for our [edge proof](edge2.md) work. For $t=5$, $i=3,j=2,e=2$ the coefficient of $q^{17}$ in $(B-1)/(1-q)$ is negative. Thus this split needs modification.

## Later experiments

I tried using the centered expansion (110) in the unresolved range $l>m$, splitting the four ratios into three multipliers against the square and one against the neighbor product. The interval comparison now used in the transport proof was developed for that purpose. Individual Gaussians of width zero and two can fail it. In particular the width-zero term occurs if $l\ge m+k$, and no general positivity statement resulted.

The successful transfer began by moving whole terms from $i+1$ to $i$ with the factor $L_{i+1}/L_j$. This overcharged the center already at $(t,P,V,2y)=(4,2,6,0)$. A greedy search for partial transfers using centered intervals then passed all shapes through $K=16$, but it had no clear uniform rule. Summing the paired $P$-row change over a suffix suggested (1) of [the transport proof](transport.md). That rule passed the larger test through $K=29$. At $K=30$ the first unsuccessful shape was $(54,5,17,1)$, where (3) at $i=30$ had coefficient $-6$ at exponent 1159. Adding a centered weight of mass 6 repaired it. The same test identified two more adjustments. A proof for arbitrary parameters must handle these oscillations.
