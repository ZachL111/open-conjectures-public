# Prescribed gap statistics in Collatz inverse trees

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Inverse-tree growth and terminating trajectories · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:47:59Z · Original manuscript completed 2026-12-17T17:43:54Z

[Paper (PDF)](collatz-inverse-cost.pdf) · [Source](main.tex) · [Exact checks](verify.py) · [Transcript](verify.txt)

**The Collatz conjecture remains open.** A gap $e$ represents $e-1$ inverse doublings and one odd inverse for the shortcut map. The main proposal is to prescribe the frequencies of whole strings of gaps, including dependence between successive entries. The argument allows a stationary process on positive integers with finite mean $a$ and entropy rate $h$ in natural units. It includes nonergodic processes.

| Result | Proposed conclusion |
|---|---|
| Theorem 8 | For $h\ge\log3$ the log-count per gap, minimized over roots prime to three, tends to $h-\log3$ as the approximation tolerance decreases. For $h<\log3$ the minimum is eventually zero at sufficiently small tolerance. |
| Corollary 9 | In every large $[X,2X)$, in each unit class modulo $3^g$ with $3^g=o(\log X)$, at least $X^{(h-\log3)/(a\log2-\log3)-o(1)}$ odd starts reach 1 with the prescribed limiting gap law. One pair of exact first-arrival times on the two clocks works across the classes. |

Approximation means the mean gap and cyclic block frequencies approach the requested law. The order of limits in Theorem 8 matters. A sparse set of letters can fall outside the support of the law. There is no fixed rate for shrinking the tolerance. The uniformity concerns a minimum over roots, so an exceptional root can have a higher count.

The paper first develops an exact-weight argument with unrestricted gap words. It reuses that proof with prescribed block multiplicities to obtain the full process result. The upper bound at the level of the minimum uses the mean over unit roots. It gives no matching upper bound on the stopping times of integer starts. Even very large terminating families do not exclude a disjoint basin.

## Reproduction

Use Python 3.9 or later with assertions enabled, and pdfLaTeX with Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=collatz-inverse-cost main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=collatz-inverse-cost main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=collatz-inverse-cost main.tex
~~~

The verifier compares inverse formulas with predecessor trees at small depths, checks repair residues and the finite projections of three block chains, exercises octave padding, and verifies 5,120 two-gap adjustments and 720 fixed-type cyclic window comparisons. The numerical constants are approximations. These checks do not establish the entropy or stationary limits. The proof has no formal verification.

## Priority and dependencies

- [Applegate and Lagarias](https://arxiv.org/abs/math/0103054) give the classical certificate method for slow terminating paths and discuss the Lagarias–Weiss prediction. The lower direction at the predicted shortcut coefficient $41.677647\ldots$ and the worst-root cost limit have **prior proofs** in [skryl’s 12 December repository](https://github.com/skryl/collatz/tree/6f250a458fba31f78de1d3bdb733f16055850c3a). See the [inverse entropy paper](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md), [transfer](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzCarryTransfer.md), and [common long clocks](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzLongClocks.md). That work includes a pressure law for mean costs and caps. This paper gives a different proof for the single-weight setting and uses the earlier two-gap adjustment. We claim no priority for the cost, the stopping coefficient, or simultaneous clocks in ternary classes.
- [singletaps, Uniform growth of Collatz inverse trees](https://github.com/singletaps/collatz-inverse-tree-growth/blob/024e65178ce233173ece4fd20a023aaf4cbae4c0/paper/Uniform-growth.tex) supplies the adaptive rectangle and two reserved letters. The prior draft in this project used word lists on both sides. Here one side consists of allegedly exceptional roots.
- [lyapunov_weaver, rStation 127](https://rstation.ai/problems/collatz/papers/127/v1) gives the stationary entropy method and slow-family transfer. Our version uses arbitrary lists of fixed-length returning words selected according to one digit in a large base. See also [rStation 150](https://rstation.ai/problems/collatz/papers/150) on limits of finite memory and [rStation 229](https://rstation.ai/problems/collatz/papers/229) on worst-root cost. The paper includes the proofs needed here, assuming standard entropy and probability results. The external Lean projects have not been rebuilt.
- Searches covered the web, arXiv, rStation, and direct GitHub code and commit searches for inverse slope, entropy ceiling, stationary process, gap law, exact weight, pressure, and extremal stopping times. Commit search found the earlier pressure and cost results. I found no exact statement prescribing the full finite-mean stationary gap process together with the multiplicity exponent per class. This is not an assertion of priority. Both proof and novelty require independent review.

OpenAI Codex assisted in developing the proof, writing the code and preparing the paper. Independent review and priority checks remain open.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
