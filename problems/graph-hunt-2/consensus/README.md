# Fastest and slowest consensus on undirected graphs

**Candidate proofs, 2026-12-15.** [Paper](consensus.pdf), [LaTeX](main.tex), [finite checks](check.py) and [output](check.txt).

[Brewster et al., PNAS Nexus 4 (2025), Table 1 and Discussion](https://doi.org/10.1093/pnasnexus/pgaf252) ask for the correct worst-case asymptotic orders under two neutral copying rules. The discussion also asks about the gap between the known lower bound for birth–death copying and the complete graph. The questions appear in [arXiv:2503.09841v2](https://arxiv.org/abs/2503.09841v2), pp. 7 and 17. The published article is also available as a [PDF](https://research-explorer.ista.ac.at/download/20254/20280/2025_PNASNexus_Brewster.pdf). These are open questions, separate from their exact formula conjecture for a star.

Give every vertex a distinct label on a connected simple undirected graph of order $n$. At each step sample a uniform vertex and then a uniform neighbor, independently of previous steps. Under birth–death (bd) copy the vertex's label to the neighbor. Under death–birth (db) copy the neighbor's label to the vertex. Count all steps, including null updates, until the labels agree.

| Expected updates | Previously in Brewster et al. | Candidate result |
|---|---|---|
| Smallest bd | Between $\Omega(n\log n)$ and $O(n^2)$ | $\Theta(n(\log n)^3/(\log\log n)^2)$ |
| Largest bd | Between $\Omega(n^4)$ and $O(n^6\log n)$ | $\Theta(n^4)$ |
| Largest db | Between $\Omega(n^4)$ and $O(n^5\log n)$ | $\Theta(n^4)$ |
| Balanced double star, db | No table estimate | $\Theta(n^2)$ |
| Barbell with three equal parts, bd | No table estimate | $\Theta(n^3)$ |

Under any degree cap $2\le D\le n-1$ the largest expected time for **either** rule is $\Theta(n^3D)$, with absolute comparison constants. The results concern asymptotic orders. They leave the exact extremizing graphs open.

## Derivation and provenance, 2026-12-15

1. The backward arrow process gives a reversible walk in both models. [Oliveira, Theorem 1.1, arXiv:1009.0664v3](https://arxiv.org/abs/1009.0664v3) bounds coalescence by the largest mean hitting time and discusses voter duality. I used that theorem for the slowest times. The db upper bound is a direct consequence of this established comparison and standard graph hitting bounds. For bd the reciprocal edge conductances are degree products. Summing them on a shortest path and counting path neighbors gives the bound with a degree cap. Chains of stars and chains of cliques with a long path give matching lower estimates.
2. The first attempt at a fastest-time lower bound counted stationary pair collisions. It worked only at large inverse-degree mass. Testing a dense block linked to a much smaller sparse block suggested a geometric series of degree layers. A power of the degree, cut off below $\sqrt n$, then gave a low-energy survival test for walks that stay at large degrees. Sampling many such paths sharpened the lower bound by a factor of $\log n$.
3. For the upper example the ratio of layer size to degree changes slowly towards the sparse end. I added a bounded-degree tree there to hold a constant fraction of the reversible mass. Averaging a one-walk inequality over roots in this tree controls the spectrum for a pair killed when it meets. This avoids any assumption that walks arriving at a given vertex at different times coalesce.
4. [Iwamasa and Masuda, Phys. Rev. E 90 (2014), 012816](https://doi.org/10.1103/PhysRevE.90.012816) study related two-label voter and invasion models and the slow examples. Brewster et al. supply the precise all-distinct model, the gaps, and the double star and barbell. A separate exact-star claim is [listed by aiXiv](https://aixiv.online/problems/brewster-et-al-conjecture-on-absorption-time-of-star). This paper does not use or claim the exact star formula. No external code was used.

Searches before and after the derivations covered the title and authors, neutral Moran and multi-type absorption, diversity time, fastest and slowest voter and invasion processes, minimum birth–death consensus, coalescing walks, inverse degree, effective resistance, double star, barbell, quartic bounds, subquadratic times, log log, degree caps, errata, preprints, GitHub and Zenodo. I found no earlier matching fastest-bd result or simultaneous degree-cap theorem. Priority remains uncertain.

## Checks and next action

~~~sh
python3 -B check.py
~~~

For each connected simple graph up to isomorphism through five vertices, the code solves the forward label-partition and backward ancestral-set systems independently using exact arithmetic and checks the factor $n$ between the two clocks. It also checks layer sizes, biregular incidences and connectivity in small construction examples with $m=3$ deliberately fixed, and connectivity and degree caps of both slow examples through order 100. These finite checks do not verify the asymptotic proofs. Independent review should prioritize the survival argument for many killed paths, the weighted layer estimate and the killed product norm inequality.
