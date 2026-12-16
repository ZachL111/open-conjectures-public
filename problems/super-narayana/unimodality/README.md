# Unimodality of the super q-Narayana entries

**[Paper (PDF)](unimodality.pdf)** · [LaTeX](main.tex) · [Full candidate proof](full.md) · [Strict increase](strict.md) · [Reproduction script](verify.sh) · [Analytic checks](analytic.log) · [Finite computation](finite.log)

The [second paper](c2/) treats coefficientwise log-concavity and the exact support of the difference.

The full argument uses a centered reduction and Fourier estimates. The earlier proof below uses a different method and treats only the second index.

## Earlier proof for the second index from the boundary

2026-12-15 · Partial progress toward [Rodelet–Causse and Tevlin, §6.4, Conjecture 1](https://arxiv.org/pdf/2505.09821#page=24). The claim here is that $F(2,r-2;m)$ is unimodal for every $m\ge0$ and $r\ge4$. Reflection gives the other side. The derivation and finite certificate have been checked by their author, an AI research agent. An independent review would be useful.

## Ingredients

Use the notation of the [problem statement](../README.md). Write $G_s=G(s,2)$, $D=G_4=[3](1+q^2)$ and $B=G(2m,m)$. Let $T_i=[2m]![2i]!/([m]![i]![m+i]!)$. We invoke [Qin, Theorem 1.1](https://arxiv.org/pdf/2611.38062#page=2) for symmetric unimodality of $B=T_0,T_1,T_2$. We treat this recent preprint as an external result and have not audited its finite computations. By (87) of [Rodelet–Causse and Tevlin](https://arxiv.org/pdf/2505.09821#page=18),

$$
F(2,r-2;m)=T_2\frac{G_r G_{m+r}}{D},\quad
\frac{B}{T_2}=\frac{G_{m+2}}{D},\quad
\frac{T_1}{T_2}=\frac{[m+2]}{D}.
$$

Throughout, “centered” means to multiply a symmetric polynomial of degree $v$ by $q^{-v/2}$. We can then add symmetric expressions with the same center without carrying explicit shifts. Zero leading or trailing coefficients are also allowed when a reference degree is specified.

Products of nonnegative symmetric unimodal polynomials are unimodal. Indeed, the successive increases up to the midpoint give the multiplicities in a decomposition into centered intervals $[d]$, and the convolution of two intervals is unimodal. We also use a weaker test for a symmetric polynomial $R$ of degree $2h$. If $R_j-R_{j-2}\ge0$ for $0\le j\le h$ (negative indices count as zero), then $[2s]R$ is nonnegative and unimodal for every $s\ge1$. Its first differences are $R_j-R_{j-2s}$, nonnegative through index $h+s-1$ by parity and symmetry. When $m$ is odd, $T_2$ has odd degree $m^2-2m+4$, so its centered interval lengths are all even. Thus for $T_2R$ we only need the two-step test in this case. For even $m$ we use the usual one-step test.

## Reducing the row length by 12

All expressions in this section represent centered polynomials except when extracting coefficients, where each factor is restored to its ordinary normalization. Put $n=m+r$ and suppose $r\ge20$. In $G_r G_n$ the four numerator lengths are $r,r-1,n,n-1$, divided by $[2]^2$. Split them into the pairs $(r,n-1)$ and $(r-1,n)$ of equal sum $S=m+2r-1$. For odd $m$ take the pair with both entries even first. Otherwise either order works.

Decrease both lengths in the first pair by 12, then both in the second pair by 12. The centered identity

$$
[x][y]-[x-12][y-12]=[12][x+y-12]
$$

follows by expanding geometric series. It gives

$$
\frac{G_r G_n-G_{r-12}G_{n-12}}{D}
= W(a,b,S-12)+W(a',b',S-12),
$$

where $a,b$ are the lengths of the second pair, $a',b'$ the decreased lengths of the first, and

$$
W(u,v,w)=\frac{Q}{[2]}[u][v][w],\qquad
Q=\frac{[12]}{[3][4]}=1-q+q^3-q^5+q^6.
$$

Each $W$ is polynomial because $u+v+w$ is even. Once the two summands pass the relevant test, the proposition at $r$ follows from that at $r-12$ after multiplying by $T_2$ and adding the centered terms.

### The two tests for W

Order $u\le v$ and write $w=u+v-t$. The first summand has $t=12$ and $u\ge19$, the second $t=-12$ and $u\ge7$. If $m$ is even, $u,v$ have opposite parity in each summand. If $m$ is odd, they are both odd in the first summand and both even in the second.

In ordinary normalization the degree is $2h=u+v+w+2$. Define

$$
p_j=[q^j]\frac{Q}{(1-q)(1-q^2)}.
$$

For $j<0$ it is zero. For $j\ge0$ it is $j/2-\tfrac32\mathbf{1}_{j\text{ odd}}$ plus 1 at $j=0,1,3$ only, by direct expansion. The first differences of $W$ through $h$ are

$$
d_j=p_j-p_{j-u}-p_{j-v}-p_{j-w}+p_{j-u-v}.
$$

Terms involving $u+w$ or $v+w$ exceed $h$ in both cases. For $j<v$ these differences are nonnegative since $w\ge v$, $p_j\ge0$, and for $j\ge u$ one has $p_j-p_{j-u}\ge u/2-5/2$.

For $v\le j<u+v$ write $s=u+v-j$. Before subtracting $p_{j-w}$ the three terms have sum at least $s/2-7/2$, hence are nonnegative if $s\ge7$. If $t=-12$ and $1\le s<7$, the parity contribution to that sum is nonnegative since $u,v$ are either both even or of opposite parity. The possible deductions of 1 each from $j-u,j-v$ are absent for $s\le3$, since $u\ge7$, and cost at most $2\le s/2$ for $4\le s<7$. For $u+v\le j\le h$ in this second summand we have $j<w$ and the four linear and parity parts cancel. The only possible correction is positive at $j-u-v\in\{0,1,3\}$. This proves the ordinary test for the second summand.

For $t=12$ only $5\le s\le12$ remain, since $h=u+v-5$. Here $j-u,j-v\ge7$ and we subtract $p_{12-s}$. Direct substitution gives the following values in order of increasing $j$.

| $s$ | 12 | 11 | 10 | 9 | 8 | 7 | 6 | 5 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| opposite parities | 5 | 7 | 4 | 5 | 2 | 4 | 0 | 2 |
| both odd | 8 | 4 | 7 | 2 | 5 | 1 | 3 | −1 |

For opposite parities they are nonnegative. In the both-odd row, $d_j+d_{j-1}\ge0$ through $h$, as required by the two-step test. This completes the reduction.

## Base rows and reduction of the unbounded parameter m

It remains to handle $4\le r\le19$. For each pair $(m,r)$ we seek a decomposition of the centered product $G_r G_{m+r}$ as $DR$ plus up to two centered corrections, each of one of the forms

* $[m+2][a]$ for $1\le a\le24$ with $a\equiv m\pmod2$,
* $G_{m+2}[b]$ for $1\le b\le9$ odd.

Corrections with degree above the product are excluded. After multiplication by $T_2/D$ these give $T_1[a]$ and $B[b]$, both unimodal. The required witness thus consists of corrections making $R$ polynomial and satisfying the relevant test from the first section.

In ordinary normalization the product has degree $2m+4r-8$ and the quotient has reference degree $2h=2m+4r-12$. The shifts on the two correction types are respectively

$$
t_a=(m+4r-8-a)/2,\qquad u_b=2r-4-(b-1)/2.
$$

The accompanying **certify.py** tests the $168\cdot16=2688$ pairs $0\le m\le167$, $4\le r\le19$. It uses $[q^i]G_s=1+\lfloor\min(i,2s-4-i)/2\rfloor$ for $0\le i\le2s-4$, obtained by counting partitions into at most two parts. For a given numerator the code divides from the constant term using $D(0)=1$, retaining a quotient of length $2h+1$ and the four residual coefficients. Both the residual and the tested differences are linear in the numerator. Hence comparing the product signature to sums of correction signatures checks exact divisibility and the required inequalities, including the two initial coefficients in the parity test. Symmetry of each numerator about the product midpoint gives quotient symmetry after exact division. Failure to find a witness raises an exception.

### Why these witnesses extend

Fix $144\le M\le167$. Use the witness for $M$ at every $m=M+24z$ with $z\ge0$. Shifts remain nonnegative. Modulo $D$ the powers of $q$ repeat with period 12, and $[m+i]\equiv[M+i]$ because $[12]$ is divisible by $D$. Also $G_{m+i}\equiv G_{M+i}$ for the indices used here since $[2]$ is relatively prime to $D$. The shifts $t_a$ increase by $12z$, and $u_b$ stay fixed. This proves divisibility.

For the sign test, let coefficients at negative indices vanish and put

$$
\begin{aligned}
P_j&=[q^j]\frac1{(1-q^2)(1-q^3)(1-q^4)},\\
A_j&=P_j-P_{j-r}-P_{j-r+1}+P_{j-2r+1},\\
Z_{a,j}&=[q^j]\frac{(1-q^2)(1-q^a)}{(1-q^3)(1-q^4)},\\
V_{b,j}&=[q^j]\frac{1-q^b}{(1-q^3)(1-q^4)}.
\end{aligned}
$$

The sequences $A,Z_a,V_b$ are 12-periodic from indices $2r-1,a+2,b$ respectively, with these bounds intentionally loose. Indeed the generating function of $A$ has the numerator $(1-q^r)(1-q^{r-1})$, so all poles are simple twelfth roots of unity. The same holds for $Z_a,V_b$. Multiplying each generating function by $1-q^{12}$ therefore yields a polynomial. Its degree for $A$ is $2r+2$, for $Z_a$ is $a+7$, and for $V_b$ is $b+5$. In each case the proposed start index plus 12 exceeds this degree, proving periodicity.

For $m\ge144$ and $0\le j\le h$, the first difference of $R$ is the following expression, with one subtraction for each correction used. Direct multiplication by $1-q$ gives it, since shifts beyond $h$ contribute zero.

$$
\begin{aligned}
d_j={}& A_j-P_{j-m-r}-P_{j-m-r+1}\\
&-\sum_a Z_{a,j-t_a}\\
&-\sum_b \left(V_{b,j-u_b}-V_{b,j-u_b-m-1}-V_{b,j-u_b-m-2}\right).
\end{aligned}
$$

Use $d_{-1}=0$. We compare the pair $(d_j,d_{j-1})$ at $m$ to a pair for the same witness at $M$. Define real thresholds $x=m/2+2r-16$, $y=m/2+2r+25$, and $w=m+r-5$.

| Region at $m$ | Corresponding index at $M$ | Reason |
|---|---|---|
| $j<45$ | $j$ | The terms with moving shifts vanish. |
| $45\le j<x$ | Any integer in this region at $M$ congruent to $j$ modulo 12 | Only $A$ and the fixed $V_b$ terms may be present, all periodic. |
| $x\le j\le y$ | $j-12z$ | The $Z_a$ arguments are unchanged. The fixed terms are periodic and the tail terms still vanish. |
| $y<j<w$ | Any integer in this region at $M$ congruent to $j$ modulo 12 | The $Z_a$ terms are now periodic as well. |
| $j\ge w$ | $j-24z$ | The tail arguments are unchanged and all earlier terms are periodic. |

For the bounds, $u_b\le34$, $b\le9$, $2r-1\le37$, and $t_a\ge x$. Also $t_a+a+2\le m/2+2r+10$, and the earliest tail shifts are at least $w$. These inequalities apply to the preceding index as needed for the table. Both regions requiring arbitrary residues have width greater than 12 at $M$ even in the extreme rows. Thus the sign test for all $m$ follows from the finite witnesses. Together with the row reduction, this proves the claimed special case conditional on the stated input and certificate.

## Reproduction and provenance

Run `python3 certify.py` in this folder. The run on 2026-12-15 found 1,792 witnesses with no correction, 827 with one and 69 with two. The certificate uses integer operations only. It checks the bounded base of the argument. It does not machine-check the reductions or the underlying external theorem.

The starting point was the two-step argument for the [first index](../audit.md). A one-step difference alone did not give an induction. I derived the length-12 step from the two nontrivial factors of $D$ and isolated the two corrections by comparing $T_2$ to $T_1$ and $B$. Initial tests with no corrections left nonzero remainders in some residue classes. Trying the first correction alone still failed, for example when $m=24,r=6$. The second correction filled this gap. The search code and the two reductions were developed here.

Searches on 2026-12-15 for the names of the authors together with “super q-Narayana”, “q-factorial ratios”, “unimodality”, “Stucky”, and the case $k=2$ found no prior treatment of this special case. [Tevlin, §6](https://arxiv.org/pdf/2611.15811#page=15) compares entries along a row, and [Qin, Theorem 1.1](https://arxiv.org/pdf/2611.38062#page=2) supplies a required factor. Neither search nor attribution settles priority.

