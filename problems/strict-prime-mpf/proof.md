# DP-completeness of recognizing strictly prime graphs under matrix product factorization

Bose, Maheshwari, Miraftab and Mohammadi Mohammadi [1, §6, Open Problem 1] ask

> Is Strict-Prime-MPF $\mathsf{DP}$-complete?

**Theorem.** Yes. The language is $\mathsf{DP}$-complete under polynomial-time many-one reductions, even on connected bipartite graphs.

All graphs in the decision problem are finite, simple and undirected. Factors use the same labelled vertices as the input. A factorization of $G$ is an equality $A_G=HK$ of its adjacency matrix with the ordinary integer product of two symmetric binary matrices with zero diagonal. A perfect-matching factor has every row sum one. A *nonprime witness* is a factorization in which neither factor is a perfect matching. A graph is *strictly prime* if it has a factorization and has no nonprime witness [1, §§2, 4]. In particular, a graph with no factorization is excluded.

By definition, $\mathsf{DP}=\{L_1\setminus L_2:L_1,L_2\in\mathsf{NP}\}$. Membership follows by taking the languages of factorable graphs and of graphs with a nonprime witness. Two matrices suffice as a certificate in each case. Check dimensions, symmetry, entries, diagonals, the product and, in the second case, the two row-sum conditions. This also works at orders zero and one, using the universal row-sum condition even for an empty matrix. For the restricted language one can also check connectedness and bipartiteness by graph traversal, requiring every edge to cross the two assigned colors and every vertex to be reached. The convention for connectedness of the empty graph does not affect hardness.

For hardness we control both sorts of witness in one connected graph. Existence of a matching factor encodes the first language. Existence of a nonprime witness encodes the second, independently of the first.

## 1. Two involutions on a bipartite graph

Let $B$ be a nonempty connected bipartite graph with specified sides, minimum degree at least two and no four-cycle. Consider two properties.

- $P(B)$ holds if an automorphism squaring to the identity preserves the sides and moves every vertex.
- $S(B)$ holds if an automorphism squaring to the identity exchanges the sides and fixes no edge setwise. Since it exchanges sides, the last requirement says that no vertex is adjacent to its image.

Add a private leaf $v'$ to each vertex $v$ of $B$ to obtain $Q$. Call the original vertices the core. Each leaf lies on the side opposite its parent. Write $L,R$ for the sides of $Q$. Form $G$ by leaving $L$ alone and replacing every member of $R$ by two nonadjacent copies with the same neighbors. The first copies with $L$ induce $Q$, and every second copy has a neighbor there. Thus $G$ is connected and bipartite.

**Lemma 1.** The graph $G$ admits a factorization with a perfect-matching factor exactly when $P(B)$ holds. It admits a nonprime witness exactly when $S(B)$ holds.

The corona and repeated neighborhoods are motivated by [1, Lemma 4.4], which doubles both sides. Doubling just one side permits a different reduction of the factor matrices.

### 1.1. Eliminate the repeated columns

Write $n=|V(B)|$. Both sides of $Q$ have $n$ members. The $L$-by-$R$ adjacency block $D$ is nonsingular. Indeed, with the core first and the leaves in corresponding order, the matrix of $Q$ and its inverse are

$$
\begin{pmatrix}A_B&I\\ I&0\end{pmatrix},
\qquad
\begin{pmatrix}0&I\\ I&-A_B\end{pmatrix}.
$$

Multiplication in either order gives the identity. In side order the matrix is $\left(\begin{smallmatrix}0&D\\D^t&0\end{smallmatrix}\right)$, so a nonzero vector in the kernel of $D$ would give one in the kernel of $A_Q$. We work over the rationals.

