# Compact angular frequencies when $u\ge1$

2026-12-15 · Continuation of the [local analysis](inner.md). Assume $31\le k\le l$, $m<l$, $l\ge130$, $M\ge13$ and $u=l/M\ge1$. We bound the contribution to the normalized integral (2) from $s_0\le w\le16$, where $w=s=M\theta$. We use the notation of [U](../../full.md) and the [angular proof](../angular.md).

## Lower bounds on attenuation

Use $g_w$ of U §5 and $f$ of U §3:
$$
g_w(y)=\tfrac12\log(1+\sin^2(wy/2)/\sinh^2(y/2)),\qquad
f(y)=(y/(2\sinh(y/2)))^2.
$$
The loss $A=\log(F(q)/|F(z)|)$ and $E$ both have the form of denominator sums minus numerator sums, using $g_w$ and $f$ respectively, with lengths divided by $M$. The key estimate here is
$$
A\ge c\min(w^2,1)E + h\min(k,M)
$$
for the following rational parameters.

| $w$ | $c$ | $h$ |
|---|---:|---:|
| .40 to .55 | .310 | 0 |
| .55 to .70 | .270 | 0 |
| .70 to .85 | .230 | 0 |
| .85 to 1 | .190 | .009 |
| 1 to 1.25 | .170 | .014 |
| 1.25 to 1.50 | .180 | .026 |
| 1.50 to 2 | .200 | .040 |
| 2 to 2.50 | .200 | .076 |
| 2.50 to 3 | .180 | .135 |
| 3 to 4 | .150 | .210 |
| 4 to 6 | .100 | .380 |
| 6 to 16 | .060 | .270, improved to .480 if $u\ge4$ |

### Reduction to two prefix inequalities

Fix a row and put $Q(y)=g_w(y)-c\min(w^2,1)f(y)$, $U(b)=\max(0,\sup_{y\ge b}Q(y))$. The following two estimates suffice.

* For integers $a\ge31$, $0\le j\le a$ and $b=(a+j)/M$, the sum of $Q(v/M)$ over $1\le v\le a+j$ with $j<v\le2j$ omitted is at least $aU(b)$.
* For $b=k/M$ the sum of $Q(v/M)$ over $1\le v\le k$ is at least $kU(\max(1,b))+h\min(k,M)$. For the improved constant replace 1 by 4 inside the maximum.

The second estimate covers $G(k+l,k)$. For the other lengths in the table of [the local analysis](inner.md), apply the first with $(a,j)=(m,0)$ when $k\le m$ and $(k,m)$ otherwise. All corresponding numerator lengths divided by $M$ are at least $b$.

### Continuous enclosure of the lattice sums

This is the algorithm in `compact.cpp`. It uses only integers, including signed 128-bit temporaries. The angle parameter $w$ is enclosed in $[w_-,w_+]$ with endpoints on a mesh of $10^{-5}$. Write $Z=1000$ and let $b_0,b_1$ respectively be $\min(1,2.5/w_+)$ and $\min(3,3/w_+)$ rounded down to a multiple of $1/Z$. Through $b_1$, $Q$ decreases by the first ratio bound of U §4, since $y\le3, wy\le3$ and $c\le.31$. The code checks $Q(b_0)\ge U(b_1)$ by a lower bound on the cell starting at $b_0$ and an upper bound on the whole tail starting at $b_1$. Thus the first prefix inequality holds directly for $b\le b_0$.

Let $R(v)$ be a piecewise constant lower bound on $Q(v+t)$ for $0\le t\le\delta$. Take $\delta\ge1/M$. The integral of $R$ on $[(a-1)/M,a/M]$ is at most $Q(a/M)/M$. If $b$ is in one of the intervals from $b_0$ to $1.05,1.20,1.45,1.75,2.05$ successively, use the right endpoint divided by 31 for $\delta$ since $1/M\le b/31$. Beyond these intervals use $1/13$. All these widths are rounded up to the $1/Z$ mesh. On each cell a sliding minimum over the current and following cells encloses $R$. The program does this with a deque storing potential minima in increasing value order. For the second inequality at $b<b_0$, monotonicity gives $Q(bi/k)\ge Q(b_0 i/k)$. Apply the same bound at $b_0$ with mesh step $b_0/k\le b_0/31$ and divide by $b_0$ to get the required average.

Put $I(y)=\int_0^y R(v)\,dv$, and $p=j/M$. It is enough for the first inequality to check
$$
I(b)-b U(b)\ge I(2p)-I(p)-p U(b)\qquad(0\le2p\le b).
$$
The second uses $I(b)\ge bU(\max(1,b))+h\min(1,b)$ or its improved version. In the code prefix sums represent $Z I(i/Z)$ with the extra scale $S=10^{10}$. On a cell for $b$ use the smaller endpoint of the piecewise linear $I$ and the larger endpoint of $b$. For $U(b)$ use the maximum upper bound on the current and all subsequent cells. Overestimating $U$ is valid since $b-p\ge0$.

