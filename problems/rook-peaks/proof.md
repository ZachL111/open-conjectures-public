# Separated peaks of Garsia–Remmel rook polynomials

## 1. The question and the results

Let $\lambda=(\lambda_1,\ldots,\lambda_N)$ be a partition with positive parts in nonincreasing order. Its Ferrers board consists of cells $(i,j)$ with $1\le i\le N$ and $1\le j\le\lambda_i$, in matrix coordinates. Its area is $n=\sum_i\lambda_i$. A placement of $k$ rooks uses distinct rows and distinct columns. Each rook deletes its own cell, the cells above it in its column and the cells to its left in its row. Write $d(P)$ for the size of the union of these deleted sets. Following Lewis and Morales [1], put

$$
R_k(\lambda;q)=\sum_P q^{n-d(P)},\qquad
c_d=\#\{P:d(P)=d\}.
$$

Thus $c_0,\ldots,c_n$ are the coefficients read in reverse, including any end zeros. Reversal and padding by end zeros preserve unimodality, the property of first weakly increasing and then weakly decreasing.

Lewis and Morales [1, Proposition 4] exhibited a failure of unimodality with two rooks. In Remark 6 of their October 2024 preprint they conjectured that a failure exists at **every** rank $k>1$. The February 2026 revision [2, Table 1] gives examples for ranks two through ten. We answer the general question affirmatively.

**Theorem 1.** Let $K\ge 2$ be an integer. Set

$$
m=16K^2,\qquad D=2K(m+2),\qquad L=D+K.
$$

The partition $(L,L,m^m)$, where the exponent denotes repetition, has a nonunimodal $R_k$ simultaneously for all $2\le k\le K$. Its area is $m^2+2L$.

There is also a quantitative version. Fix a real $A>1$. Say that a finite nonnegative sequence has $s$ **peaks separated by a factor $A$** if it has positive entries at indices

$$
h_1<v_1<h_2<\cdots<v_{s-1}<h_s
$$

such that $\min(c_{h_i},c_{h_{i+1}})>A c_{v_i}$ for $1\le i<s$. For $s=1$ we require one positive entry. This permits flat maxima. Maximizing in the intervals cut out by the low indices gives at least $s$ distinct local maximum plateaus, counting a possible endpoint maximum. The definition is invariant under reversal.

**Theorem 2.** For integers $K,s\ge 2$ and $A>1$, one Ferrers board gives $s$ peaks separated by a factor $A$ in every rank $2\le k\le K$. The low indices in the reversed sequences can be taken equal across those ranks. For fixed $k\ge 2$ and $A>1$, the largest such number of peaks on any board of area at most $n$ is of order $\log n$ as $n$ tends to infinity.

The first construction concentrates many placements before a specified index. Exactly two long rows then force a strict increase beyond that index. For Theorem 2 we use successive groups of rows and bound the contribution of the longest occupied row at each proposed low index. The upper bound comes from a weighted count between consecutive levels of a placement encoding.

**An example.** With $k=2$ and $\lambda=(320000^2,6400^8,128^{64})$, five values of $c_d$ give three peaks separated by a factor of two.

$$
\begin{array}{c|rrrrr}
d &212&404&6412&12820&320002\\ \hline
c_d &305378&99650&369846&131602&438783
\end{array}
$$

These are witnesses to the inequalities, without any requirement that the chosen indices be exact local extrema. They can be computed by summing the contributions of pairs of rows in (1).

## 2. Counting deletions

Number the selected rows $r_1<\cdots<r_k$. Place the rooks from bottom to top. In row $r_i$, exactly $k-i$ columns are already occupied, all of which occur in that row by monotonicity of the lengths. Choose an available column and let $y_i$ be the number of available columns strictly to its left. The permitted integers and the count of deleted cells are

$$
0\le y_i\le\lambda_{r_i}-(k-i)-1,\qquad
d(P)=\sum_{i=1}^k(r_i+y_i). \tag{1}
$$

Indeed, all $r_i-1$ cells above the new rook in its column are new deletions. Earlier rooks lie lower and use other columns. In its own row precisely the previously occupied columns were already deleted, so the new horizontal deletions number $y_i+1$. Each choice of the integers in (1) uniquely reconstructs the placement by taking the indicated available columns in order. A negative upper bound yields no choices.

In particular, given the lower rooks and the row of the top rook, a prescribed total $d$ permits at most one completion. This uniqueness will control the small coefficients. Formula (1) is the row version of the known product expansion [3, Definition 7.6 and Corollary 7.8]. The cell map $(i,j)\mapsto(j,N+1-i)$ changes our row lengths into their nondecreasing column heights and changes deletion above and to the left into deletion above and to the right. We have derived the formula here so that the degree shifts are explicit.

## 3. A single board for a range of ranks

