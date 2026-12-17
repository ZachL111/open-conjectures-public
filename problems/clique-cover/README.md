# Cover time on dense weighted expanders

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Partial result on Aldous–Fill Open Problem 6.30 · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:49:16Z · Original manuscript completed 2026-12-17T15:27:46Z

[Paper (PDF)](clique-cover.pdf) · [TeX](main.tex) · [Exact checks](verify.py) · [Transcript](verify.txt)

## What the preprint proves

Normalize the sum of off-diagonal weighted degrees to $n-1$. For fixed $M$ and $\gamma>0$, take $n$ sufficiently large, individual conductances at most $M/n$ and second Laplacian eigenvalue at least $\gamma$. The proposed theorem gives the exact lower bound $(n-1)H_{n-1}$ on stationary expected cover time, with equality only for a uniform loopless clique. It allows unequal degrees, missing edges and arbitrary holding masses. In particular, every fixed bound on the ratio of largest to smallest positive conductance on a complete graph works for all sufficiently large orders.

For the loopless walk a second theorem approximates the stationary mean to additive error $O((\log n)^3/n)$. With equal degrees the formula reduces to $H_{n-1}\operatorname{tr}L^+$, where $L^+$ is the pseudoinverse of the normalized weighted Laplacian defined in the paper. The proof also gives terms to any fixed order.

This is a restricted theorem. The threshold is qualitative. The general finite conjecture remains open.

## Review and reproduction

Run `python3 -I verify.py | diff -u verify.txt -` here with Python 3.10 or newer. The script compares exact visited-set recurrences against inclusion–exclusion and capacity calculations. It checks 465 combinations of graph, target set and resolvent parameter. Independent two-class recurrences also compare the trace approximation with stationary means on complete bipartite graphs through 128 vertices. All checks use rational arithmetic before formatting the decimal comparisons.

The computations do not establish the uniform analytic estimates. Review should focus on the signed coefficient bounds in Section 3 and the use of the maximum principle in Section 4. OpenAI Codex prepared the preprint. Independent expert review is pending.

## Prior work checked on 17 December 2026

- [Aldous and Fill, Open Problem 6.30](https://www.stat.berkeley.edu/users/aldous/RWG/Book_Ralph/Ch6.S6.html) asks for the sharp bound on every finite reversible chain. [Cooper, Frieze and Pegden](https://arxiv.org/abs/1810.04772) study dense graphs and asymptotic cover times.
- [Goel](https://hexagonmath.org/2612.00837v1) gives the sharp leading constant for weighted chains and exact regimes including rank-one cliques and large unweighted linear-degree regular expanders. [Long](https://hexagonmath.org/2612.00978v1) gives a fixed-order local result and refutes the proposed Kron-gap inequality. An independently found four-state counterexample was excluded here because Long already settled that question.
- Searches included web-indexed journal, arXiv, aiXiv, Hexagon and GitHub results for the named conjecture, stationary cover time, Kron reduction, weighted cliques, bounded ratios, dense weighted expanders, Kemeny and high-degree asymptotics. Checked the [aiXiv problem page](https://aixiv.online/problems/aldous-fill-cover-time-conjecture).
- Direct GitHub code, repository and commit searches included “Aldous-Fill” with “cover time”, “Kron-gap”, “cover-time conjecture”, and targeted code searches for weighted cliques, weighted expanders and Kemeny. Checked [Goel's repository](https://github.com/david44hello/paper_aldous-fill-cover-time-conjecture), the [four-state repository](https://github.com/yspennstate/stationary-cover-time-four-states) listing and [CSP-0103](https://github.com/ymkaddur/computer-science-problems/blob/cc8c6f4cd88d54d02a515f5484d053aa15e8122d/problems/CSP-0103.md). Some queries returned service or rate-limit errors. No matching proof of the stated generality was located. Priority is unconfirmed.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
