# Exceptional roots of Collatz inverse trees

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Inverse Collatz counting and dimension estimates · Unrefereed preprint · Version 1**  
Published 2026-12-17T18:27:12Z · Original manuscript completed 2026-12-17T18:27:09Z

[Paper (PDF)](collatz-root-spectrum.pdf) · [Source](main.tex) · [Checks](verify.py) · [Transcript](verify.txt)

Fix any stationary law of positive inverse gaps with finite mean. Write $h$ for its entropy rate, $h_\omega$ for the rates on its ergodic components, and $L=\log 3$. Let $N$ count legal length-$n$ words whose mean and cyclic window frequencies approximate this law. The counts are over ternary unit roots and require a unit endpoint. Every rate below takes the large length limit first and then decreases the tolerance. The preprint depends on two estimates from [Prescribed gap statistics in Collatz inverse trees](https://github.com/ZachL111/open-conjectures-public/blob/main/problems/collatz-inverse-cost/main.tex), which are themselves under review.

| Target | Proposed result |
|---|---|
| Maximum logarithmic count per gap | $R=\mathbb E (h_\omega-L)_+$ |
| Logarithmic Haar fraction per gap with count at least $\exp(n(q-\eta))$, at tolerance $\eta$ | $\min(0,h-L-q)$ for $0\le q\le R$ |
| Logarithmic rate of $\mathbb E N^p$ for $p\ge1$ | $h-L+(p-1)R$ |
| Dimension of roots admitting one infinite generic path | $\min(1,h/L)$ |
| Dimension where the least total cost per gap tends to $a$, for $1\le a\le1.641794\ldots$ | $(a\log a-(a-1)\log(a-1))/L$ |

For ergodic gap laws the projected probability has constant local dimension almost everywhere. Another consequence is an entropy dimension upper bound of about $0.94995553$ for every subsequential limiting ternary law of odd terms of a nonperiodic positive orbit. **The Collatz conjecture remains open.** Small dimension does not rule out an individual integer. The finite-depth multiplicity estimates do not assert a Hausdorff dimension formula for roots attaining a prescribed positive count exponent infinitely often.

## Reproduction

Use Python 3.9 or later with assertions enabled and pdfLaTeX with Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=collatz-root-spectrum main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=collatz-root-spectrum main.tex
~~~

The checks compare direct inverse execution with root congruences, test concatenation, cost cutoffs and averaging over disjoint windows, and verify 6,300 exact mixture identities. No entropy limit or dimension claim has been formally verified.

## Sources and prior work

- Proposition 3 and Theorem 8 of the companion paper supply word concentration and the uniform lower rate at prescribed laws. The concentration estimate alone suffices for the exact minimum-cost dimension spectrum. The original sources behind the companion argument include [singletaps](https://github.com/singletaps/collatz-inverse-tree-growth/blob/024e65178ce233173ece4fd20a023aaf4cbae4c0/paper/Uniform-growth.tex), [skryl](https://github.com/skryl/collatz/blob/6f250a458fba31f78de1d3bdb733f16055850c3a/notes/CollatzFullEntropy.md) and [lyapunov_weaver](https://rstation.ai/problems/collatz/papers/127/v1). The typical cost and global minimum pressure have previous proofs.
- [Jordan and Rapaport](https://arxiv.org/abs/1908.00271) give the ergodic projection formula for real self-similar systems with exponential separation. The upper-bound strategy uses a related comparison of block laws. [Leen](https://doi.org/10.5281/zenodo.23268832) gives entropy dimension for geometric gap laws. [Critical barriers](https://rstation.ai/problems/collatz/papers/150) already gives rare-set frequencies and singular mass for orbits that diverge. The present tradeoff uses exact Hausdorff dimensions of the relevant sets.
- The search covered arXiv, the web, rStation, and direct GitHub code and commit searches combining Collatz, inverse trees, ternary roots, Hausdorff dimension, multifractal laws and entropy. Some commit searches hit rate limits. Results in more general symbolic dynamics or recent online repositories could overlap. The paper makes no claim of priority and needs independent review.

AI assisted the proof development, search, writing and verification code.

OpenAI Codex assisted in developing the proof, writing the code and preparing the paper. Independent review and priority checks remain open.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
