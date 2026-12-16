# Global and complete forcing on subcubic bipartite graphs

## 1. Result

Let $G$ be a finite simple undirected graph with a perfect matching. Write $\mathcal M(G)$ for its perfect matchings. A set of edges $S$ is **global forcing** if the traces $M\cap S$ are distinct for distinct $M\in\mathcal M(G)$. It is **complete forcing** if $M\cap S$ is contained in no other perfect matching for every $M\in\mathcal M(G)$. Equivalently, the latter traces form an antichain indexed by the matchings, with no equal traces for distinct matchings. Write $gf(G)$ and $cf(G)$ for the minimum sizes. In each decision problem the question is whether the relevant minimum is at most a given nonnegative integer.

Lü, Deng and Wu [1, Theorems 1.1 and 1.2] establish $\Sigma_2^P$-completeness on connected matchable bipartite graphs of maximum degree at most five. Their degree question appears in §8, p. 26. We give the following answer.

**Theorem.** Both problems are $\Sigma_2^P$-complete at maximum degree three. For every fixed integer $g\ge 3$ this holds even on 2-connected bipartite graphs of girth at least $g$ in which every edge belongs to a perfect matching. At maximum degree at most two both problems are polynomial-time decidable.

More precisely, take any two languages $L_A,L_B\in\Sigma_2^P$. From two words $x,y$ one can construct in polynomial time a single graph $G$ as above and nonnegative integers $b_g,b_c$ such that

$$
 gf(G)=b_g+\mathbf 1[x\notin L_A],\qquad
 cf(G)=b_c+\mathbf 1[y\notin L_B].
$$

The two separate reductions of [1] motivate the construction. Placing their global forcing block inside a longer odd path gives a short route to the global degree bound alone. For the complete problem such a move requires a new lower-bound argument because it exposes negative tests. The simultaneous identities above also require controlling the other optimum on each input and preserving every edge in some perfect matching through the join. We use their variable paths, clause attachments, four-vertex switch and two local matching patterns, with attribution below. We first give exact formulas allowing both signs of tests. We then construct one graph for each input with a known value for the other test and join the two graphs without losing matching coverage.

For membership, guess $S$ of the required size or smaller and a perfect matching witnessing matchability. Universally quantify over two edge sets $M,N$. If they are distinct perfect matchings, require $S$ to meet $M\triangle N$ for global forcing or $M\setminus N$ for complete forcing. All tests take polynomial time. If the graph restrictions are made part of the language, one can also guess a perfect matching for each edge containing it, check the two colors and degrees, require at least three vertices for 2-connectivity, test reachability before and after each vertex deletion, and enumerate cycles of length below the fixed bound. At degree at most two each connected component is a path or cycle, by following successive edges until a path ends or closes. A matchable path has its unique matching forced from an end, and an even cycle has two disjoint alternating matchings. Their costs are respectively $(0,0)$ and $(1,2)$. Component costs add because matchings can be varied independently on just one component, and the union of valid test sets works on the whole graph. This also gives zero costs for the empty graph.

## 2. Signed tests

For an ordered pair of distinct perfect matchings $(M,N)$ a positive test $+e$ succeeds when $e\in M\setminus N$, and a negative test $-e$ when $e\in N\setminus M$. An unsigned test succeeds on either difference. For disjoint edge sets $Z,D$ in a graph $R$ define

- $a(R,Z)$ as the least number of extra unsigned tests needed to distinguish all pairs when $Z$ is tested for free,
- $b(R,Z,D)$ as the least number of extra signed tests needed to hit every ordered pair when both signs on $Z$ and the positive signs on $D$ are free.

The two signs can be purchased separately, including a negative sign on $D$. We often write $a,b$ when the marked graph is specified.

An even cycle is *conformal* if deleting its vertices leaves a perfect matching. Its two alternating edge sets are its *frames*. For $a$, one must hit every conformal cycle avoiding $Z$. For $b$, on each such cycle one must hit each frame disjoint from $D$, using a positive test on the frame or a negative test on the opposite frame. Indeed, a matching on the complement and the two frames give a pair differing only on the cycle. Conversely, at each vertex in $M\triangle N$ there is one edge of each matching, so this difference splits into vertex-disjoint alternating cycles. Each is conformal by restricting $M$ outside the cycle. If the pair agrees on $Z$, every such cycle avoids $Z$. Hitting the requisite frame of any one of them suffices. This proves the signed version of the criteria in [1, Lemma 2.2].

