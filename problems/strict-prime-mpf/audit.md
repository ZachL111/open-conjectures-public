# Referee and literature record

**2026-12-15.** This is an internal adversarial check by OpenAI Codex and parallel AI agents. The written proof is independent of the finite tests.

## Source and scope

Checked [Bose, Maheshwari, Miraftab and Mohammadi Mohammadi, v1](https://arxiv.org/html/2612.22408v1) against [the PDF](https://arxiv.org/pdf/2612.22408#page=24). Sections 2 and 4 require simple undirected graphs on a common labelled set, ordinary matrix multiplication and existence in the definition of strict primeness. Open Problem 1 asks for the decision complexity with no connectivity restriction. A reduction producing only connected bipartite graphs suffices because membership is proved for all inputs.

I searched before selection and again after finding the construction. Searches included arXiv abstracts and full text, MathOverflow, indexed web results, GitHub code, issues and repositories, and the [dated problem listing](https://isitsolved.com/posed). The primary source is the authors’ paper. I also checked the target repository’s index, log, branch list, recursive tree and code search for overlap. The secondary listing is dynamic.

Searches used the problem name, paper number and authors, along with combinations of *strictly prime*, *graph matrix product*, *exact factorization*, *DP-hardness*, *DP-completeness*, *SAT-UNSAT*, *matching factor*, *corona*, *one-sided duplication*, *twins*, *bipartite polarity*, *Kronecker cover*, *fixed-edge-free involution*, *part-preserving involution* and *side-swapping involution*. No earlier proof of the joint classification or theorem directly yielding it surfaced. The source was new and search indexing can lag. This check cannot establish priority.

## Closest results and their limits

| Source inspected | What it contributes | What still has to be proved |
|---|---|---|
| [Bose et al., Lemma 4.4 and Corollary 4.6](https://arxiv.org/html/2612.22408v1#S4) | A connected four-cycle-free core of minimum degree at least two, a corona and uniform doubling. Separate hardness results and membership in DP. | Doubling on one side permits failure of matching factorability. The two hardness tests must be coupled without forcing either answer. |
| [Akbari, Elahimanesh and Miraftab, Theorem 3.4 and §4](https://arxiv.org/html/2512.24864v1) | A prescribed perfect matching on the graph's vertex set is a factor exactly when its permutation preserves adjacency and fixes no edge setwise. Their four-cycle reasoning motivates the degree argument. | The doubled graph can contain four-cycles. Its compressed matrices may initially have diagonal ones. The proof establishes the needed connected version directly and covers both factor types. |
| [Abiad et al., Theorem 5.1](https://arxiv.org/html/2603.26006v1#S5.SS1) | Hardness of a fixed-point-free involution test, including on bipartite graphs. | The two tests on the same constructed graph are independent. Lemma 3 derives the source reduction directly, without invoking the restricted hardness result. |
| [Imrich and Pisanski, definition preceding Proposition 2](https://arxiv.org/abs/math/0505135) | A fixed-point-free side exchange sending no vertex to a neighbor is a bipartite polarity. | The graph covering criterion does not identify all matrix factors of the one-sided duplication or encode both inputs. |

The proof invokes no black-box hardness or graph-structure theorem. In particular it does not rely on a disconnected version of the four-cycle argument. Reversing the two factors on just one component can destroy strict primeness of a disjoint union.

## Hostile pass

| Potential failure | Check and disposition |
|---|---|
| A factor alternates between preserving and exchanging sides | Both neighborhoods at every vertex are nonempty and completely joined across the bipartition. The sign is constant along both kinds of edge. The union is connected. |
| Cancelling a singular matrix or equating unequal blocks | The explicit inverse for the corona makes the square block $D$ nonsingular. Both factors of $UW_i=D$ are square and full rank. Only then are the repeated blocks identified. |
| Compression creates entries larger than one or asymmetry | The two column sums agree by cancellation. The two row sums are their transposes. Their total is the same, so $T=T^t$. A one in every column of $W$ bounds each entry using $WT=D$. |
| A surviving diagonal entry invalidates graph degree reasoning | The proof counts diagonal ones once. The injection uses only symmetry and binary product entries. Distinct images cannot collide even if an index coincides with a walk endpoint. |
| The small factor changes on another component, or a leaf spoils propagation | The core is connected. Its vertices have degree at least three after adding leaves. Both row sums at a leaf are one. The proof propagates through a product walk without assuming that the middle vertex lies in the core. |
| A quotient permutation gives the wrong witness | A fixed right core vertex fixes its left leaf. A reversed edge forces a forbidden diagonal one at its left end. In the exchanging case the original crossing factor has degree two on the left, so it cannot be a matching. Both converse constructions check looplessness and the product. |
| A marker permutation loses information | Marker degree is at least four, internal degree is two. Paths are recovered by following degree-two vertices. Single length-five paths identify precisely the four markers of each input vertex of $Y$. |
| A reversed path fixes a vertex or edge | Exchange duplicated paths, including when endpoints are interchanged. The single path over a fixed $Y$ group instead forces a fixed middle edge. This is precisely the obstruction needed. |
| Inputs are singletons, disconnected or edgeless | Both input graphs have at least one vertex. Cross paths and the length-five paths ensure connectivity even in those cases. The source construction supplies at least the distinguished pair. |
| The SAT encoding permits a false assignment | Interchanging the two distinguished vertices enforces a bijection between the two pairs of each variable. Each permutation of a two-element set is its own inverse. A false clause fixes all its tuple vertices. A true clause translates by a nonzero vector. The empty clause and empty formula have opposite outcomes. |
| Coloring changes the automorphism problem | Every old vertex receives at least two leaves. Exactly the new leaves have degree one. Their counts recover colors, and all leaves can be paired over moving parents. |
| The complexity conclusion silently uses only separate hardness | For each difference of two NP languages the proof uses the same word with both verifiers. All four possible outcomes are addressed. The two-positive case fails strict primeness even though a matching factor exists. |
| Polynomial size depends on representation | The revised size count distinguishes vertices from matrix bits. With $m$ vertices before removing colors, the adjacency encoding after adding leaves takes $O(m^4)$ bits. Rechecked composition with the path construction and final matrix. |

No probability, infinite sum, convergence, asymptotic exchange or division by an input-dependent scalar occurs. The verifier has fixed tape count and alphabet. Gates for the certificate complements share their original input bits. The extra tape cells cover every head move in the chosen time bound. All reductions are deterministic and polynomial in their input sizes.

## Computational stress tests

The [script](verify.py) records its results in [verification.txt](verification.txt). It tests several logically distinct parts of the proof.

1. Enumerate all ordered symmetric binary pairs with the stated diagonal choices and sizes. Reject a positive product diagonal, an isolated vertex, a repeated contribution to an entry, or an asymmetric result. Check degree and propagation consequences on the appropriate surviving products.
2. Search full matrices after only the proved global side split. With $A=[D\ D]$, write $H$ with diagonal blocks $U,V$ and $K$ with rectangular upper block $W$. Solve $UW=A=WV$. Each column of $U$ must occur in a sum for a column of $A$ since $W$ has no empty row. Enumerate all symmetric zero-diagonal $U$ with those possible supports. For each remaining column equation choose a column covering the first uncovered coordinate, subtract its support and recurse. This covers each disjoint exact sum once. Require symmetry and zero diagonal on $V$. The search leaves both copies independent, multiplies the original factors and compares with a separate permutation search on the core. Counts are up to exchanging the factors.
3. Use all labelled nonempty simple graphs through order three and four additional graphs of order four, the edgeless graph, complete graph, path and star. For each ordered pair enumerate marker involutions preserving the path data with the relevant side and fixed-edge restrictions. For each positive type lift one permutation, construct the full adjacency matrices as sparse rows and compare exact walk multiplicities. All four truth combinations occur. The search covers marker actions, not all internal path bijections.
4. For zero through three variables take each set of at most four distinct normalized clauses, including the empty clause. Enumerate the allowed actions on the four variable vertices and compute their induced permutations on the actual neighborhoods of clause vertices. Compare the full set of assignments moving every clause vertex with direct Boolean evaluation. This tests the clause encoding and leaves the Turing-machine simulation to the written proof.

The full argument survived the internal audit after clarifying the encoding size and the shared certificate bits. The outstanding checks are independent mathematical review and priority confirmation. A useful first external check would be to reconstruct Lemma 1 from the two original matrix equations without assuming equal behavior of duplicate vertices.
