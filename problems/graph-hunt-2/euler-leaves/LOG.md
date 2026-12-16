# Source and derivation log · 2026-12-15

[Ali et al., Problem 3.1.5](https://doi.org/10.47443/dml.2026.056) asks for minimizers at fixed order and leaf count. [Khanra and Das, p. 546](https://match.pmf.kg.ac.rs/electronic_versions/Match94/n2/match94n2_525-548.pdf#page=22) supply the earlier problem. The survey's Theorem 3.1.19 already records the maximum. The fixed-degree greedy optimum is a known baseline, [Zhang, Zhang, Bass and Wang, Theorem 1.2](https://match.pmf.kg.ac.rs/electronic_versions/Match78/n2/match78n2_307-322.pdf#page=4). The [first thirteen tree minima](https://match.pmf.kg.ac.rs/electronic_versions/Match97/n3/match97n3_1281-1293.pdf) address a different ordering problem. Searches combining “Euler Sombor”, “Euler–Sombor”, “connected graphs”, “minimum”, “leaves”, both spellings of pendant/pendent, “Problem 3.1.5”, “greedy trees”, “degree sequence” and 2026 found no indexed answer covering the stated minimum problem or relevant erratum. No priority claim.

### Derivation

1. Deleting a cycle edge can create extra leaves. The remedy used here is to pass all the way to a spanning tree and then reduce its leaf count by moving branches. The uniform derivative bounds pay for these moves.
2. I initially considered balancing all internal degrees. Sorting the parent and child degrees made it possible to test a balanced list against a specific perturbation. Raising the root degree from 16 to 17 and lowering one interior degree from 16 to 15 gave a strict improvement at order 272. Thus naive global balancing fails.
3. The transfer bound instead proves exact balancing up to mean internal degree 14 and bounds the remaining search interval. A star-shaped core is possible whenever the root can accept all other nonleaves, giving the second formula. For all other cases I derived the recurrence using leaf costs as vertex terms and core costs as edge corrections. No code was copied.

### Checks

The verifier computes strict radical comparisons by doubling the precision of integer square-root intervals after collecting squarefree parts. This terminates for unequal coefficient vectors by the [linear independence of distinct squarefree radicals](https://kam.mff.cuni.cz/~klazar/tomek_pr.pdf). Equal vectors are detected directly. The recursion uses ordinary Python memory and recursion depth, which may limit large input sizes. The formulas do not depend on executing the code.

On 2026-12-15 all connected labeled graphs on 1 through 6 vertices passed. Each edge subset was generated once and connectivity checked directly. All 72 unpruned small core recurrences agreed with the shortcut formulas and direct reconstruction. For each order 3 through 33 and leaf count at least two, all internal degree partitions were compared at their greedy optima, covering 496 parameter pairs. The program also checked the strictly unbalanced optima at (272,254) and (287,268) using the pruned recurrence and rebuilt the graphs. The tests share radical arithmetic and are self-checks only.

Next action is to audit the equality and transfer arguments independently. A nonrecursive formula in the full intermediate range would refine the characterization.


Further scope check on 2026-12-15 found that the same survey also explicitly poses the remaining tree range in Problem 3.1.1. Its Theorem 3.1.5 credits Su and Deng for the small-leaf tree range. That special case is already known. The derived rules did not use that result. Additional searches for the paper title, Su and Deng and extensions to arbitrary leaf counts did not locate a full answer.

### Sharpening the degree rule · 2026-12-15

A second proof pass improved the threshold. At a vertex with at most one neighbor in the maximum-degree forest, the marginal estimate excludes the pair (16,14). This leaves just three possible degrees in the strip with mean between 15 and 16. The total sorted cost is a sum of linear functions and minima of pairs of cumulative counts. Successive differences give the three integer bounds in Theorem 1. An early extrapolation using only the lower bound on the number of nonleaves failed at 214 nonleaves and 15 extra units. Accounting for the parent slots occupied by leaves gives the extra upper bound on the nonleaf count. A separate estimate in the star case excludes smaller orders even when the mean exceeds sixteen. The star search was improved to binary search by comparing the increments before and after lowering a largest remaining degree.

The new code compares the difference formula with direct sorted sums over every three-degree list in the specified range through 60 nonleaves, and compares the convex search with direct enumeration at 735 parameter pairs. The first exception and its four radical coefficients are given in the paper.

Rechecked prior work on 2026-12-15 using the authors, leaf-count problem statements, fixed-list principle, majorization, balancing and threshold variants. [Das and Bera](https://arxiv.org/abs/2507.17246) establish the maximum. [Wang (2014)](https://doi.org/10.2478/s11533-014-0439-5) supplies the original greedy-tree principle. These sources do not supply the variable-degree calculation in this paper. No earlier general minimum or threshold formula was found in the material checked.