**Why signed tests matter.** Replacing an edge by a three-edge path introduces two vertices. Every perfect matching selects either both end edges or only the middle edge. The latter tests absence of the original edge. For global forcing the two signs have the same effect, consistent with [2, Lemma 2.7]. For complete forcing, subdividing just edge $00$ this way in $K_{3,3}$ lowers the minimum from six to five. Here the sides are indexed by $0,1,2$ and $ij$ denotes one edge.

In the original graph each pair of disjoint edges is a frame of a conformal four-cycle. The omitted edges must therefore be pairwise incident. Two distinct incident edges have a common endpoint, and a third meeting both must share it since the graph is bipartite. Thus at most three are omitted. Testing two full rows suffices, as those two images determine the matching and all traces have equal size. After subdivision, test the four edges in rows and columns $1,2$ and the new middle edge. A matching using $00$ gives one of the two diagonals of that square. Each other matching gives one of its four single edges together with the middle test, each single edge occurring once. These six traces are distinct and all have size two. Conversely, the nine four-cycles of the original graph give eighteen ordered requirements. Each signed edge test hits four, one for each choice of the other row and column. The matching correspondence means that every test after subdivision is such a test. Four tests cannot suffice.

## 3. Realizing both test systems in a subcubic graph

Assume $R$ is simple, connected, bipartite, has maximum degree at most three and has at least four vertices. Suppose every edge occurs in a perfect matching. Then every edge can also be avoided. An unavoidable edge would preclude all other edges at its endpoints, giving an isolated two-vertex component.

Choose an odd $h\ge\max(9,g)$. Replace each edge by a path of length $h$ with private internal vertices, numbering positions from either chosen endpoint. Reversal sends position $j$ to $h+1-j$ and preserves parity. An ordinary path of this type has two possible states. If both endpoints are matched along it, exactly the odd positions are chosen. If neither is, exactly the even positions are chosen. Matching the internal vertices successively proves these assertions and excludes use of just one endpoint. Call the corresponding original edge active or inactive, respectively.

Use two local modifications, each at an internal position $uv$. In each modification, the *ports* are $u,v$. The local state is on if both ports are matched within the modification, off if neither is. The internal vertices are private and even in number, so exactly one port cannot be used.

**The two-choice modification.** Keep the single edge $uv$ and put a second path of length $h$ between its ends. This generalizes the four-cycle of [1, §3.2]. Off uses the even positions of the detour. On has two possibilities, the direct edge with those same even positions, or the odd positions of the detour alone. Distinguishing the two on states takes at least one unsigned test, or at least two tests for incomparable traces, one from each direction of their difference. Testing the direct edge alone suffices within the on states for global forcing. Testing it and the first detour edge gives incomparable on traces, each containing a test absent when off.

Two further facts will be used for arbitrary test sets. With a single unsigned test distinguishing the on states, the off value agrees with some on value, since there are only two binary values. For **any** local tests the off trace is contained in the direct on trace. Keeping the direct edge unsubdivided is essential to this last assertion.

**The three-choice modification.** Use the seven-edge block from [1, §3.1, Table 2]. Delete $uv$, add private vertices $a_0,b_0,c_0,d_0$, and, abbreviating these by $a,b,c,d$ within this block, use the links

$$
 ub,\ ud,\ av,\ ab,\ ad,\ cv,\ cb.
$$

Replace each link by its own path of length $h$. In the table a link denotes its odd-position state. Every omitted link is in its even-position state.

| State | Selected links | Tests on $ud,cv$ | Tests on $ub,av,ab$ |
|---|---|---|---|
| Off | $ad,cb$ | $\varnothing$ | $\varnothing$ |
| On 1 | $ub,ad,cv$ | $cv$ | $ub$ |
| On 2 | $ud,av,cb$ | $ud$ | $av$ |
| On 3 | $ud,ab,cv$ | $ud,cv$ | $ab$ |

Tests in the last two columns use the first edge of each indicated link. To check the list, when off, $d$ needs $a$ and $c$ needs $b$. When on, either $c$ uses $b$, forcing $av,ud$, or $c$ uses $v$, leaving two choices for the matching of $u,a$ to $b,d$. The three on choices require two unsigned tests since one bit takes only two values. They require at least three tests for incomparable traces, because among subsets of a two-element set at most two are pairwise incomparable. The table realizes these costs, with all states distinguished in the unsigned case, and an on test absent when off in the complete case.

