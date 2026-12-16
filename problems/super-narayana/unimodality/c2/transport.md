# Transport between adjacent super Catalan products

2026-12-15 · Partial result on [Rodelet–Causse and Tevlin, Conjecture 2](https://arxiv.org/pdf/2505.09821#page=24). **We obtain a candidate proof for $\min(k,l)\le30$ for every $m$ and larger index.** The criterion below concerns only Gaussian polynomials and simple rational series. A finite check in $t,P,V,y$ proves infinitely many cases since the resulting comparison is uniform in $m$ and in the larger inner index.

## Notation

Use [the Gaussian expansion](README.md), specifically the sufficient comparisons $A_y\succeq A_{y+1}$ of (A). Take $P\le V$ by symmetry and $y\ge0$. The notation $G$ and $T$ is unchanged. Reflect the sum at $i=t/2$ and group terms having the same product. For $i_0=\lceil t/2\rceil\le i\le t$, write
$$
j=t-i,\quad x=i-t/2,\quad U_i=T_iT_j,\quad a=P/2+y-x,\quad b=V/2+y+x.
$$
Let $C_i$ be $G(P,a)G(V,b)$ plus its reflection at $-x$, counting the term only once at zero. Let $D_i$ be the same sum after increasing $y$ by 1. Thus
$$
A_y=\sum_i U_i C_i,\qquad A_{y+1}=\sum_i U_i D_i.
$$
Set $h=2y+1$ and $n_i=(P^2+V^2)/4-2(y+1)^2-2x^2$. When nonzero, $D_i$ has degree $n_i$ and $C_i$ degree $n_i+2h$. Put $N=\deg U_i+n_i$, independent of $i$ since $\deg T_i=m^2+i^2-mi$. Then $A_{y+1}$ and $A_y$ are symmetric unimodal in reference degrees $N$ and $N+2h$, respectively. Indeed [Qin, Theorem 1.1](https://arxiv.org/pdf/2611.38062#page=2) gives this for the $T_i$ and [classical Gaussian unimodality](https://doi.org/10.1016/0097-3165(90)90018-R) for the two other factors. All coefficients are nonnegative. Closure under products follows from convolving centered intervals, and the terms being added have common centers.

## The proposed transfer

Define $L_j=(1+q^j)[2j-1]$ for $j\ge1$, and $L_0=1$. The polynomial weight attached to $i>i_0$ is
$$
B_i=\big(G(P,a+1)-G(P,a-2y)\big)G(V,b+1). \tag{1}
$$
Put $B_{i_0}=B_{t+1}=0$. The choice was suggested by temporarily omitting the $V$-row and summing the change of the paired $P$-row over the suffix from $i$ to $t$. The change at $i$ is
$$
G(P,a+1)-G(P,a)+G(P,a-2y-1)-G(P,a-2y)
$$
by reflection. For the formal suffix extending to infinity this telescopes to the difference in (1).

In three cases add the indicated central polynomial to $B_{30}$ in (1). These adjustments cover small deficits in the far periodic terms of (3).

| $(t,P,V,2y)$ | Addition |
|---|---|
| $(54,5,17,1)$ | $6q^{28}$ |
| $(55,4,16,1)$ | $8q^{25}(1+q)$ |
| $(55,4,18,1)$ | $274q^{34}$ |

The proof below works with any $B_i$ passing the two tests.

For any integer $n$, call a formal series $H$ admissible at $n$ if
$$
H_v\ge0\ (v\ge0),\qquad H_v\ge H_w\quad(0\le w<v,\ w+v<n),
\qquad H_v=[q^v]H.
$$
If $U$ is symmetric unimodal nonnegative of degree $e$, then
$$
[q^a](1-q)UH\ge0\qquad(2a\le e+n). \tag{2}
$$
To prove this, write $U$ as a nonnegative sum of $q^b[c]$ with $2b+c-1=e$. The coefficient contributed is $H_{a-b}-H_{a-b-c}$, taking negative indices as zero. The sum of these two indices is $2a-e-1\le n-1$, as required.

For $r=0,2h$ write $s_i=\max(0,r-(i+1-j))$. Consider the two tests

1. $B_i$ is admissible at $n_i+1$.
2. The following series is admissible at $n_i$ for both choices of $r$:
$$
H_i=\frac1{1-q}\left(C_i-q^r(D_i-B_i)-q^{s_i}\frac{L_{i+1}}{L_j} B_{i+1}\right). \tag{3}
$$

These are sufficient for (A). Indeed the factorials give
$$
\frac{U_{i+1}}{U_i}=\frac{L_{i+1}}{L_j}\frac{[m+j]}{[m+i+1]}\quad(i<t).
$$
Hence
$$
A_y-q^r A_{y+1}
=\sum_i (1-q)U_i H_i
+\sum_{i<t} q^{s_i} U_{i+1}B_{i+1}
\frac{[m+i+1]-q^{r-s_i}[m+j]}{[m+j]}. \tag{4}
$$
The first sum is coefficientwise nonnegative through index $\lfloor N/2\rfloor$ by (2). In the second sum $0\le r-s_i\le i+1-j$, so the numerator of the ratio is coefficientwise nonnegative by inclusion of intervals. Also $1/[m+j]=(1-q)/(1-q^{m+j})$. Thus (2) with $H=B_{i+1}$ makes each term nonnegative through the same index. By reversal in degree $N+2h$, the two choices of $r$ cover both ends of $A_y-A_{y+1}$. Between these ends $A_y$ dominates its own coefficient at $\lfloor N/2\rfloor$ by symmetry and unimodality, hence also the maximum of $A_{y+1}$. A zero next row is immediate. This proves the criterion.

## Finite certificates

If $K$ bounds the smaller index $k$, then the expansion has $t+d\le2K$ and $P\le d$ before interchange. After sorting the two Gaussian tops, the smaller still satisfies $P\le2K-t$. Thus it suffices to check
$$
0\le t\le2K,\quad 0\le P\le\min(t,2K-t),\quad
P\le V\le 2t-P,\quad V\equiv P\pmod2.
$$
The integer variable called `y` in both programs is **twice** the mathematical offset $y$. It starts at $(t+P)\bmod 2$, increases by 2 and need only be below $(P+V)/2$, since the next row otherwise vanishes. The [previous two cases](README.md) already handle $2y+1\ge(V-P)/2$ and $(P,V)=(0,2t)$. The latter also follows directly using $A_y=T_iT_jG(2t,2i)$ with $i=t/2+y$, whose ratio to $A_{y+1}$ is $[i+1][m+i+1]/([j][m+j])$ when the next term exists. The same two-ratio argument applies.

For a polynomial $B_i$, the program checks that a nonzero one has degree $n_i$, then compares coefficients in this entire range. For any admissibility test it suffices, in addition to nonnegativity, to compare index $v$ with $\min(v-1,n-1-v)$ when this is nonnegative. Indeed these comparisons include monotonicity up to $\lfloor n/2\rfloor$. The chosen earlier index lies in that initial interval and therefore dominates every earlier eligible one.

When $j>0$ the denominator of $H_i$ divides $1-q^{2j(2j-1)}$, since
$$
(1-q)L_j=(1+q^j)(1-q^{2j-1}).
$$
The factors on the right have disjoint roots, each simple, all of order dividing $2j(2j-1)$. Thus the coefficients of the second term
$$
H_i=\frac{C_i-q^r(D_i-B_i)}{1-q}
-\frac{q^{s_i}L_{i+1} B_{i+1}}{(1+q^j)(1-q^{2j-1})}
$$
are periodic after the numerator degree. This follows by multiplying by $1-q^{2j(2j-1)}$ before expanding. The first term is eventually constant. When $j=0$ the second term vanishes. Checking one full period beyond both numerator degrees and $n_i$ is therefore enough. If $D_i,B_i,B_{i+1}$ all vanish, admissibility follows immediately since the partial sums of $C_i$ are nondecreasing.

The C++ program `transport.cpp` implements these tests using integer polynomials. It computes Gaussian polynomials by the rectangle recurrence, and obtains the two geometric denominators by forward subtraction and addition with offsets $j,2j-1$. Compile with overflow trapping enabled. The independent Python check `explicit.py` combines the terms over $(1-q)L_j$ and divides using all the nonzero denominator coefficients at once. It uses unbounded integers.

### Arithmetic bound

For $K=30$, $P+V\le120$, so every product of a $P$-Gaussian and a $V$-Gaussian has coefficient sum at most $2^{117}$. Indeed if $V\ge48$ the maximum binomial coefficient of order $V$ is at most $2^V/8$, by direct comparison at 48 and then Pascal's recursion. Otherwise $P+V<96$. The individual Gaussians in the table are bounded by $2^{120}$. The sum of absolute values for $B_i$ is at most $2^{118}+274$ even without using its checked nonnegativity.

The numerator $Q=L_{i+1}B_{i+1}$ when used has sum of absolute values at most $238(2^{118}+274)<2^{126}$ because $i\le59$. Its construction uses shifts, one subtraction and partial sums, bounded directly by the same estimate. Both $1/(1+q^j)$ and $1/((1+q^j)(1-q^{2j-1}))$ have coefficients of absolute value at most 1. For the latter, in solutions $aj+b(2j-1)=N$ the successive possible nonnegative $a$ differ by the odd number $2j-1$, so the signs $(-1)^a$ alternate. Hence the geometric divisions are bounded by the same sum of absolute values of $Q$. The other partial sums have magnitude at most $6\cdot 2^{117}+274$. Their combination fits in signed 128-bit arithmetic.

### Reproduction

```sh
clang++ -std=c++17 -O3 -ftrapv transport.cpp -o transport
./transport 30
python3 -B explicit.py 16
```

The first run checks the entire range $K=30$. The Python check tests all shapes through $K=16$ and all three adjusted shapes. Its optional argument can be raised to 30 for a longer independent recomputation.

The [C++ log](transport.log) on 2026-12-15 records 143,405 shapes and 286,810 successful checks, one for each shape and reversal choice. The Python run passed 12,120 shapes and 24,240 checks through $K=16$, plus the three adjusted cases. These finite calculations combine with the symbolic transfer and [Gaussian expansion](README.md) to give the stated candidate bound. They do not formally verify the argument.

The transfer relation, suffix formula, three adjustments and both implementations were developed here. The [attempt log](attempts.md) records their development. Searches on 2026-12-15 included the names of the original authors, super q-Narayana log-concavity, Gaussian row convolution, first differences, coefficientwise comparisons and errata. No prior result yielding this range was located. Priority remains uncertain.
