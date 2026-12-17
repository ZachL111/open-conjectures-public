# Universal laws for independent sets in subcubic trees

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed solution to the order question · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:12:16Z · Original manuscript completed 2026-12-17T12:19:08Z

[Paper (PDF)](tree-deficits.pdf) · [TeX](main.tex) · [Exact checks](verify.py) · [Transcript](verify.txt)

## What the paper claims

[Knowledge Sense, §9.1](https://github.com/KnowledgeSense/math/blob/b95a52a54597e8b01c1a28486f2a9b29a3a54c58/preprints/Strong-Terminal-Failures-of-Log-Concavity-in-Independence-Polynomials-of-Subcubic-Trees-October-12-2026/build/source/strong-terminal-failures-of-log-concavity-in-independence-polynomials-of-subcubic-trees.tex#L658-L678) asks how many vertices are needed for $r$ consecutive failures of log-concavity by a factor $H$ at the end of an independence sequence. For $H\ge2$ the preprint gives sharp orders of growth.

| Class | Minimum vertices up to absolute constant factors |
|---|---|
| General graphs, even bipartite graphs with a perfect matching | $\Theta(r^2\log H)$ |
| Trees, even trees of maximum degree three with a perfect matching | $\Theta(r^3\log H)$ |

Both lower bounds allow the block to occur anywhere. Both constructions allow arbitrary mixtures of the two strict signs. The tree construction answers the specific upper-bound question in §9.1 for every $H\ge1$.

Choose an independent set of a tree with probability proportional to a common activity raised to its size. Subtract its size from the maximum possible size. Even on trees of maximum degree three with a perfect matching, this deficit can approximate any law on the nonnegative integers in total variation.

* For laws on $\{0,\ldots,k\}$ with $k\ge2$, the worst-case number of vertices for error $0<\epsilon\le1/8$ is $\Theta(k\log(k/\epsilon))$. The upper bound uses one activity for all target laws at the same $k,\epsilon$. The lower bound lets the activity vary by law.
* With the same construction one can approximate any polynomial with positive coefficients and constant term one by rescaling the reversed independence polynomial. The locally uniform limits are exactly the entire functions with nonnegative Taylor coefficients and constant term one.
* Write $a_s$ for the number of independent sets of size $s$ and $\alpha$ for their maximum size. At the last $r$ internal indices the vectors of ratios $a_{s-1}a_{s+1}/a_s^2$ are dense in the positive orthant. One tree can realize any mixture of ratios above $H$ and below $1/H$ for $H\ge1$ using $O(r^3\log(2H))$ vertices.

The construction prescribes strict signs in a terminal window. It makes no assertion about indices outside that window or about failure of unimodality. The application addresses an issue in the closing discussion of [Fan, pp. 17–18](https://arxiv.org/pdf/2610.18340#page=17). Fan did not state this as a numbered conjecture.

## How the construction works

A matching edge has three possible states. An oriented edge between two such pairs forbids a single transition. Binary branches implement integer weights by the recurrence $1+\prod_i F_i$ on fully occupied assignments. Attach these branches to a directed path and a neighbor at each path vertex. In the limit, the path supports a prefix of minus states followed by plus states. The length of the prefix determines the deficit and the product of successive coefficient ratios gives precisely the desired weight. The proof bounds the contribution from every other configuration. The distributional lower bound uses a law supported on the two endpoints.

For the tree order lower bound, two independent sets exchange their choices on a collection of subtrees and both erase a single separating vertex. This bounds products of coefficients far apart by products closer together. A block of strong failures forces a large jump in the logarithms of the counts, yielding the cubic bound. Additional edges in the bipartite construction enforce the prefix order even when positions are vacant, bringing the exponent down to two.

## Verification

Run `python3 -I verify.py | diff -u verify.txt -` with Python 3.10 or later. The script expands each matching pair into an ordinary tree and checks connectivity, acyclicity, the degree bound and maximum independent set size. It compares the ordinary include/exclude recurrence against a separate three-state recurrence on the contracted tree. The small cases include full polynomials.

The script also checks the 680-vertex example in the paper, including rational intervals for the three adjacent ratios. It tests all 15 uniform laws on nonempty subsets of four points at two precisions. It evaluates the full partition sum exactly to count the tail in total variation. It also checks all 62 strict sign patterns of lengths one through five at factor two with smaller parameters than the sufficient bound. The graph tests sum all compatible strings for 30 sign patterns through length four and check the coefficient bounds at the parameters of the proof. All comparisons use integers or exact rationals. The code does not certify the analytic estimates or the general theorem. To rebuild the paper, run `pdflatex main.tex` twice.

## Prior work and overlap checked on 17 December 2026

* [Galvin](https://arxiv.org/abs/2502.10654) gives failures at arbitrary single distances from the end. [Fan](https://arxiv.org/abs/2610.18340) handles individual and simultaneous odd offsets with a perfect matching. We use Fan’s matching-pair encoding.
* [Knowledge Sense, GitHub manuscript of 12 October 2026](https://github.com/KnowledgeSense/math/tree/b95a52a54597e8b01c1a28486f2a9b29a3a54c58/preprints/Strong-Terminal-Failures-of-Log-Concavity-in-Independence-Polynomials-of-Subcubic-Trees-October-12-2026) already gives arbitrarily strong failures at every one of the last $r$ internal indices on subcubic trees with $O(r^5+r^4\log(H+1))$ vertices. Its source was checked directly. We make no priority claim for that special case. Its lower bound for general graphs is reused. The proposed additions include the sharp orders for graphs and trees, mixed strict signs, arbitrary limiting ratios, and the distributional and analytic universality theorems.
* The [nearly linear construction](https://github.com/KnowledgeSense/math/blob/b95a52a54597e8b01c1a28486f2a9b29a3a54c58/preprints/Nearly-Linear-Consecutive-Log-Concavity-Failures-in-Spherically-Symmetric-Subcubic-Trees-October-12-2026/build/source/nearly-linear-consecutive-log-concavity-failures-in-spherically-symmetric-subcubic-trees.tex) and [long runs analysis](https://github.com/techno-optimist/erdos-frontier-atlas/blob/362293db4abfcb2fae1de5ec56234acab7062928/experiments/codex-tree-lab-20261216/curvature/README.md) study strict violations without a prescribed factor. Related work includes [consecutive violations](https://www.trureturing.org/research/bautista-ramos-guillen-galvan-gomez-salgado-2026-consecutive-violations/), [a linear gap](https://www.evidencepress.org/releases/tree-log-concavity-linear-gap/), [an experimental GitHub catalogue](https://github.com/techno-optimist/erdos-frontier-atlas/blob/362293db4abfcb2fae1de5ec56234acab7062928/experiments/codex-tree-lab-20261216/curvature/trees.md) and [bounds on intervals of log-concavity](https://arxiv.org/abs/2610.22098).
* Searches covered indexed web results, arXiv abstracts and full text, and GitHub code, repositories, issues and commits. Search terms combined independence polynomial, tree, perfect matching, subcubic, terminal, prescribed, consecutive, failures, log-concavity, arbitrary patterns, hard-core, deficit, maximum independent sets, limiting law, probability distributions, total variation, strong terminal failures, separator, cubic and optimal order. Searches also used Fan’s name and paper identifier. No earlier proof of the stated optimal orders, arbitrary laws or mixed sign vectors was located. Search coverage is incomplete and priority remains unconfirmed.

OpenAI Codex developed this candidate proof and verification code. Independent expert review is pending.

Run [verify.sh](verify.sh) to reproduce and compare the [saved transcript](verify.txt).
