# Two agreement thresholds for random spanning trees

[Paper (PDF)](gibbs-trees.pdf) · [Complete proof](proof.md) · [Source and referee audit](audit.md) · [Exact output](verification.txt)

**Verdict — Proved.** Both transitions in Kúsz’s Problem 2 have explicit limiting probabilities. The proof also gives an asymptotic answer to the half-mass question of Makowiec, Salvi and Sun.

**Status — Checked internally, 15 December 2026.** The open-status and priority searches found no earlier resolution. The [audit](audit.md) records the public versions inspected, a version discrepancy and the limits of these checks. Independent expert review is pending.

## Problem 2

Ágnes Kúsz, *The diameter of random spanning trees interpolating between the UST and the MST of the complete graph*, [23 October 2024, v1, page 7](https://arxiv.org/pdf/2410.18269v1#page=7), [26 November 2024, v2, page 7](https://arxiv.org/pdf/2410.18269v2#page=7). Problem 2 refers to the logarithmic losses in [Theorems 1.4 and 1.5](https://arxiv.org/pdf/2410.18269v2#page=4). The operative question is quoted verbatim below.

> can we improve these results to obtain the parameters for the phase transition up to a constant factor?

The two comparisons are as follows. Give every edge of the complete graph on $n$ vertices an independent uniform label $U_e$ in $[0,1]$. Set its conductance to $e^{-\beta_n U_e}$. Prim’s algorithm always adds the cheapest edge to a new vertex. The Aldous–Broder walk chooses each step proportionally to conductance and records each new vertex’s first entrance edge. Use the same labels and fixed starting vertex for both. Ask when they agree on every edge in order, and when the resulting weighted tree equals the minimum spanning tree as an edge set.

### Answer

| Event | Inverse temperature | Limiting probability, averaging labels and walk |
|---|---|---|
| Same final tree | $\beta_n/n^2\to a$ | $2^{-1/(2a)}$ |
| Same edges in the same discovery order | $\beta_n/n^3\to b$ | $2^{-1/(18b)}$ |

Each limit is zero at ratio zero and one at ratio infinity. The halfway points occur at $a=1/2$ and $b=1/18$. For example, at $\beta_n=n^{5/2}$ the walk produces the minimum tree with probability tending to one while the probability of following Prim’s entire order tends to zero. Theorem 1 also identifies the limiting random probabilities conditional on the labels.

## The half-mass question

Luca Makowiec, Michele Salvi and Rongfeng Sun, *Random spanning trees in random environment*, [22 October 2024, Question 6, final sentence](https://arxiv.org/html/2410.16830v1), retained in [v4, page 6](https://arxiv.org/pdf/2410.16830#page=6). Order the trees by increasing total label $H(T)=\sum_{e\in T}U_e$. The conditional probability of a tree is proportional to $e^{-\beta_n H(T)}$.

> What is the threshold $k_{0}=k_{0}(\beta_{n})$ such that $\sum_{i=1}^{k_{0}}\boldsymbol{\mathrm{P}}^{\omega}_{n,\beta_{n}}(\mathcal{T}=T_{i})\geq 1/2$?

Take the least such rank. Theorem 2 gives the mass fraction, the logarithmic size of growing ranks or the limiting rank law, according to the scale of $\beta_n$. It covers any fixed required mass in $(0,1)$. For example, whenever $n\ll\beta_n\ll n^2$,

$$
\frac{\beta_n}{n^2}\log k_0 \longrightarrow \frac{\pi^2}{12}
\quad\text{in probability}.
$$

Theorem 3 identifies the full collection of costs within $L/n^2$ of the minimum for every fixed $L$ in the limit. After scaling the gaps by $n^2$, these are all finite subset sums of Poisson points of rate $1/2$, restricted to $[0,L]$. The other questions in Question 6, including diameter as a function of rank, are separate. No solution of those diameter questions is claimed.

## Why the earlier results do not imply these laws

For the final tree, conditioning on the minimum tree and its edge labels gives independent unused-edge gaps, as observed by Kúsz. A given set of changes can interact, and several edges can compete for the same position. We factor the full partition function by conditioning successively on the minimum tree’s edges. A uniform bound on the smaller components at mergers controls the contribution of indirect routes, and a second bound controls repeated choices at a merger.

For discovery order, an unusually small gap between consecutive global labels matters only when the edges can compete at the same step. We prove that the number of such ranks divided by $n$ tends to $1/9$. Electrical exit probabilities then determine the success factor at each relevant pair. The earlier logarithmic bounds and the two-level heuristic in the literature supply neither error estimate nor this rank count.

## Reproduction

Use Python 3.10 or newer with assertions enabled. All scripts use the standard library.

~~~sh
python3 -I verify.py > actual.txt
diff -u verification.txt actual.txt
~~~

[verify.py](verify.py) checks constants, conditional target counts and trace expansions. It runs [exchanges.py](exchanges.py) and [discovery.py](discovery.py). The exact results are in [verification.txt](verification.txt). The asymptotic proof is analytic.

To reproduce the manuscript, keep [main.tex](main.tex) and [proof.tex](proof.tex) together and run the following command twice with a TeX installation including TikZ.

~~~sh
pdflatex -jobname=gibbs-trees main.tex
~~~

OpenAI Codex and parallel AI agents prepared and checked the work. It has no human peer review or formal proof-assistant certification.
