# Euclidean distance to threshold partitions

**Candidate proofs, 2026-12-15.** [Paper](threshold-distance.pdf), [LaTeX](main.tex) and [finite checks](check.txt). The questions are in [Paul M. King, MATCH 98 (2027), pp. 171–172](https://doi.org/10.46793/match.98-1.24526). The publisher posted the [PDF](https://match.pmf.kg.ac.rs/electronic_versions/Match98/n1/match98n1_149-175.pdf) before the issue year.

King's distance is the least Euclidean distance from a graph's sorted degree list to any threshold degree list of the same length. Threshold graphs are built by successively adding an isolated or universal vertex. Their number of edges may differ from the input graph.

* Conjecture 1 fails. At order six the path and the tree with degrees $3,3,1,1,1,1$ both have squared distance four. At order 34 the path has squared distance 116, while 16 entries three and 18 entries one give 118. The path ties again at orders 32 and 33 and loses for every order from 34 onward.
* The manuscript gives the exact maximum for every order $n\ge6$ and all attaining degree lists. Its leading term is $n^{3/2}/3$ for squared distance.
* Section 6.3 requests a formula from the whole degree partition. With $b_i=d_i-i+1$ for one-based decreasing positions, the answer is $\delta^2=\sum d_i^2-2\sum_{i<j}(b_i+b_j)_+$. It takes linear arithmetic time on a sorted list.
* The same section asks whether the lower bound for trees can be improved by a factor greater than one. The best universal factor is two. Its proposed positive correction for cyclomatic number fails already on complete graphs. For connected graphs of order at least two with $r$ nonleaves and cyclomatic number $\mu$, a sharp replacement is $\delta^2\ge 2(r-2-\mu)$.

## Research record

King supplies the conjectures, distance and path formula. [Bhattacharya, Sivasubramanian and Srinivasan, Theorem 2.1](https://www.math.iitb.ac.in/~krishnan/final-polytope-degree-partitions.pdf) give the order-ideal interpretation of labeled threshold graphs. [Hammer, Ibaraki and Simeone, equation (20)](https://doi.org/10.1137/0602006) study the related threshold gap in half the sum of absolute differences.

I first computed distances recursively by deleting an isolated last vertex or a dominating first vertex of a candidate threshold partition. Lists with degrees one and three exposed the strict counterexample at order 34. Expressing the quadratic distance by the ranks of the neighbors made each edge cost additive. Counting the cells in opposite diagonals then turned the tree maximum into a problem about two sequences with steps of size at most one. Tracking the heights crossed and the residue of the unused mass gave the exact integer rule. An independent lower-bound argument uses the first two entries and the number of zeros in a threshold partition.

Searches checked King's title, author, threshold distance and threshold gap, path maximizer, nearest graphical and threshold partitions, Euclidean degree-sequence approximation, Ferrers diagrams, the dates 2026 and 2027 and arXiv. I found no earlier answer to these Euclidean tree questions. Priority remains uncertain. No external code was used.

## Reproduction

Run the following from this directory.

~~~sh
python3 -B check.py
~~~

The test compares all closest threshold lists from the formula against all binary creation sequences at orders one through nine. It also checks every tree degree list at orders six through 44 and all connected labeled graphs at orders two through six. The results are finite self-checks. A second internal pass checked the modular loss, equality patterns, negative-dominant case, graph realizations and lower-bound examples, and reproduced all saved results. The [companion paper](../threshold-spectrum/) treats the Laplacian and transmission variants. A direct machine certificate for the counterexample is next.