For efficiency, each cell for $p$, with integer left index $j'$, contributes a line evaluated at $-U$. Its intercept is the maximum prefix at $2j',2j'+1,2j'+2$ minus the minimum prefix at $j',j'+1$. Its slope is $j'$. All possible cells are included as $b$ increases. The structure `Envelope` keeps the upper envelope of these lines. Slopes increase, so if the intersection of the last two lines is at or beyond the intersection of the last and new line, the middle line can be discarded. The test uses cross multiplication. Query arguments never decrease within a block, so if the second line already dominates the first at the current argument, the first can be removed for all future queries.

The mesh ends at 16. Beyond that point $g_w(y)\le2e^{-y}/(1-e^{-2y})$ and $|Q(y)-g_w(y)|\le y^2e^{-y}/(1-e^{-y})^2$. Thus $U(16)\le1/4000000$ and $Q\ge-1/20000$ on the tail, also used for cells whose shifted window crosses 16. For $b\ge16$ the integral lower bound beyond 16 costs at most $\int_{16}^\infty y^2e^{-y}dy/(1-e^{-16})^2$. This plus $bU(b)$ is below $.001$. For $p\le8$ take the upper envelope at zero for the omitted integral. For $p\ge8$ bound that integral by $\int_8^\infty 2e^{-y}dy/(1-e^{-16})<.001$. These are the checks outside the mesh.

### Elementary arithmetic

The implementation uses the same series strategy as U §5 with scale $10^{10}$ and a guard of 2,000 scaled units. It tabulates $\operatorname{sinc}(v)$ through 3 and $\sinh(v)/v$ through 8 using 33 terms. Twice the first omitted term is below one scaled unit and later ratios are below one half. In the recurrence the error after each step from rounding down increases by at most one unit plus the preceding error times $64/((2i)(2i+1))$ for step $i$. Starting at zero, the first four errors are at most $1,5,9,9$ and later ones stay below 10. Their accumulated sum is below 330 units. For sine through the first interval use monotonicity of the sinc function, rounding argument endpoints outwards at spacing $10^{-5}$. For larger arguments evaluate the absolute sine at the midpoint rounded downward, reducing by multiples of $3.14159$ to distance at most $1.571$ and using the sine bound just proved. Each multiple costs less than $10^{-5}$ additional error and the maximum distance from midpoint covers the cell by the derivative bound 1.

The ratio $|\sin(wy/2)|/\sinh(y/2)$ is rounded outwards to multiples of $10^{-5}$ and clipped to $[0,16]$. For its increasing half-log expression the program reduces the positive argument by powers of two to $[1,2]$ and uses $\log a=2\operatorname{atanh}((a-1)/(a+1))$. Nineteen terms suffice for an argument at most $1/3$ with tail below one scaled unit. The power recurrence has two floors per step with multiplier at most $1/9$, so its errors stay below three units. The accumulated error in one logarithm is below 160 units, including division by odd indices and the factor 2. At most eight copies of $\log 2$ are used. This proves the guard suffices. For $f$, use its monotonicity and the bounds on the hyperbolic table with directed rounding.

## Integral

Put $B=\sqrt{1+w^2}$. The multiplier in (2) has normalized modulus at most the minimum of $B^4$, $B\exp(3wB/(2M))$ by the local argument, and $110 B$. For the latter bound use the exponential estimate when $M\ge90$. Otherwise the normalized modulus of $r_a$ is at most $\coth(a/(2M))\le1+2M/a$. At most two of the three factors have $a<l$. Use $a\ge31$ for those and $\coth(1/2)<2.17$ for the remaining one. If $M<31$, then $u\ge4$ and $\beta\ge1$. In this case the bound improves to $5B$ by $\coth(1/2)^2\coth(2)<5$.

The script `compact_tail.py` takes upper rectangles of width $.01$ in $w$, using the right endpoint for the multiplier and the left endpoint for $a=c\min(w^2,1)$. Maximize $\sqrt{2E}e^{-2aE}$ over $E\ge E_0$ at $\max(E_0,1/(4a))$ and multiply by $e^{-2h\min(k,M)}$. The scalar enclosures use the integer square roots and exponential bounds of U. The resulting losses are below $.36$ for $1\le u\le1.25$ and $.25$ otherwise.

```sh
clang++ -std=c++17 -O3 -ftrapv compact.cpp -o compact
./compact
python3 -B compact_tail.py
```

The compact checks were developed here and run on 2026-12-15. See [compact.log](compact.log).