**Placement.** On a path for an edge of $D$ place the two-choice modification at position 3. On a path for an edge of $Z$ place the three-choice modification at position 3 and the two-choice modification at position 6. Leave other positions unchanged. Write $G_h(R,Z,D)$ for the result. The positions have disjoint ports. Compressing each modification to its on or off edge restores the original path rule. Every perfect matching of $R$ thus lifts, with independent choices in every on modification. In particular position 3 is on when the original edge is active, and position 6 is on when it is inactive.

**Lemma 1.** With these placements,

$$
 \begin{aligned}
 gf(G_h)&=3|Z|+|D|+a(R,Z),\\
 cf(G_h)&=5|Z|+2|D|+b(R,Z,D).
 \end{aligned}
$$

**Proof.** In either problem take any modification and choose a projected matching putting it on. Such a matching exists by use and avoidability of every edge. Fix all other choices and vary this one alone. The preceding local lower bounds are necessary inside the modification, since all outside edges remain identical. The local edge sets are disjoint. These lower bounds sum to the displayed constant terms.

For the upper bounds use the indicated optimal local tests. Realize paid unsigned or positive tests by position 1 and paid negatives by position 2. Distinct lifts of the same projected matching differ in an on choice, so local traces distinguish them, in both directions for complete forcing. For distinct projections differing on $Z$, the three-choice test detects activation. For complete forcing the two-choice test at position 6 also detects deactivation, providing the reverse direction. On $D$ the two-choice test at position 3 detects activation for complete forcing. All remaining requirements are precisely those met by the extra tests in the definitions of $a$ and $b$.

For the global lower bound ignore all surplus tests on paths for $Z$. Outside $Z$, put an unsigned test on an original edge if its whole path with modifications costs more than its local lower bound, which is zero for ordinary edges. This charges at most the total surplus. If two different projections agreed on these tests and $Z$, lift them identically on all edges of equal status. On a differing ordinary edge there are no tests. On a differing $D$ edge there is exactly one test, inside the modification, and we can choose the on option agreeing with the off value. This gives distinct lifts with identical traces, a contradiction.

For the complete lower bound project each test on an unmodified path position outside $Z$ to its positive or negative sign according to parity. Here unmodified positions include the ordinary positions on a $D$ path. The number projected is at most the surplus, since local lower bounds apply entirely within the modifications. Suppose an ordered pair $(M,N)$ escapes these signs and the free tests. Its statuses coincide on $Z$ and it has no edge of $D$ in $M\setminus N$. Lift equal statuses identically. On any differing $D$ edge, $M$ is inactive and $N$ active. Choose the direct on option in $N$. Every internal test present for $M$ there is also present for $N$, irrespective of the number of local tests. On ordinary positions this containment follows from failure of the projected signs. This contradicts complete forcing and proves the formulas. $\square$

**Graph properties.** Original degrees are unchanged. Each modified port has the adjacent ordinary path edge and two local links. Other new degrees are two or three. Each link and detour has odd length, and in the seven-link block the two parts before lengthening, up to color exchange, are $\{u,a,c\}$ and $\{v,b,d\}$. Hence the graph is simple, connected and bipartite. Any cycle using a long link or detour traverses it completely. A cycle using none can only traverse whole unbroken original replacement paths, so every cycle has length at least $h$.

Every ordinary position occurs in a lifted matching by choosing the appropriate status. In the two-choice modification the two on options together use every edge. In the three-choice table each link occurs in some row and is omitted in some row. Both port states occur, so every position on every link is allowed. Finally, a connected matchable graph of order at least four with every edge allowed has no cut vertex. After deleting any vertex, a perfect matching of the original graph shows that precisely one remaining component has odd order, the one containing its partner. Every other component would have a neighbor of the deleted vertex that could never be its partner, contradicting coverage. This proves 2-connectivity.

## 4. Preparing the two inputs

We use the definition of $\Sigma_2^P$ by a polynomial-time predicate $R_0$ and polynomial-length binary strings $s,t$ with membership given by $\exists s\,\forall t\,R_0(w,s,t)$. We will use a formula $\Psi(X,Y)$ with $p=|X|\ge 1$ and $m\ge 1$ clauses of three literals on three distinct variables each. Define

$$
 \delta(\Psi)=
 \begin{cases}
 0 & \text{if some assignment to } X \text{ has no satisfying extension},\\
 1 & \text{if every assignment to } X \text{ has a satisfying extension}.
 \end{cases}
