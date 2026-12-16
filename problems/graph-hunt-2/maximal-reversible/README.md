# Maximal transition sums for finite reversible chains

**Candidate follow-up, 2026-12-15.** [Paper](maximal-reversible.pdf) · [LaTeX](main.tex) · [Companion counterexample for regular graphs](../maximal/)

Start a reversible chain at $x$ with $p=\pi(x)$ and choose at most $r$ observation times, where $2\le r\le n$. For every target take its largest transition probability over those times, then sum over targets. The candidate sharp upper bounds, allowing the other masses to vary, are as follows.

| Regime | Supremum |
|---|---|
| Continuous time, or even integer times | $1+(r-1)(1-p^{1/(r-1)})$ |
| Arbitrary integer times, $p\ge 1/2$ | $1/p$ |
| Arbitrary integer times, $p<1/2$, $r=2$ | $2$ |
| Arbitrary integer times, $p<1/2$, even $r\ge4$ | $2+(r-2)(1-(2p)^{2/(r-2)})$ |

The last expression is a strict upper bound at odd $r>2$ for $p<1/2$. Taking $r=n$ removes the observation budget. Theorem 5 characterizes the stationary laws preserving the sharp values. Proposition 7 shows that even with such laws, a single irreducible chain cannot approach the sharp value by varying times alone in the specified ranges.

For uniform stationary mass, the sharp leading constants for growth in $\log n$ are one in continuous time and two at arbitrary integer times, when transition weights are allowed. The simple regular graph problem has a different feasible class.

## Research record for 2026-12-15

1. The regular graph project prompted a fresh look at [Norris, Peres and Zhai, Proposition 1.5 and §9.1](https://arxiv.org/pdf/1408.0822v1#page=22). Their bound uses [Starr](https://doi.org/10.2307/1994334) and a reverse martingale as in [Rota](https://doi.org/10.1090/S0002-9904-1962-10737-X). Integrating a tail bound gives a logarithm, but ignores how many times can be used. Searching bounded martingale maxima located [Hill and Kertz, Corollary 3.4](https://doi.org/10.1090/S0002-9947-1983-0697070-7), which already gives the unrestricted finite-list martingale formula.
2. Applying that formula twice charges the whole space to each parity. I tried to telescope likelihood ratios using ordered targets. Concavity of the sum in all ratios failed, and the extra step for odd observations made the starting event overlap the selected targets. A record-increment identity instead retains the conditional expected final maximum. After conditioning on the union of the selected event and the starting event, the retained term pays for the overlap. Splitting targets by their best parity now gives a joint bound.
3. The matching examples average over nested sets. Related averaging operators occur in [Bendikov and Krupski](https://arxiv.org/abs/1308.4883). For a finite mixture the largest index in independent draws determines the power. Separating its time scales makes each successive averaging kernel accessible. Doubling the chain isolates even and odd observations.
4. To test necessity I passed to subsequential limits of finite joint laws. These retain the posterior identities on cells of positive limiting probability. Equality forces the posterior to take one positive value per step and every target to be assigned to its last positive step. This recovers the block masses. It also gives an obstruction to attaining the bound on any fixed irreducible kernel.
5. Searches before and after derivation included sharp maximal transition probabilities, the cycle question, Rota and Starr inequalities, finite-horizon martingale maxima, Markov prophet inequalities, maximal leakage for time channels and hierarchical averaging kernels. I found no matching result for the marked restriction, parity optimization and stationary mass criterion. Priority remains uncertain.

## Exact checks

Run with standard Python 3.9 or later and assertions enabled.

~~~sh
python3 -B posterior.py | diff -u posterior.txt -
python3 -B chains.py | diff -u chains.txt -
python3 -B construction.py | diff -u construction.txt -
~~~

The [posterior test](posterior.py) varies weights on eight atoms and uses three filtrations. It tests events with several conditional overlaps. The [transition test](chains.py) enumerates all symmetric weight matrices with connected support using entries from zero through three, two and one at orders two, three and four respectively. It checks all initial states and nonempty sublists of times zero through six, including every target subset for one-parity lists. The [construction test](construction.py) compares the explicit largest-index distribution with successive matrix multiplication for nine chains. The transcript reports the integer parts of a million times the sums and the theoretical limiting values. No numerical test is used in the proof. Independent review is outstanding.

The next case to study is a budget of three observations. Taking an early jump and a late observation of a near-bipartite chain gives a lower bound of $3-2p$ for $p<1/2$ using a small leakage from a two-state alternation into the rest. The parity estimate alone does not settle the maximum.
