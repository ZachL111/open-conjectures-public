# The two near-end indices

2026-12-15 · Partial progress. The following handles every $m\ge0$ and $r=n-m\ge2$ for $k=1,r-1$. The general case of both conjectures remains outside this argument.

Write $[a]=1+q+\cdots+q^{a-1}$ with $[0]=0$, and $G(a,b)$ for the Gaussian binomial, zero if $b>a$. Put $G_j=G(r,j)$ and $F_j=N^{(m)}_{m+r,j}(q)$ from [Rodelet–Causse and Tevlin, (87), §6.4](https://arxiv.org/pdf/2505.09821#page=18). We use the coefficientwise order. In particular, the difference in Conjecture 2 can have zero constant term. Equation (87) gives $F_j=F_{r-j}$.

Let $B=G(2m,m)$, $C=B/[m+1]$, and $T_i=[2m]![2i]!/([m]![i]![m+i]!)$. Thus $T_0=B$, $T_1=[2]C$, $T_2=[4][3]C/[m+2]$. All $T_i$ have nonnegative coefficients by [Warnaar and Zudilin, Proposition 2](https://arxiv.org/pdf/1003.1999#page=4).

## Check of the unimodality argument

The lead researcher's two-step identity is valid. For $m>0$, $C$ is the rational Catalan polynomial with coprime parameters $m,m+1$, so [Stucky, Theorem 1.2 and following remark](https://arxiv.org/pdf/1812.04578#page=2) give parity-unimodality. Its symmetry in even degree $m(m-1)$ makes each parity subsequence increase weakly up to the common center. Thus $(1-q)T_1=(1-q^2)C$ has nonnegative coefficients through the lower half of $T_1$. When $m=0$ this follows from $C=1$.

For $l=r-1$, set $H_l=C[l+1][m+l+1]=F_1$. Then $H_0=B$ and $H_1=T_1[m+2]$. For $l\ge2$, expanding the two geometric products gives

$$
H_l=q^2 H_{l-2}+T_1[m+2l].
$$

Both terms are symmetric about $(m^2+2l)/2$. The base $B$ is a unimodal Gaussian (also the $A_{m,0}$ case of [Qin, Theorem 1.1](https://arxiv.org/pdf/2611.38062#page=2)). Products of nonnegative symmetric unimodal polynomials are unimodal, as is seen by decomposing each into nonnegative sums of centered intervals and convolving pairs of intervals. This proves the induction.

## Coefficientwise log-concavity at the same indices

The key step of this audit is a regrouping of the last two products below. By [Rodelet–Causse and Tevlin, (117)](https://arxiv.org/pdf/2505.09821#page=23),

$$
\begin{aligned}
F_0&=B,\\
F_1&=B[r]+q^{m+1}T_1G_2,\\
F_2&=BG_2+q^{m+1}T_1G_2[r-2]+q^{2m+4}T_2G_4.
\end{aligned}
$$

Equation (117) is stated only on the lower half of the row. For $r=2$ the last line reduces to $F_2=B$, and for $r=3$ it reduces to $F_2=F_1$ since $G_2=[3]$. Thus these uses hold by reflection as well.

Set $E=G(r-2,2)$. Expand $F_1^2-BF_2$ and use $G_2 E=G_4G(4,2)$ to obtain

$$
\begin{aligned}
F_1^2-F_0F_2={}&B^2([r]^2-G_2)\\
&+q^{m+1}BT_1G_2(2[r]-[r-2])\\
&+q^{2m+2}T_1^2G_2(G_2-E)\\
&+q^{2m+2}G_4 CT_2([2][m+2]-q^2[m+1]).
\end{aligned}
$$

Indeed $G(4,2)T_1^2=[2][m+2]CT_2$ and $BT_2=[m+1]CT_2$. Every summand has nonnegative coefficients. The Gaussian $G_2$ counts partitions into at most two parts bounded by $r-2$, by the usual rectangle recurrence (separate partitions attaining the width bound). Such a partition, padded to length two, is an ordered pair counted by $[r]^2$. The smaller rectangle counted by $E$ fits inside this one. The last parenthesis reduces to $[m+2]+q$ because $[m+2]=1+q[m+1]$. This proves the assertion.

In fact $F_1^2\ge q^dF_0F_2$ for $0\le d\le4$. The two sides at $d=0$ are symmetric of degrees differing by four, so reversal gives $d=4$. Each coefficient of $F_0F_2$ is bounded by the corresponding coefficients of $F_1^2$ at both endpoints. By unimodality of the square it is bounded at each index between them.

## Evidence and attribution

The C1 recurrence came from the lead researcher. The C2 regrouping was derived during this audit from (117). Searches on 2026-12-15 for q-m-Narayana unimodality, q-log-concavity, Tevlin's conjectures and super Narayana refinements found no prior proof of this general edge case. Priority remains uncertain. [Tevlin, §6](https://arxiv.org/pdf/2611.15811#page=15) concerns row comparisons with neighboring indices. That property alone does not establish the product inequality above.

Run `python3 audit.py 16` in this directory. The code independently computes (87) by multiplying and exactly dividing factors $1-q^i$ using integer coefficient arrays. It checks 969 individual polynomials for C1, 680 interior indices for C2 with all five shifts, 136 C1 edge recurrences or bases and 120 C2 decompositions with termwise nonnegativity. All passed on 2026-12-15. These finite tests only check the implementation and examples. Neither general conjecture has a formal proof here.