$$

We require, in addition, that each individual variable occurs with each of its two possible values among the satisfying assignments. These need not be the same assignments for different variables.

**Lemma 2.** For any language in $\Sigma_2^P$ the formula can be obtained in polynomial time with $\delta=0$ precisely on members of the language.

**Proof.** First make a circuit accepting when $R_0(w,s,t)$ is false. For completeness, for a fixed deterministic verifier use a polynomial time bound $T$ at least the initial encoded length plus one and retain halting configurations unchanged. On each of its fixed number of tapes keep the occupied interval including the initial head plus $T+1$ extra cells on each side. A head moves at most one cell per transition. Maintain one indicator per possible state, head position on each tape, and symbol in each cell. Initialize with constants for the fixed word, machine and blank cells and the input bits or their Boolean complements for the other cells.

For each tape and symbol, OR over positions the conjunction of the head indicator and that symbol indicator. Conjoin the resulting read indicators with the current state indicator for each entry of the transition table. Exactly one such conjunction holds. OR these conjunctions according to next state, move on each tape and symbol written. A new head indicator at position $j$ is the OR over moves $d\in\{-1,0,1\}$ of the move indicator AND the previous head indicator at $j-d$, using zero beyond the interval. A cell uses the new write symbol if its old head indicator holds, and its previous symbol otherwise. These Boolean rules implement one transition and preserve valid configurations. With binary AND, OR and unary NOT they cost $O(T)$ gates per time step because the machine is fixed. Induction gives the required answer after $T$ steps, negating the output if necessary.

Give each gate its own variable and exclude every incorrect input-output row by the clause false exactly there, using a positive literal for a zero and a negative literal for a one. Fix constants and require acceptance by unit clauses. Gate arity gives width at most three. Delete tautologies and repeated identical literals within clauses. A shorter clause is padded by fresh variables to three distinct variables, taking every choice of signs on the padding as separate clauses. A true original clause satisfies all these clauses. A false one leaves one false padding clause for every setting of the fresh bits. The same rule works for width zero. Include a clause on three fresh variables if needed to make the list nonempty. With $s$ fixed, the resulting formula has a satisfying completion in $t$, gate and auxiliary variables just when some $t$ falsifies the original predicate.

Finally add two new bits $a,b$ to the first group $X$ along with $s$. Replace each clause with literals $u,v,w'$ by

