# Problem selection, prior work and referee record

15 December 2026 · [Detailed proof](proof.md) · [Exact output](verification.txt)

## Three candidates

| Candidate | Screening decision |
|---|---|
| [Milanič and Uno, Question 1, September 2023](https://arxiv.org/pdf/2309.14103#page=22), finding an inclusion-minimal clique transversal | Deferred. The [later work on the upper variant](https://doi.org/10.4230/LIPIcs.MFCS.2026.99) concerns optimization. A reduction based only on deciding whether a particular set misses a maximal clique would leave a search algorithm free to return an unrelated minimal transversal. No claim about the search question is made. |
| [Xie and Xu, Conjecture 4.4, August 2024](https://arxiv.org/html/2408.09152v1), log-concavity for a weakened matroid exchange axiom | Deferred. [Recent work on two successive quotients](https://itsdavis.com/solved-conjectures/results/xie-xu-matroid-quotients/audit/) has restricted scope. The exchange rule guarantees an allowed transfer between sets of sizes two apart. It does not by itself supply the average multiplicity needed in the argument by complementary pairs. |
| [Alemany-Puig, Esteban and Ferrer-i-Cancho, December 2023, §5.3](https://arxiv.org/pdf/2312.04487v1#page=14), the success probability of bipartite MaxLA | Selected. The 2026 journal article explicitly keeps the frequency question open. The proof needs a comparison with all orientations and a limit theorem for the random cuts that can affect that comparison. It gives a distribution for the gain and an answer about exact optimality on the same probability space. |

## Primary-source audit

The [first submission](https://arxiv.org/abs/2312.04487v1) is dated 7 December 2023. The manuscript uses its PDF numbering. Some HTML conversions repeat the same conjecture number. The relevant points in that PDF are as follows.

- Page 4, §2 counts free trees up to isomorphism. Vertex-labelled trees and rooted isomorphism classes have different distributions. We derive the necessary change of probability in §4.4 of the proof.
- Page 12, §5.1 displays the two complete color-block orders. The prose just before those displays, read in isolation, only tests contiguity of the first class. The displayed orders, algorithm and zero-thistle condition agree on the two-block interpretation. In a connected tree, if every vertex has all neighbors on one side, each edge joins a source to a sink. In an optimal such arrangement, sorting the signed degrees realizes the two-block optimum. We use the displayed block definition throughout.
- Page 14, (23) counts a tree when every best bipartite arrangement is unrestrictedly optimal. This is exactly equality of the two objective values. The paper's Table 3 includes ties, and its counts through order 12 agree with our independent computation.
- Page 14, Conjecture 5.4 refers to the preceding limit formula with positive constant. The proof gives an interval for the limit. The paper's numerical suggestion near one half is not an exact equality in that conjecture. Conjecture 5.5 gives the competing decay law. We count this as one frequency problem.
- [Version 5, 9 July 2024](https://arxiv.org/pdf/2312.04487v5#page=16) keeps the frequency in (24) and the slow-decay alternative as Conjecture 4.4. The final version and [journal paper of 20 August 2026](https://doi.org/10.1007/s10878-026-01454-z) omit the numbered alternatives. Section 7 still asks how frequently the zero-thistle algorithm solves the unrestricted problem. The exact claims here are tied to the dated earlier versions.

## Search and corollary checks

Searches before selection and after deriving the method covered arXiv, full-text literature results, MathOverflow, indexed GitHub and research pages, authors' pages, journal publications, preprint catalogues and English, Catalan and Spanish query variants. Terms included the arXiv identifier, author names, “Bipartite MaxLA”, “weak bipartition”, “slow decay”, “proportion”, “zero thistles”, “maximum edge sum”, “unlabelled trees”, “signed degree counts”, “preorder”, “Brownian excursion”, “Pólya trees”, “random tree cuts” and “exact optimality”. No earlier proof of the stated probability limit, or theorem giving it as a direct consequence, surfaced. This is a dated search, with the usual limits on indexing and unpublished work.

The closest sources and the specific distinctions are recorded below. All the probability estimates, sampling identities and optimization steps used in the proof are derived there. The cited literature identifies precedents.

| Earlier work | Scope of comparison |
|---|---|
| [Alemany-Puig et al.](https://arxiv.org/pdf/2312.04487v1), §§3–5 | Levels, vertex orders, thistles, algorithm and finite data. An approximation bound on the objective ratio cannot establish equality of the optima. We compare against arbitrary orientations using all degree thresholds and a cost per majority change. |
| [Panagiotou and Stufler](https://arxiv.org/pdf/1502.07180), Lemma 4.2 and proof of Theorem 1.1, and [Gittenberger, Jin and Wallner](https://arxiv.org/pdf/1707.02144), Theorem 2 and §4.1 | The underlying branching structure, cycles and fixed vertices are established ideas. Grouping two generations makes the whole signed degree profile additive with centered block marks. |
| [Stufler](https://arxiv.org/abs/1412.6333) and [Drmota and Lladó](https://www.dmg.tuwien.ac.at/drmota/DrmotaLladoAlmostRevisedb.pdf), Lemmas 1–2 of the latter | Metric scaling of unrooted trees and scalar color fluctuations of the base tree do not determine the vector of imbalances on a family of optimally selected subtrees. The orientation score can be sensitive to degree-two vertices invisible at metric scale. |
| [Thévenin](https://arxiv.org/pdf/1812.07365), §4.1, Lemmas 4.1–4.2 | A marked conditional walk and simultaneous rotation already occur for counts of outdegrees in conditioned Galton–Watson trees. Here the number of blocks is random at fixed original size. Pinning the size path without mixing its endpoint can change the residual Gaussian law. We derive the mixture and spatial tail bounds. |
| [Kortchemski](https://arxiv.org/pdf/1106.0271#page=14), §2.2.1 | The equal-height interval relation is classical. For the objective it is necessary to realize every useful limiting interval at degree-two vertices with the correct penalty, including intervals that touch an interior minimum. |

The argument for an exact success event needs more than a continuum limit for the normalized positive gain. It rules out a tie against the best **nonempty** limiting set of flips at its positive cost. It also excludes a strictly positive but sublinear gain on the event that all limiting alternatives fall strictly short. These are separate steps in §6.

## Hostile referee pass

Four parallel AI reviews covered the deterministic comparison, conditional walks and free-tree transfer, limiting interval optimization, Gaussian boundary event, covariance estimates and literature overlap. The reviews found no unresolved proof gap. Revisions specified when the offspring law applies, placed the conditioning cutoff after every queried time, and made the use of a fresh Gaussian copy explicit. The certificate output now uses the same symbol for the coordinate lower bounds as the paper.

| Attempt to break the proof | Check or repair |
|---|---|
| A sorted order could violate its prescribed directions | The objective is a maximum over a finite product of orders and orientations. The argument requires only commuting those maxima. The all-one sign orientation does realize its sorted order. |
| An orientation could make many changes for the price of one | Count dissenting incidences. Each edge across majority signs uses one, even when one end ties. Losing $2m_v$ thresholds removes at least $m_v$ thresholds at levels two and above. The matching construction gives a separate degree-two vertex for each flip. |
| Symmetry of a free tree could bias rooting | Conditional on each rooted type the automorphism is uniform in its stabilizer. In (12) the reciprocal fixed count removes the bias. The rare case of no fixed point is counted separately using an exchanged central edge. A single vertex has both scores zero. A single edge has both scores one. The sampled orders are positive. |
| The size lattice could have a hidden period or a singular covariance | The three attainable step pairs have differences generating the full integer lattice. The exponential bound in (8) retains the local factor $1/m$ by splitting the walk. This factor matters for summing over lengths. |
| Conditioning on the size could remove part of the residual variance | At a fixed second endpoint the residual motion may have a conditional drift. Equations (9)–(10) restore the full conditional distribution given only the first endpoint. The independence used in the random rotation holds after that mixing. |
| Infinite-dimensional or time tails could invalidate a finite-coordinate calculation | The proof uses a uniform second-moment maximal bound on spatial tails, fourth moments on finite-dimensional time grids, and bounded prefix densities on both halves of the bridge. No assumption of coordinate independence is made. |
| A cut at an odd vertex could lose an entire branch | The block traversal places exactly that vertex's child blocks consecutively. The exceptional part is confined to one block. A cut inside a decoration is also confined to one block. There is no comparison of arbitrary prefixes of the original and collapsed traversals. |
| The converse cut construction could fail at a branch point | The interval proof uses levels above the endpoints for strict intervals and below them for an interior contact. Distinct local minimum heights supply lower flanking values in the latter case. Distinct target endpoint pairs have disjoint neighborhoods even if the intervals are nested. |
| A random maximizing tuple could have an atom at the critical value | For each finite Gaussian projection the radius has a density. Every positive-level path has a right-isolating direction in some finite projection. The proof uses a countable union after conditioning, without a union over the uncountable family of interval tuples. |
| A finite calculation might reverse the strict probability inequality | Section 8 specifies the signs in every truncation. Powers at the unknown radius are bounded on the correct side of a contradiction argument. The exponent tail and all unenumerated types are bounded. Substitution using just the displayed outward constants gives $1263849151/600000000<2.107<2.131$. |

## Exact verification details

Run [verify.py](verify.py) as described in the [README](README.md). The saved [output](verification.txt) is deterministic. The finite rational certificate supports the strict half bound. The remaining tests seek counterexamples to steps of the derivation.

### The covariance certificate

[covariance.py](covariance.py) enumerates multisets of rooted child types of smaller total order, retaining copies of distinct types with equal statistics. Through order ten this gives 1,205 rooted types. The script uses fractions for every series bound in §8, checks both radius inequalities and prints decimals rounded outwards. The main verifier separately checks the rounded inequalities used in the text. In particular the computed bounds are

$$
R\le 2.10550992,\qquad 4\mathbb E H\ge 2.13107378 .
$$

The calculation uses all cycle lengths via the sums $c(r),d(r)$ and the explicit tail in the radius bound. It does not truncate the probability model to small trees.

### Two independent counts for the block model

Through $n=9$ enumerate every free tree, every permutation within degree classes that preserves adjacency, and every possible fixed root. Assign weight $1/|\operatorname{Aut}(T)|$ per pair of automorphism and fixed root. Count by size $n$, fixed count $f$ and number $m$ of fixed vertices at even distance from the chosen root. Check the reciprocal fixed-count identity separately for each free tree.

Independently, take an ordered list of $m$ blocks. A block with $d$ odd fixed children and $b$ even grandchildren has offspring probability $e^{-(1+d)}d^b/(d!\,b!)$, by summing $d$ independent Poisson variables. Here $0^0=1$. Multiply the rational factors over the list, retaining total fixed count $f=\sum(1+d)$ and total child count $\sum b=m-1$. All $f$ decorations have generating function $\exp(f(A(\rho z)-A(\rho)))$ in the size variable $z$. The factor $e^{-f}\exp(-f A(\rho))$ equals $\rho^f$ by (4). After dividing out $\rho^n$, multiply by $[z^{n-f}]\exp(f A(z))$ and by the cyclic factor $1/m$ in (6). Differentiating the exponential supplies its coefficient recurrence. This gives the same 100 nonzero joint masses as the direct calculation, which examines 48,322 automorphisms including 49 without any fixed vertex.

### Orientations, cuts and arrangements

[small.py](small.py) starts at the one-vertex tree and attaches a leaf in every possible way. Removing a leaf proves coverage by induction. Recursively sorted child codes determine rooted isomorphism, so the least code over all roots identifies a free tree. The orientation search changes one edge at a time using a binary reflected Gray ordering. Direct permutation enumeration independently checks both maxima through order eight, including the restriction to two color blocks.

The score identity and incidence bounds are tested for all 70,214 orientations of orders two through ten, using a fixed root per free tree. The exact formula for the loss is tested for all 2,131 subsets of eligible cut vertices at those roots. The larger exhaustive optimum search through order twelve covers 987 free trees and 1,439,303 orientations. There are 987,537 unrestricted permutations in the independent check. These counts overlap and should not be added. The extra test $S\le2L+4$ uses $S=\|I\|^2$. A strict gain would require at least four units after multiplying by four, so (1)–(2) force $S\ge2L+6$. The seven-vertex example attains that threshold.

**Review status.** Checked internally using the analytic proof, exact arithmetic and the finite comparisons above. Human review, proof-assistant verification and independent confirmation of priority remain outstanding.
