# Robust hitting and cover times on four graph families

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate comparison theorem and threshold estimates · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:12:16Z · Original manuscript completed 2026-12-17T12:26:09Z

[Paper (PDF)](walk-robustness.pdf) · [TeX](main.tex) · [Exact tests](verify.py) · [Transcript](verify.txt)

How far can each transition probability of simple random walk be perturbed, in relative terms, before either the worst hitting time or the cover time increases beyond any fixed factor above one? The adversary may depend on the entire walk so far. The proposed answer for both quantities is of order the reciprocal diameter on the families below.

| Graph | Threshold for each quantity |
|---|---|
| Grid of side $L$, fixed dimension at least two | $\Theta(1/L)$ |
| Torus of side $L$, fixed dimension at least two | $\Theta(1/L)$ |
| Hypercube of dimension $k$ | $\Theta(1/k)$ |
| Complete balanced tree of height $h$ and fixed branching factor at least two | $\Theta(1/h)$ |

The proof uses the sum of the absolute currents from one source to the stationary law as a sufficient condition on an arbitrary graph. The reverse bounds use an explicit fixed bias rule that suppresses a whole collection of targets. The paper leaves general graphs, mixing and stationary thresholds, and small tolerances outside its scope.

## A general comparison

Lemma 2 transfers simultaneous bounds on all ordered mean hitting times to a cover bound with exactly the same factor, including for adaptive policies. It also works for a specified subset. The proof expresses the ordinary cover expectation by a weighted sum of mean hitting times along any complete visitation order.

Theorem 3 gives an explicit constant in the [Ding–Lee–Peres comparison theorem, Theorem 1.6](https://annals.math.princeton.edu/2012/175-3/p08). If the commute times of a second reversible chain are at most $L$ times those of the first, its worst mean cover time is at most $2L$ times as large. Two stars joined by a path prove sharpness even among simple unweighted graphs. Adding edges among one star’s leaves attains the factor two in the limit.

## Check the argument

Run `python3 -I verify.py | diff -u verify.txt -` in this folder. The program uses exact fractions, solves the hitting equations for both reversible and nonreversible walks and independently checks Tetali’s formula using a grounded Laplacian. The checks cover 12 small graphs, exact identities on two-star graphs and the transfer identities for every visitation order on ten small directed or reversible chains. The general proof is analytic.

## Prior work and search record

[Zuckerman’s paper](https://doi.org/10.4230/LIPIcs.ITCS.2026.118) gives the tree lower bound, the hitting-to-cover transfer for graphs with the appropriate ordinary cover times, and other examples. These ingredients are credited in the paper. [Evidence Press](https://evidencepress.org/releases/diameter-hitting-time-robustness/) reports counterexamples to the proposed general diameter criterion. [Their separate construction](https://evidencepress.org/releases/cover-time-robustness-separation/) and the [EDGE note](https://github.com/LUOLINGc325/EDGE-Public/tree/4f75565f8866404e125c7fa130d5987599e8f70e/papers/bounded-degree-cover-hitting-separation) concern separation of the thresholds. The family-specific results here make no claim to those problems.

On 17 December 2026 we searched indexed arXiv, the web, Evidence Press, Zenodo and GitHub for the paper title, Zuckerman, hitting-time and cover-time robustness, tori, hypercubes, grids, balanced trees, perturbations of stationary distributions and electrical currents. GitHub file, repository and commit queries included “cover-time robustness” with “hypercube”, the paper title with “tori”, and “Zuckerman” with “hitting-time robustness”. No complete earlier answer to these family questions was located. Related hitting, sensitivity and resistance estimates are classical. Priority and independent review are pending. OpenAI Codex developed the draft.

The comparison search also used ‘comparison theorem for cover times’, ‘commute times’, ‘Ding Lee Peres’, ‘pairwise hitting’, ‘pointwise’ and ‘monotonicity’ on the web and GitHub. The closest general comparison located gives an unspecified constant. Neither the classical comparison up to constants nor the electrical identities are claimed as new.

## Lean 4.33.1

Cover comparison from ordered hitting times and the factor-two commute bound for reversible chains, from finite Bellman equations. [Theorems, hypotheses and commands](lean/).

Run [verify.sh](verify.sh) to reproduce and compare the [saved transcript](verify.txt).