Suppose $A_G=HK$. Transposition gives $KH=HK$. Neither matrix has a zero row since $G$ has no isolated vertex and both orders give $A_G$. At any $z$, every $H$-neighbor is adjacent in $G$ to every $K$-neighbor, by the term through $z$. Thus the two nonempty neighborhoods occupy opposite sides, each entirely in one side. Mark $z$ according as its $H$-neighbors lie on its own or the opposite side. This mark agrees across an $H$-edge because that edge has the same side relation at either end. It agrees across a $K$-edge because the $K$ relation is the opposite of the $H$ relation at both ends. The union of the factors is connected since each edge of $G$ is realized by a walk in that union. Hence the mark is constant. After exchanging factors if needed, $H$ preserves sides and $K$ crosses them.

Order $G$ by $L$ and the two copies of $R$. Then

$$
 A_G=\begin{pmatrix}0&D&D\\D^t&0&0\\D^t&0&0\end{pmatrix},
\quad H=\begin{pmatrix}U&0&0\\0&V_{11}&V_{12}\\0&V_{21}&V_{22}\end{pmatrix},
\quad K=\begin{pmatrix}0&W_1&W_2\\W_1^t&0&0\\W_2^t&0&0\end{pmatrix}.
$$

All blocks are square of order $n$. From $UW_1=UW_2=D$, the matrices $U,W_1,W_2$ have full rank and $W_1=W_2=W$. The upper block row of $KH$ gives

$$
 W(V_{11}+V_{21})=W(V_{12}+V_{22})=D.
$$

Cancelling the invertible matrix $W$ shows that the two sums in parentheses are equal. Denote their common value by $T$. Transposition gives $V_{11}+V_{12}=V_{21}+V_{22}=T^t$. Summing the four blocks in both orders yields $2T=2T^t$. All entries of $T$ are nonnegative integers. Every column $j$ of $W$ contains a one, say in row $i$, so $T_{jk}\le (WT)_{ik}=D_{ik}\le1$ for every $k$. In particular $T$ is symmetric and binary, possibly with diagonal ones. Each copy of a vertex of $R$ has $H$-degree equal to the corresponding row sum of $T$.

This gives symmetric binary matrices on $Q$,

$$
 E=\begin{pmatrix}U&0\\0&T\end{pmatrix},\qquad
 F=\begin{pmatrix}0&W\\W^t&0\end{pmatrix},\qquad EF=FE=A_Q.
$$

Indeed $UW=WT=D$ and their transposes give the required blocks. The diagonal of $E$ on $L$ vanishes. The matrix $H$ is a perfect matching exactly when $E$ has every row sum one. The matrix $K$ cannot be a perfect matching since on $L$ it has positive even row sums.

### 1.2. A permutation is forced

For a symmetric binary matrix $M$ put $N_M(a)=\{b:M_{ab}=1\}$ and $d_M(a)=|N_M(a)|$. A diagonal one counts once. We give the argument including this possibility, adapting the four-cycle argument of [2, §4] and [1, §2].

If $E_{ab}=1$, every $c\in N_F(b)$ gives $(EF)_{ac}=1$. There is exactly one $d\in N_F(a)$ with $E_{dc}=1$ by $FE=EF=A_Q$. Two distinct $c$ giving the same $d$ would make $(FE)_{bd}\ge2$. This is an injection into $N_F(a)$. Interchanging $a,b$ gives equality of their $F$-degrees. The same proof exchanges $E$ and $F$. The row sums of $EF$ therefore give

$$
 d_Q(a)=\sum_{b\in N_E(a)}d_F(b)=d_E(a)d_F(a).
$$

Both degrees are positive. The two neighborhoods at $a$ are disjoint since a common member would make $(EF)_{aa}>0$. They are completely joined in $Q$ by the product through $a$. If both had at least two members, four distinct members would give a four-cycle. There is none in $Q$, since leaves cannot be on a cycle and $B$ has none.

At every leaf both degrees are one. At every core vertex exactly one is one, because its degree in $Q$ is at least three. Suppose $d_E(a)=1$ for a core vertex $a$. For any core neighbor $c$ take a walk $a,b,c$ contributing to $(EF)_{ac}$. Then $d_F(b)=d_F(a)>1$, so $d_E(b)=1$ and $d_E(c)=d_E(b)=1$. Exchanging the matrices proves the corresponding implication when $d_F(a)=1$. Connectedness of the core forces one of $E,F$ to have every row sum one. They cannot both do so.

