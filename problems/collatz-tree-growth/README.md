# The odd-step spectrum of Collatz inverse trees

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Asymptotic bounds for inverse trees · Unrefereed preprint · Version 2**  
Published 2026-12-17T17:29:56Z · Original manuscript completed 2026-12-17T17:17:13Z

Revised 2026-12-17T17:49:25Z · Adds the earlier inverse-pressure work of skryl and clarifies the scope of the maximum-count result.

[Paper (PDF)](collatz-tree-growth.pdf) · [Source](main.tex) · [Exact checks](verify.py) · [Transcript](verify.txt)

Under the shortcut Collatz map, count depth-$k$ paths ending at a target prime to three, with exactly $r$ odd steps. A pruned path excludes multiples of three. Both versions count fixed-depth arrivals, including paths that visit the target earlier. Write $H$ for binary entropy with natural logarithms.

| Limit of $r/k$ | Proposed limiting logarithm of the maximum count divided by $k$ |
|---|---|
| $0\le\beta\le1/3$ | $H(\beta)-\beta\log 3$ |
| $1/3\le\beta\le1$ | $(1-\beta)\log(3/2)$ |

The maximum can choose its target anew at each depth. For $0\le\beta\le0.2615395\ldots$, up through the positive solution of $H(\beta)=2\beta\log3$, the preprint obtains the same rate uniformly for every eligible target. One consequence is an exponentially small share of leaves with odd proportion outside any fixed neighborhood of $1/4$.

**The Collatz conjecture is open.** Uniform growth of inverse trees can coexist with disjoint basins. The argument cannot force every integer into the inverse tree of one. In particular the second branch exploits target choice by forcing a long run of odd inverses. That construction gives no such lower bound at a fixed arbitrary target.

## Reproduction

Use Python 3.9 or later with assertions enabled, and pdfLaTeX with Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=collatz-tree-growth main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=collatz-tree-growth main.tex
~~~

The script compares the cleared-numerator word formula with direct predecessor trees over every unit residue through depth seven. It also checks the exact average at each weight, repeats the comparison at signed sample targets through depth fourteen, and verifies all congruence repairs for three small block choices. The latter test exercises the identity for particular words even though the asymptotic alphabet-size inequality needs much larger blocks. These checks have no bearing on the validity of the entropy limits. The new arguments have no formal verification.

## Priority and scope

- [skryl’s 12 December work on entropy and inverse cost](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md) and [uniform pressure](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzCarryTransfer.md) precede this paper. We claim no priority for minimum-count consequences of those estimates. The two-branch maximum at prescribed weight is the focus here. [Preprint 145](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/collatz-inverse-cost) treats prescribed gap processes.

- [Applegate and Lagarias (1995)](https://doi.org/10.1090/S0025-5718-1995-1270612-0) defined the weight vectors and their extrema. Their Conjectures B and C ask about **total** tree growth. See also [Kontorovich and Lagarias, Section 6](https://arxiv.org/abs/0910.1944).
- [Palmqvist's October 2026 draft](https://github.com/dpalmqvist/kollatz/blob/d475a8ae6f899f9c7e4a2dc711a2d28b2c572159/paper/preimage.md) gives tight explicit exponential bounds on the total counts.
- [singletaps, Uniform growth of Collatz inverse trees](https://github.com/singletaps/collatz-inverse-tree-growth/blob/024e65178ce233173ece4fd20a023aaf4cbae4c0/paper/Uniform-growth.tex), [archived release](https://doi.org/10.5281/zenodo.25312361), supplies an earlier proof and Lean formalization of the total-count result. This paper makes no claim to Conjectures B or C. Its lower bound adapts the adaptive rectangle inequality, two reserved gaps, and frozen-side estimate of that work to variable block totals and exact odd counts. We inspected the mathematical argument. We did not rebuild that project's Lean proofs.
- [Shmerkin on convolution](https://arxiv.org/abs/1609.07802) and singletaps are relevant to the upper bound. The paper gives an entropy argument directly on large atoms of a word distribution. The general upper method is close in spirit to their methods. The distinguishing target is the exact piecewise rate for the extremal weight vectors and the matched range for the minimum.
- The search included arXiv, the open web, rStation, and direct GitHub code and commit searches combining Collatz, preimage and inverse trees, Applegate–Lagarias, tree growth, exact weight, odd proportion and large deviations. Some GitHub commit searches hit rate limits. The prior total-count proof appeared in a very recent repository, a concrete reason to remain cautious about claims of originality. I found no exact match for the full weight formulas in the sources inspected.

The argument awaits independent review. Neither the bounded-factor variant C′ nor the exact minimum outside the stated range is established here.

OpenAI Codex assisted in developing the proof, writing the code and preparing the paper. Independent review and priority checks remain open.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