**Proof of Theorem 1.** Fix $2\le k\le K$. Call the last $m$ rows short and the first two long. For $0\le j\le k$ put

$$
F_j=\binom mj\,m(m-1)\cdots(m-j+1),\qquad F_0=1.
$$

These are the counts for $j$ rooks confined to short rows, obtained by choosing the rows and injecting them into the columns. We always count deletions in the full board.

Each short-row rook individually deletes at most $2m+1$ cells. A placement using only short rows has $d\le k(2m+1)<D$. Some $c_h$ with $0\le h<D$ is therefore at least $F_k/D$.

Consider $d=D$ and $d=D+1$. If just one long row is used, fix the placement of the $k-1$ short-row rooks, with deletion count $d_0$. For either choice $r=1,2$ of the long row, the required integer in (1) is $d-d_0-r$. It is nonnegative since

$$
D-(k-1)(2m+1)-2\ge 2m+3k-1>0.
$$

It is at most $D$ and the allowed maximum is $L-k\ge D$. Thus both coefficients receive exactly $2F_{k-1}$ from these placements.

If both long rows are used, fix the $k-2$ short-row rooks, with deletion count $d_0$ again. The two remaining integers in (1) have sum $d-d_0-3$. It is nonnegative by $d_0\le(k-2)(2m+1)$ and $D\ge k(2m+4)$. It is at most $D-2$, so neither upper bound, $L-k$ and $L-k+1$, restricts a split. The number of splits is $d-d_0-2$, by choosing the first integer from zero through the sum. Consequently

$$
c_D\le 2F_{k-1}+(D+1)F_{k-2},\qquad
c_{D+1}-c_D=F_{k-2}>0. \tag{2}
$$

For $1\le j\le k$ we have

$$
\frac{F_{j-1}}{F_j}=\frac{j}{(m-j+1)^2}\le\frac{2K}{m^2},
$$

since $m\ge4K$ and $(3m/4)^2>m^2/2$. Also $D+1\le3Km$ because $4K+1\le Km$. Applying the ratio once and twice in (2) gives

$$
\frac{D c_D}{F_k}
\le \frac{12K^2}{m}+\frac{36K^4}{m^2}
=\frac{57}{64}<1.
$$

Thus $c_h>c_D<c_{D+1}$ with $h<D$. A weakly unimodal sequence cannot have a strict increase after it has fallen. All parameters of the board were independent of $k$. $\square$

## 4. Many separated peaks

**Construction for Theorem 2.** Set

$$
b=4K^2,\qquad u=1+\lceil 8AK^2\rceil,\qquad
m_j=b u^{s-j},\qquad N=\sum_{j=1}^s m_j,\qquad
w_j=N u^{2(j-1)}.
$$

Group $j$ consists of $m_j$ rows of length $w_j$. Arrange the groups from top to bottom in the order $s,s-1,\ldots,1$. Thus group 1 is shortest and most numerous. For a fixed rank $2\le k\le K$ write

$$
B_j=m_jw_j,\qquad D_0=0,\qquad D_j=2K w_j,\qquad
T_j=\frac{B_j^k}{k!\,D_j}\quad (1\le j\le s).
$$

The ratio of consecutive areas $B_{j+1}/B_j$ is $u$, whereas $D_{j+1}/D_j=u^2$. Consequently $T_{j+1}/T_j=u^{k-2}\ge1$. All the indices through $D_s$ lie within the area of the board since $m_s=b\ge2K$.

**Large coefficients.** For each $j$ we claim there is an $h_j$ with

$$
D_{j-1}<h_j<D_j,\qquad c_{h_j}>\tfrac12 T_j. \tag{3}
$$

Start with all $B_j^k$ ordered $k$-tuples of cells in group $j$, allowing repetitions. For any two specified positions, a fraction $1/m_j$ of all tuples have coincident rows there, and a fraction $1/w_j$ have coincident columns. Also a fraction $D_{j-1}/w_j$ have the first column coordinate at most $D_{j-1}$. The fraction excluded by any of these events is at most

$$
\binom{k}{2}\left(\frac1{m_j}+\frac1{w_j}\right)
+\frac{D_{j-1}}{w_j}
\le \frac{K(K-1)}{4K^2}+\frac{2K}{u^2}<\frac12,
$$

because $w_j\ge N\ge m_j\ge b$ and $u>8K^2$. Each surviving tuple is nonattacking and has more than $D_{j-1}$ deletions just from the horizontal segment at its first cell. Its total is at most $k(N+w_j-1)<D_j$. Each placement accounts for **at most** $k!$ surviving tuples, since the condition on the first cell can exclude some orders. More than $B_j^k/(2k!)$ placements therefore contribute to fewer than $D_j$ indices, proving (3).