A symmetric binary matrix with all row sums one is a permutation matrix $M$ with $M^2=I$. Since the factors commute with $A_Q$, we have $MA_Q M^t=A_Q$. Using $M_{a,p(a)}=1$, this equality says precisely that the permutation $p$ is an automorphism preserving the core and the leaves by degree. It sends $v'$ to $p(v)'$.

If $M=E$, the permutation preserves sides and has no fixed point on $L$ by the zero diagonal of $U$. A fixed core vertex on $R$ would fix its private leaf on $L$. Thus $p$ moves the entire core, giving $P(B)$, and $H$ is a perfect matching.

If $M=F$, the permutation exchanges sides. For $a\in L$,

$$
 0=E_{aa}=(A_Q F)_{aa}=(A_Q)_{a,p(a)}.
$$

Every edge has an end in $L$, so no edge is fixed setwise. This gives $S(B)$. Neither original factor is a perfect matching, since $E$ is not a permutation and $K$ has positive even degrees on $L$.

### 1.3. Lifting the witnesses

In each case extend the given automorphism $p$ of $B$ to $Q$ by $p(v')=p(v)'$.

For $P(B)$ lift $p$ to $G$ by retaining copy indices. The lift is a fixed-point-free involution preserving sides. Its permutation matrix $M$ commutes with $A_G$. The matrix $M A_G$ is symmetric, binary and has zero diagonal because no vertex is adjacent to its image. Hence $M(MA_G)=A_G$ is a factorization with a perfect matching.

For $S(B)$ the extension still sends no vertex to a neighbor, since it preserves core and leaf types and no two leaves are adjacent. Write $C_u$ for the group above $u\in V(Q)$, of size one on $L$ and two on $R$, indexed starting at one. Define $K$ by joining $C_u$ completely to $C_{p(u)}$ for each $u$. Define $H$ by joining equal indices in $C_u,C_v$ whenever $p(u)$ is adjacent to $v$ in $Q$. These groups have equal size because $u,v$ lie on the same side. The condition is symmetric since $p^2=1$ and $p$ preserves edges. It excludes $u=v$, and $K$ also has no loops. From any index in $C_u$ there is precisely one $H$ step into $C_{p(v)}$ if $uv$ is an edge of $Q$, and none otherwise. This is the only group from which a $K$ step can reach a specified member of $C_v$. Thus $HK=A_G$. The $K$-degrees on $L$ are two and the $H$-degree above a core vertex $u$ is $d_Q(p(u))\ge3$. This is a nonprime witness, proving Lemma 1.

## 2. Encoding two independent inputs

Write $I(X)$ for the existence of a fixed-point-free involutory automorphism of a nonempty simple graph $X$. Here fixed edges are allowed.

**Lemma 2.** From any two nonempty simple graphs $X,Y$ one can construct in polynomial time a graph $B$ satisfying Lemma 1 with

$$
 P(B)\ \Longleftrightarrow\ I(X),\qquad
 S(B)\ \Longleftrightarrow\ I(Y).
$$

**Construction.** On each side $s\in\{0,1\}$ introduce a marker $x_{s,i}$ for every $i\in V(X)$ and a pair of markers $y_{s,j,0},y_{s,j,1}$ for every $j\in V(Y)$. Join markers by the following paths, each time with fresh internal vertices. Length counts edges. A doubled path means two internally disjoint paths with the stated endpoints and length.

1. Use doubled paths of length three between every $x$ marker and every $y$ marker on the opposite side.
2. Within each side use doubled paths of length four for every edge of $X$ between its corresponding markers. For each edge $jk$ of $Y$ use doubled paths of length four for all four pairs between the two markers for $j$ and the two for $k$ on that side.
3. For each $j\in V(Y)$, between each of its two markers on side zero and each of its two on side one use a **single** path of length five.

There are no other edges. The lengths allow alternating sides along each path. The two sets of connections of length three link all the $x$ markers of each side with all the opposite $y$ markers. A path of length five connects these two parts of the construction. Both inputs have at least one vertex, so $B$ is connected. Degrees of $x$ and $y$ markers are respectively $4|V(Y)|+2d_X(i)$ and $2|V(X)|+4d_Y(j)+2$, each at least four. Other vertices have degree two. A cycle has to traverse at least two whole paths, hence has length at least six. The number of vertices and edges is $O(|V(X)||V(Y)|+|E(X)|+|E(Y)|+|V(X)|+|V(Y)|)$.

**Recovery.** Degrees identify the markers. The paths between markers with only internal degree-two vertices recover all lengths and multiplicities. Among these paths, those of length five have precisely the $y$ markers as their endpoints. Regarding only those paths as edges between their endpoints gives disjoint copies of $K_{2,2}$ on the $y$ markers, one for each vertex of $Y$. Thus any automorphism permutes the $Y$ groups. Two different groups are adjacent in $Y$ exactly when some path of the second type joins them. Likewise the paths of the second type among $x$ markers of a given side recover $X$ there.

An involution witnessing $P(B)$ consequently restricts on the $x$ markers of side zero to a witness for $I(X)$. An involution witnessing $S(B)$ induces a permutation squaring to the identity on the $Y$ groups. If it preserved any one group setwise, any marker in it would be exchanged with a marker of the same group on the opposite side. The unique length-five path of the construction joining those two markers would be reversed, fixing its middle edge setwise. This contradicts $S(B)$. Thus the induced permutation witnesses $I(Y)$.

**Extension.** Given a witness for $I(X)$, apply it on both sets of $x$ markers, and interchange the two markers of each $Y$ pair within each side. This preserves all path data and moves every marker. No single length-five path can be fixed as a path, because the sides are preserved and both endpoints move.

Given a witness $q$ for $I(Y)$, interchange sides on all markers, retaining $i$ on $x$ markers and sending $j$ to $q(j)$ on $y$ markers, retaining their last index. Again all path data are preserved. Now each single path goes to a different group.

In both cases consider the action on unordered pairs of endpoints carrying paths. When two such pairs are exchanged, match their paths bijectively and use the inverse correspondence going back. When a pair is fixed setwise, it carries doubled paths and we exchange those paths. Map internal vertices in order starting from an endpoint and its specified image. This squares to the identity and moves every internal vertex. It preserves or exchanges sides according to the marker action. Every edge moves to a different path and hence to a different edge. This supplies the required extensions and proves Lemma 2.

## 3. The source of hardness

Fixed-point-free involution hardness is established in the literature, including [3, Theorem 5.1]. To make the reduction self-contained we prove the precise version needed here, starting with a polynomial-time verifier.

**Lemma 3.** For each language $L_0\in\mathsf{NP}$ there is a polynomial-time map $w\mapsto X_w$ to nonempty simple graphs such that $w\in L_0$ if and only if $I(X_w)$.

**From a verifier to clauses.** Use the verifier definition of $\mathsf{NP}$ with a fixed deterministic Turing machine and a polynomially bounded binary certificate. One can require a fixed polynomial certificate length for each input length by recording the actual length in a prefix and padding the rest. Reject invalid length fields. Choose a polynomial time bound $t$ covering every padded certificate at this input length, at least the combined initial tape length plus one, and make both halting states persist unchanged.

On each tape of this fixed machine keep the initial occupied interval with $t+1$ extra cells on both ends, including the initial head position in the interval. A head moves at most one cell per step, so no transition through time $t$ needs anything outside these intervals. At each time store indicator bits for the state, the head position on each tape and the symbol in each cell. Initialize these bits with constants for $w$, separators, blank cells, head positions and the start state, and with certificate bits and their complements for binary certificate cells. Form each complement by a NOT gate from the same certificate bit.

On a given tape the read bit for symbol $a$ is the OR over positions of the conjunction of the head bit and the symbol-$a$ bit there. For each entry in the fixed transition table take the conjunction of its old state bit and its required read bits. Exactly one entry is active on a valid configuration. OR the active-entry bits for each possible next state, each tape's write symbol and each move direction. For each cell and symbol the next symbol bit is the OR of two terms, the conjunction of the old head bit with the write bit and the conjunction of the negated old head bit with the old symbol bit. The new head bit at position $i$ is the OR over moves $d\in\{-1,0,1\}$ of the move bit AND the old head bit at $i-d$, using zero outside the interval. These rules give a valid next configuration and implement the machine transition. Induction from time zero gives the acceptance bit at time $t$. Empty disjunctions are false. Replacing each multiple-input AND or OR by a chain of binary gates uses $O(t)$ gates per step because the machine is fixed. The $t$ layers can therefore be written in polynomial time.

Introduce a Boolean variable for each input or gate value, fixing constants by unit clauses and requiring the acceptance bit by a unit clause. For every gate add one clause for each assignment to its input and output bits inconsistent with its truth table. To exclude a particular assignment use a positive literal for each zero bit and a negative literal for each one bit. Such a clause fails exactly at that assignment. There are at most three bits per gate. The clauses impose exactly the gate equations, so a satisfying assignment exists precisely for an accepting certificate. Delete clauses containing opposite signs of a variable, and collapse repeated identical literals. Every remaining clause has at most three distinct variables.

**From clauses to involutions.** Temporarily distinguish classes of vertices by colors. Write $\oplus$ for addition modulo two. Use the following color classes, with a different color for each variable and each clause.

- One common class consists of two vertices $c_0,c_1$.
- For variable $i$ take four vertices $v_i(a,b)$ for $a,b\in\{0,1\}$. Join $v_i(a,b)$ to $c_a$.
- For a clause $C$ on variable set $J$ take one vertex $z_C(s)$ for every vector $s\in\{0,1\}^J$. Put $\epsilon_i=0$ for a positive occurrence in $C$ and $\epsilon_i=1$ for a negative one. Join $z_C(s)$ to precisely those $v_i(a,b)$ with $i\in J$ and $b\oplus(\epsilon_i a)=s_i$.

There are no other edges. A fixed-point-free color-preserving involution must interchange $c_0,c_1$. Thus for each variable it maps the two vertices with $a=0$ bijectively to those with $a=1$. The bijection on the second bit is either identity or a flip, each its own inverse. Consequently the action for both values of $a$ is

$$
 v_i(a,b)\longmapsto v_i(1-a,b\oplus h_i)
$$

for some bit $h_i$. The neighborhoods in each clause class distinguish all vectors $s$, since changing any coordinate changes the neighbors in the corresponding variable class. Because $(b\oplus h_i)\oplus \epsilon_i(1-a)=(b\oplus \epsilon_i a)\oplus(h_i\oplus \epsilon_i)$ over the two-element field, the action on that class must be translation by $(h_i\oplus\epsilon_i)_{i\in J}$. It moves every vector exactly when some literal of $C$ is true under the assignment $i\mapsto h_i$. For an empty clause the single empty vector would be fixed. Conversely, a satisfying assignment defines these permutations and the interchange of $c_0,c_1$. Each squares to the identity and is free. The defining equalities for all edges are preserved in both directions. This proves equivalence, including the case of no clauses.

Finally number the color classes $1,\ldots,k$ and add $j+1$ private leaves to every vertex of color $j$. Every old vertex now has degree at least two. The degree-one vertices are exactly the new leaves, so counting leaf neighbors recovers the colors. A free involution restricts to a free color-preserving one on the old vertices. Conversely match leaves by equal indices across each exchanged pair of old vertices. This extends a free involution to the uncolored graph. The graph is nonempty because it contains the pair $c_0,c_1$. Each clause contributes at most eight vertices before the leaves are added. With $m$ old vertices we have $k\le m$ classes and at most $m(m+1)$ added leaves. The final graph has $O(m^2)$ vertices and its full adjacency matrix takes $O(m^4)$ bits. This proves Lemma 3.

## 4. Completion of the reduction

Take an arbitrary language $L_1\setminus L_2$ in $\mathsf{DP}$ with $L_1,L_2\in\mathsf{NP}$. Apply Lemma 3 with their respective verifiers to the same input $w$, obtaining $X,Y$. Apply Lemma 2 to $X,Y$ and then Lemma 1 to $B$. These are polynomial-time operations, including writing the final adjacency matrix. Every factorization either has a matching factor or is a nonprime witness. A graph is therefore strictly prime precisely when the former exists and the latter does not. The two equivalences give

$$
 G\text{ is strictly prime}
 \quad\Longleftrightarrow\quad I(X)\ \land\ \neg I(Y)
 \quad\Longleftrightarrow\quad w\in L_1\setminus L_2.
$$

In particular, if both inputs are positive then the two types of witness coexist and strict primeness fails. If both are negative there is no factorization at all. This proves hardness and completes the theorem.

## Relation to previous work

The matching criterion in [2, Theorem 3.4], the four-cycle argument in [2, §4] and the uniform corona construction in [1, Lemma 4.4] motivate the proof. In the uniform construction the swap within every pair always supplies a matching factor. A disjoint union also presents an obstruction. Given two graphs of minimum degree at least two with matching factorizations, take the matching first on one component and second on the other. The companion in each pair cannot be a matching since a product of permutation matrices has row sums one. Thus the two block diagonal factors are both nonmatching. This obstructs using that union to preserve strict primeness.

The one-sided construction instead allows matching factorability to fail, and its nonsingular block forces compression without assuming that $T$ has zero diagonal. The path construction controls the resulting two distinct types of involution independently. Neither separate hardness assertion of [1, Corollary 4.6] performs this joint encoding.

## Verification Scope

The theorem follows from the arguments above. No finite search or external hardness theorem is required. The accompanying `verify.py` uses integer arithmetic and the Python standard library. The recorded output is in `verification.txt`.

- It exhausts symmetric binary matrix pairs through order five with zero diagonals and through order four with arbitrary diagonals. For simple products without isolated vertices it tests degree identities, the side relation when connected and bipartite, and the permutation conclusion when connected and four-cycle-free.
- After the side split in §1.1 it enumerates all original factor pairs, up to exchanging the factors, for bases $C_6$, $C_8$ and three internally disjoint length-three paths with common endpoints. It compares the resulting witness types with a direct permutation search.
- It checks 225 ordered input pairs in Lemma 2, exhausts admissible involutions on the markers and verifies 150 explicit factor products of order at most 2,112. It does not enumerate all full factorizations for these larger inputs.
- It compares the clause-neighborhood actions of Lemma 3 with the satisfying assignments on 21,120 formulas with at most three variables and at most four distinct normalized clauses, including the empty clause and empty formula.

These are finite checks of an informal proof. No proof assistant or human peer review was involved.

## References

1. P. Bose, A. Maheshwari, B. Miraftab and F. Mohammadi Mohammadi, [Matrix Product Factorizations: Complexity and Randomness](https://arxiv.org/html/2612.22408v1), arXiv:2612.22408v1, §§2, 4, 6, especially Lemma 4.4, Corollary 4.6 and Open Problem 1.
2. S. Akbari, M. P. Elahimanesh and B. Miraftab, [On Prime Matrix Product Factorizations](https://arxiv.org/html/2512.24864v1), arXiv:2512.24864v1, Theorem 3.4 and §4. The argument above uses connectedness and proves its own statement for binary matrices allowing diagonal entries.
3. A. Abiad, G. Coutinho, E. Juliano, V. F. dos Santos and S. Zeijlemaker, [Computing fixed point free automorphisms of graphs](https://arxiv.org/html/2603.26006v1), arXiv:2603.26006v1, §5.1, Theorem 5.1. This is background for Lemma 3.
