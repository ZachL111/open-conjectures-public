# Hitting can tolerate more bias than cover at bounded degree

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate solution · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:12:16Z · Original manuscript completed 2026-12-17T12:26:40Z

[Paper (PDF)](bounded-separation.pdf) · [LaTeX](main.tex) · [Sanity checks](verify.py) · [Transcript](verify.txt)

Take the largest relative perturbation of each transition that a random walk can tolerate before a given worst-case mean time grows by a fixed factor $C>1$. The adversary observes the whole past. We propose a sequence of simple graphs of maximum degree 42 on which

- the hitting-time tolerance has order $1/\ln n$,
- the cover-time tolerance has order $1/(\ln n\ln\ln n)$.

The ratio of the first to the second therefore tends to infinity. No claim of optimal separation is made. The [companion paper on comparison](../walk-robustness/) supplies the all-pairs transfer lemma and current estimates. A [second construction](../reverse-robustness/) has growing degree and gives exact limiting profiles.

The graph is a product of an expander with a second expander carrying a sparse set of paths. A single extra path attached after taking the product controls the largest hitting time. The number of long branches matters. Attaching them at every root would invalidate the stationary mass estimate. The proof uses a fraction at most $1/D^2$, where $D$ is their length. There are still enough tips for Matthews’ lower bound.

## Sources and search

[Zuckerman, ITCS 2026, Conjecture 1.17](https://doi.org/10.4230/LIPIcs.ITCS.2026.118) asks for two-sided comparison. The [Evidence Press counterexample](https://evidencepress.org/releases/cover-time-robustness-separation/) and [EDGE manuscripts](https://github.com/LUOLINGc325/EDGE-Public/tree/4f75565f8866404e125c7fa130d5987599e8f70e/papers/bounded-degree-cover-hitting-separation) give larger cover tolerance than hitting tolerance. Both explicitly discuss the remaining reverse direction. Our question is whether hitting tolerance can be larger by an unbounded factor. The draft uses the current estimates of the companion paper and [Friedman’s expander theorem](https://arxiv.org/abs/cs/0405020).

On 17 December 2026 we searched web-indexed proceedings, arXiv, Hexagon, Evidence Press and GitHub, including direct GitHub repository, file and commit searches. Terms included “cover-time robustness”, “hitting-time robustness” with “converse”, reverse comparison, bounded degree, Zuckerman and separation. The matching GitHub manuscripts and supplement were checked for direction. No prior solution was found. The search cannot rule out unindexed work or establish priority.

## Reproduction

Run `python3 -I verify.py | diff -u verify.txt -`. Four small product graphs with complete factors test stationary fluxes, layer comparisons and oriented bridge times by exact linear solves. They are checks of the identities only. They are too small to establish any limiting estimate. OpenAI Codex developed this manuscript. No external review has been obtained.

Run [verify.sh](verify.sh) to reproduce and compare the [saved transcript](verify.txt).