**Small coefficients.** Fix $j<s$ and let $M_j=\sum_{i>j}m_i$. A placement with $d=D_j$ must use a longer row than those of group $j$, since otherwise $d\le k(N+w_j-1)<D_j$. Its top rook has only $M_j$ possible rows. Every rook has column coordinate at most $D_j$, since its own horizontal segment is part of the deleted set. The other $k-1$ rooks therefore lie in a region of at most

$$
U_j=\sum_{i\le j}B_i+M_jD_j
$$

cells. Even without the nonattacking restriction, they have at most $U_j^{k-1}/(k-1)!$ unordered choices, by counting ordered tuples of distinct cells. For each choice and top row we retain at most one completion by (1). A choice in which that row is not strictly above the remaining rooks simply contributes nothing. Thus

$$
c_{D_j}\le M_j\frac{U_j^{k-1}}{(k-1)!}. \tag{4}
$$

The finite geometric sums give $M_j\le m_j/(u-1)$ and $\sum_{i\le j}B_i\le B_j(1+1/(u-1))$. Put $x=(2K+1)/(u-1)$. It follows that $U_j\le B_j(1+x)$. Now $Kx\le(2+1/K)/(8A)<1/2$. Since $\binom{K}{t}\le K^t$, the binomial expansion gives $(1+x)^{k-1}\le(1+x)^K\le\sum_{t=0}^K(Kx)^t<2$. Dividing (4) by $T_j$ yields

$$
\frac{c_{D_j}}{T_j}
\le \frac{kD_j M_j}{B_j}\left(\frac{U_j}{B_j}\right)^{k-1}
<\frac{4K^2}{u-1}\le\frac1{2A}. \tag{5}
$$

By (3) and $T_{j+1}\ge T_j$, both neighboring high entries exceed $A c_{D_j}$. Positivity at the intervening indices follows from the next lemma. This proves the simultaneous separation with $v_j=D_j$.

## 5. A bound for every Ferrers board

**Lemma 3.** For any rank $k\ge1$, let $d_* = k(k+1)/2$, $C=k(k+1)/2+k$ and $a_e=c_{d_*+e}$, taking coefficients outside the board's range to be zero. There are no placements below $d_*$. For every integer $e\ge1$,

$$
e a_e\le(e-1+C)a_{e-1}. \tag{6}
$$

In particular, a nonzero polynomial has consecutive positive coefficients starting at $d_*$ in deletion order.

**Proof.** In (1) write $x_i=r_i-i$ and $x_0=0$. The placements at level $e$ are in bijection with the integer vectors satisfying

$$
0\le x_1\le\cdots\le x_k\le N-k,\qquad
0\le y_i\le\lambda_{i+x_i}-k+i-1,\qquad
\sum_{i=1}^k(x_i+y_i)=e.
$$

The last condition also rules out indices below $d_*$. If $k>N$ the whole claim is immediate from emptiness, so assume $k\le N$.

From each vector at level $e$, decrease one coordinate by one, assigning the following weights to the moves and omitting zero weights.

- Decreasing $y_i$ has weight $y_i$.
- Decreasing $x_i$ has weight $(k-i+1)(x_i-x_{i-1})$.

A positive weight in the second rule requires $x_i>x_{i-1}$. The new sequence remains ordered and the affected row length can only increase, so the old $y_i$ is still allowed. Thus every move of positive weight reaches level $e-1$. The identity

$$
\sum_{i=1}^k(k-i+1)(x_i-x_{i-1})=\sum_{i=1}^k x_i
$$

follows by collecting the coefficient of each $x_i$. Hence every source has outgoing weight $e$.

Fix a target $(x,y)$ at level $e-1$. For each coordinate there is at most one possible source, obtained by increasing that coordinate. Counting even invalid sources with the corresponding nonnegative weights gives the incoming bound

$$
\sum_{i=1}^k(y_i+1)+
\sum_{i=1}^k(k-i+1)(x_i+1-x_{i-1})
=e-1+C.
$$

Counting all move weights in both ways proves (6). A zero at any level forces every higher level to be zero by induction. $\square$

**Completion of Theorem 2.** For every integer $e\ge0$ put $H_e=\binom{e+C-1}{C-1}$. For $e\ge1$ on the positive support, (6) says that $a_e/a_{e-1}\le H_e/H_{e-1}$. In particular all the low entries in §4 are positive, since they lie between positive entries. For any board of area at most $n$, multiply the ratios from each low entry to the next high entry. These intervals of steps are disjoint. The comparison ratios $H_e/H_{e-1}$ are at least one, so including the unused steps on the comparison side only increases the bound. For $s\ge2$ peaks separated by a factor $A$ this gives