$$
 (a\vee u\vee r)\ \land\
 (\neg r\vee v\vee t')\ \land\
 (\neg t'\vee w'\vee b),
$$

with fresh $r,t'$ for each clause. Put every variable outside $X$ in $Y$. These three clauses admit a completion precisely when at least one of $a,u,v,w',b$ is true. If $a$ or $u$ holds take $r=t'=0$. Otherwise take $r=1$ and $t'=0$ if $v$ holds, $t'=1$ otherwise. In the all-false case the first two clauses force $r=t'=1$ and the last fails. Thus failure of extension is possible exactly with both new bits zero and an old assignment without extension.

With both new bits one, the old variables are unrestricted and one may set each pair $r=t'$ to either common value. With $(a,b)=(0,1)$ use all pairs one, and with $(a,b)=(1,0)$ use all pairs zero. This supplies the additional promise, including for the new bits. All clauses still use three distinct variables and all steps have polynomial size. $\square$

## 5. Two marked graphs

We give full details to separate the use of the constructions of Lü, Deng and Wu [1, §§4–5] from the two simultaneous cost calculations. The underlying graphs here are their $L_\Psi$ and $R_\Psi$ **before** elimination of prescribed edges. We mark all clause attachments, use the two different kinds of test from §2, and work with the additional promise in Lemma 2.

Index the $n$ variables by $1,\ldots,n$, with the first $p$ in $X$. There are two versions, denoted $A$ and $B$. In both put white vertices $u_i,v_i,g_i$ and a black vertex $z_i$ in module $i$. Add the edges $v_i z_i$ and $z_i u_{i+1}$ with indices cyclic. In each module put two internally disjoint paths, for $s=0,1$,

$$
 u_i,\ b^s_{i0},\ a^s_{i1},\ b^s_{i1},\ \ldots,\ a^s_{im},\ b^s_{im},\ v_i.
$$

All $a$ vertices are white and all $b$ vertices black. Join $g_i$ to both $b^s_{i0}$. Use fresh internal vertices throughout. The versions differ as follows.

- In $A$ add $g_i z_i$ for $i\le p$ only.
- In $B$ insert a white $A_i^s$ and a black $B_i^s$, in that order, on each last edge $b^s_{im}v_i$. Write $d_i^s=A_i^s B_i^s$ and $\ell_i^s=B_i^s v_i$. For $i\le p$ add both $f_i^s=A_i^s B_i^{1-s}$. Thus between the pair $B_i^0,B_i^1$ and the triple $A_i^0,A_i^1,v_i$ we have a copy of $K_{2,3}$.

For clause $j$ put a white vertex $c_j^W$ and a black vertex $c_j^B$. For each of its literals let $i$ be the variable and $\tau$ the value making it true. Add

$$
 c_j^W b^{1-\tau}_{ij},\qquad a^{1-\tau}_{ij} c_j^B.
$$

In both graphs let $Z$ consist of all six attachments per clause, all $g_i b^0_{i0}$, and all $g_i z_i$ that are present. In $A$ let $D$ consist of the first two edges on both paths for each $i\le p$. In $B$ take the four edges $f_i^0,f_i^1,\ell_i^0,\ell_i^1$ for each $i\le p$. In particular $Z$ and $D$ are disjoint. The two versions each have $4p$ edges in $D$, and their $Z$ sizes are $n+6m+p$ and $n+6m$, respectively.

The paths and connectors form a connected subgraph and every other vertex has a neighbor there. Edges respect the specified colors. At most one clause attachment meets a given path vertex because the clause variables are distinct and each clause has its own index. Each $u_i,v_i$ has three incident edges. The guards $g_i$, connectors $z_i$, switch vertices and clause vertices all have degree at most three, as do the path vertices by construction.

**A default matching.** Choose $u_i b^1_{i0},g_i b^0_{i0},v_i z_i$ in every module. Pair each $a^s_{ij}$ to $b^s_{ij}$ and use both $d_i^s$ in version $B$. In each clause choose any literal and replace its indexed pair by the two corresponding clause attachments. The replacements are disjoint across clauses. One may interchange the two choices at $u_i,g_i$ independently. In particular every guard-to-path edge and every clause attachment can be used.

**Assignment cycles.** For an assignment $\nu$ take every connector and traverse the path of index $\nu_i$ in each module, using the diagonal $d_i^{\nu_i}$ in $B$. Call this a straight ring. It is conformal exactly when $\Psi(\nu)$ holds. For a satisfying assignment, on the unused paths match $g_i$ to $b^{1-\nu_i}_{i0}$, use all indexed pairs and the unused diagonals, and replace one pair per clause by the attachments of a true literal. The true literal has its two attachments on the unused path. Conversely, a false clause has every neighbor of $c_j^W$ on the ring. Its deletion leaves that vertex isolated.

In $B$ the same test holds when in each existential module the segment from $A_i^{\nu_i}$ to $v_i$ is any simple path inside the indicated $K_{2,3}$. Such a path has length two or four. In the first case the unused switch vertices are one $A$ and one $B$, adjacent in the full graph. In the second case all switch vertices are used. The unused prefix is still matched as before, and no clause attachment touches the switch. This proves the assertion for all such rings.

**Coverage and cycle types.** Since each variable can take each value in some satisfying assignment, every edge on an ordinary path or connector lies on a conformal straight ring. Either frame extends to a perfect matching. In $B$ the four-cycle formed by the two diagonals and the two crossed edges is conformal by removing the two diagonals from a default matching. In $A$ the two paths of each existential variable form a conformal cycle $Q_i$. After deleting it use $g_i z_i$ and the default matching elsewhere, choosing in each clause a literal using a variable other than $i$. There are three distinct variables, so such a choice exists. This also proves that every fallback edge $g_i z_i$ is usable. Together these arguments show that every edge of each graph is allowed.

We need to know all cycles avoiding $Z$. After deleting $Z$, the clause vertices are isolated and each guard has degree one. A cycle using one connector must use both edges at that $z_i$. The cut around each module has two connector edges and a cycle crosses the cut an even number of times. Thus every connector is used, and the cycle traverses a simple path from $u_i$ to $v_i$ in each module. This gives exactly the rings described above. A cycle without connectors lies in a single module. If it contains $u_i$ it uses both first path vertices $b^s_{i0}$. In the absence of $g_i z_i$ this isolates $g_i$ in its complement. Thus the only conformal local cycles in $A$ are the existential $Q_i$. In $B$ a local cycle avoiding $u_i$ cannot use the path prefixes, which terminate at the missing $u_i$. It must therefore lie in an existential $K_{2,3}$.

All three four-cycles of each such $K_{2,3}$ are conformal. We already checked the diagonal square. For the cycle on $B_i^0,B_i^1,A_i^s,v_i$, choose a satisfying assignment with $\nu_i=1-s$. Use the matching outside its straight ring described above, including $d_i^s$. On the ring choose the frame containing $\ell_i^{1-s}$. Removing $d_i^s$ and $\ell_i^{1-s}$ from that perfect matching leaves exactly a matching of the complement of the stated cycle. This is where the extra promise is used.

## 6. The two cost calculations

**Lemma 3.** Under the promise of Lemma 2 the marked graphs have the following extra costs.

$$
 \begin{array}{c|cc}
 &a&b\\ \hline
 A & p+\delta(\Psi)&0\\
 B & 2p+1&p+\delta(\Psi)
 \end{array}
$$

**Graph $A$.** Each of the $p$ edge-disjoint cycles $Q_i$ needs an unsigned test. At cost $p$ there is one test on one path for each existential variable. Let $\alpha_i$ be the other index. Precisely the rings with first $p$ choices $\alpha$ escape the tests. Such a conformal ring exists if and only if $\alpha$ has a satisfying extension. Conversely any $\alpha$ can be implemented by testing the first edge of each opposite path. An extra test at $v_1 z_1$ hits all rings if needed. This gives the first entry, the ring argument of [1, Lemma 4.2] with the enlarged $Z$. For the second, every local conformal cycle and every ring uses two consecutive edges in $D$, since $p\ge1$. These lie in opposite frames, so $b=0$.

**Graph $B$, unsigned cost.** Inside each existential $K_{2,3}$ the three four-cycles must all be hit. Each edge lies on two of them, so at least two tests are necessary there. With just $2p$ tests, exactly two per switch, deleting the selected edges in each switch leaves a graph on five vertices with four edges and no cycle. Indeed any cycle in $K_{2,3}$ has length four. The remaining graph is a tree, since a forest has one fewer edge than vertices per component, as follows by removing leaves. Thus for either index $s$ there is still a path from $A_i^s$ to $v_i$. Choose any satisfying assignment, which exists by the promise. Use these surviving paths in its ring. The generalized ring argument of §5 gives a conformal cycle avoiding all tests. The matching on the complement may use tested edges, which are still present in the original graph. Hence $2p$ does not suffice. Conversely delete the two diagonals at each switch from consideration by testing them. The remaining four switch edges form a tree. One connector test then hits all rings, giving exactly $2p+1$.

**Graph $B$, signed cost.** On each diagonal square the frame of the two $d$ edges has no free test. It needs a positive test on a diagonal or a negative test on a crossed edge. The squares are disjoint. Thus a budget of $p$ forces exactly one such test per square and none elsewhere.

From a positive choice $+d_i^s$ set $\alpha_i=1-s$. At a negative choice set $\alpha_i$ arbitrarily. If $\alpha$ has a satisfying extension, traverse its straight ring in order from $u_i$ to $v_i$. The white-to-black edges form one frame. It contains no selected diagonal and no edge of $D$, since the $\ell$ edges are traversed black to white. No crossed edge lies anywhere on this ring, so a negative crossed-edge test also misses the frame. Thus cost $p$ requires an assignment without a satisfying extension. In particular, one cannot simply assume that every paid test is positive.

Conversely for any $\alpha$ choose the $p$ positives $+d_i^{1-\alpha_i}$. On the diagonal square the opposite frame is covered by the free crossed edges. Each of the two four-cycles through $v_i$ uses both $\ell$ edges consecutively, covering both frames. On a ring the black-to-white frame is covered by an $\ell$ edge. In a switch a length-two path from $A_i^s$ uses either a forward crossed edge or $d_i^s$. A length-four path has the form

$$
 A_i^s,\ B_i^t,\ A_i^{1-s},\ B_i^{1-t},\ v_i.
$$

Its two white-to-black edges are both diagonals if $t=s$ and both crossed edges otherwise. In either case that frame is hit. Thus an unhit frame is possible only on a straight ring extending $\alpha$. If no satisfying extension exists the chosen tests suffice. Otherwise one more positive at $v_1 z_1$, a white-to-black edge on every ring, suffices. This proves the last entry and the lemma. $\square$

## 7. A connected graph realizing the two inputs

Take graph $A$ for the first formula and graph $B$ for the second, with existential counts $p_A,p_B$ respectively. In each graph choose the marked guard edge $g_1 b^0_{10}$ and replace it by a length-three path. Call the internal vertices $x_A,y_A$ and $x_B,y_B$ in order starting at the white guard. Join $x_A$ to $y_B$ and $x_B$ to $y_A$. Keep both internal edges. Mark all eight new edges in $Z$, dropping the two replaced ones, and keep the old $D$ sets. Denote the resulting graph by $R$ and the new sets by $Z,D$.

The graph is simple, connected, bipartite and subcubic. Each old matching pair lifts without using the two joining edges, by the odd-path rule. This proves coverage on all edges except possibly the two joining edges, because either status of each replaced edge is available. Taking both guards inactive allows the two internal middle edges to be exchanged for the two joining edges, proving coverage there as well.

Every cycle avoiding $Z$ belongs to one original graph and avoids its original marked edges in $Z$. Its conformality is unchanged. In one direction take a matching on the complement in that original graph, an arbitrary perfect matching in the other, and lift the two. This works even if an original endpoint is on the cycle, in which case the corresponding path uses its middle edge. Conversely, in a matching of the new complement each side of the join has an even number of remaining vertices, as we deleted an even cycle from one side. Hence either both joining edges or neither are used. In the former case replace them by the two internal middle edges. Now suppress both paths, selecting the old edge if the two end edges were used. This gives the required matching of the old complement.

It follows that the requirements in §2 split into two disjoint lists on disjoint edge sets. No extra test on a new edge can hit either list. The minimum costs therefore add. With $z=|Z|$, $d=|D|$ we have

$$
 \begin{aligned}
 z&=n_A+6m_A+p_A+n_B+6m_B+6,\\
 d&=4(p_A+p_B).
 \end{aligned}
$$

Apply Lemma 1 to $R$. Lemma 3 gives

$$
 \begin{aligned}
 gf(G_h)&=3z+d+p_A+2p_B+1+\delta(\Psi_A),\\
 cf(G_h)&=5z+2d+p_B+\delta(\Psi_B).
 \end{aligned}
$$

The parts preceding the two $\delta$ terms are the computable thresholds promised in §1. The base graphs have $O(n_A m_A+n_B m_B)$ vertices and edges because all variable paths have length linear in the number of clauses, and both clause counts are positive. The expansion multiplies the size by at most a constant times $h$. For fixed $g$ choose the smallest eligible $h$. The graph has a degree-three vertex, the stated girth and coverage, and is 2-connected by §3. To reduce a single language, use it for the desired input and keep the other input fixed. Together with membership this proves the theorem. $\square$

## Verification Scope

The proof derives the complexity statement from the quantified predicate definition. Its validity does not depend on finite enumeration. It adapts the graph constructions of [1] and proves all properties used here directly.

The accompanying Python checks use integer counts, exact set operations and finite searches. They compute both optima from all perfect matchings on 118 expanded examples. They also test 765 formula and quantifier splits, enumerate 94,512 conformal cycles avoiding the marked set across the two families, and check the join for all four possible pairs of answers at fixed input dimensions. On eight full expanded graphs with 2,684 to 3,972 vertices they check degree, girth, bipartiteness, 2-connectivity and matching coverage. The large examples are structural checks, without exhaustive optimization. The audit describes the algorithms and the recorded output gives the counts.

OpenAI Codex and parallel AI agents carried out the derivation and internal checks. There has been no formal proof-assistant verification or human peer review.

## References

1. H. Lü, K. Deng and T. Wu, [On the Complexity of Forcing and Anti-Forcing Parameters of Graphs](https://arxiv.org/abs/2612.13418v1), arXiv:2612.13418v1 (2026). See Theorems 1.1–1.2, Lemma 2.2, §3 and Table 2, the graphs and ring arguments of §§4–5, the subdivision correspondence in §7, and the question on p. 26.
2. Y. Zhang, Y. Wu and H. Zhang, [Excluded conformal minors of Birkhoff-von Neumann graphs with equal global forcing number and maximum anti-forcing number](https://arxiv.org/abs/2502.11391v2), arXiv:2502.11391v2 (2026), Lemma 2.7, p. 5.