$$
A^{s-1}<
\prod_{j=1}^{s-1}\frac{c_{h_{j+1}}}{c_{v_j}}
\le \frac{H_n}{H_0}
=\binom{n+C-1}{C-1}\le(n+C-1)^{C-1}.
$$

Thus the number is at most $1+(C-1)\log_A(n+C-1)$, also valid for zero or one peak.

Conversely, take $K=k$ in §4. Summing the geometric series and using $u\ge2$ gives $N\le2b u^{s-1}$ and total area at most $2B_s=2bN u^{2(s-1)}\le4b^2u^{3(s-1)}$. For $n\ge4b^2u^3$ we can therefore take

$$
s=1+\left\lfloor\log_{u^3}\left(\frac{n}{4b^2}\right)\right\rfloor.
$$

Here $b,u$ depend only on $k,A$. The bounds give logarithmic order. $\square$

## 6. Computing individual coefficients

For reproducibility we describe an exact calculation even when a board is too large to list. Write $[a]_q=1+\cdots+q^{a-1}$ for $a\ge1$, with $[1]_q=1$. In a group of $m$ rows of width $w$ with $o$ rows above them, suppose $h$ rooks have already been placed below the group. For $0\le t\le\min(m,w-h)$ the generating polynomial for the additional deletions from placing $t$ rooks in the group is

$$
q^{ot+t(t+1)/2}
\prod_{i=0}^{t-1}\frac{1-q^{m-i}}{1-q^{i+1}}
\prod_{i=0}^{t-1}[w-h-i]_q. \tag{7}
$$

The last product counts the available column choices in (1). For the rows let $E(m,t)$ sum $q^{j_1+\cdots+j_t}$ over $1\le j_1<\cdots<j_t\le m$. Splitting according to use of $m$ gives

$$
E(m,t)=E(m-1,t)+q^m E(m-1,t-1).
$$

The proposed value $q^{t(t+1)/2}$ times the first product in (7) is one at $t=0$ and $q^{m(m+1)/2}$ at $t=m$. For $0<t<m$ the ratios of the two proposed summands to the proposed value are $(1-q^{m-t})/(1-q^m)$ and $q^{m-t}(1-q^t)/(1-q^m)$. Their sum is one, which proves the identity by induction in the field of rational functions. Shifting the row numbers contributes $q^{ot}$.

Multiply (7) over groups, updating $h$ from bottom to top, and sum over all choices of $t$ totaling $k$. For $k>0$ each term has $2k$ denominator factors $1-q^a$ if the $q$-integers are written as fractions. With $P$ the least common multiple of those $a$, multiply each numerator and denominator by $1+q^a+\cdots+q^{P-a}$. The resulting denominator is $(1-q^P)^{2k}$. Its reciprocal has coefficient $\binom{z+2k-1}{2k-1}$ at $q^{Pz}$ for $z\ge0$, and zero elsewhere. Indeed the $2k$ geometric series count ways of splitting $z$ units into $2k$ ordered groups, specified by placing $2k-1$ dividers among $z+2k-1$ positions. Thus one can evaluate a desired coefficient from the expanded numerator without storing all lower coefficients.

## Verification Scope

The general results follow from the counts and inequalities above. They do not depend on any computational premise. The numerical example in §1 was checked by two exact methods described in the accompanying audit.

The Python scripts compare unions of deleted cells with row enumeration on all 2,714 partitions through area 20. A separate corner recurrence tests (6) on all 35,471 partitions through area 31. Direct checks of the weighted moves cover every partition through area 16. The scripts also compute all supported coefficients in ranks 2 through $K$ for the boards of Theorem 1 with $K=2,5,12$. For the larger boards of §4 they extract selected coefficients, including six peaks separated by a factor of ten at rank two and four peaks separated by a factor of two simultaneously at ranks two, three and four.

OpenAI Codex and parallel AI agents carried out the derivation and internal reviews. There has been no human peer review or formal verification in a proof assistant.

## References

1. J. B. Lewis and A. H. Morales, [Garsia–Remmel $q$-rook numbers are not always unimodal](https://arxiv.org/html/2410.19714v1), arXiv:2410.19714v1, 25 October 2024. See the definition preceding Proposition 1, Proposition 4, equation (4) and Remark 6.
2. J. B. Lewis and A. H. Morales, [same title, revised version](https://arxiv.org/html/2410.19714v3), arXiv:2410.19714v3, 18 February 2026, Remark 6 and Table 1. [Journal article](https://doi.org/10.1080/10586458.2025.2595005), *Experimental Mathematics*.
3. H. Gluesing-Luerssen and A. Ravagnani, [Partitions of Matrix Spaces With an Application to $q$-Rook Polynomials](https://arxiv.org/abs/1811.01282v2), arXiv:1811.01282v2, 2019. See Definition 7.6 and Corollaries 7.8 and 7.10, pp. 25–26.
