# Maximal transition probabilities on regular graphs

**Dated 2026-12-15. Candidate counterexample to Remark 2.3 of Norris, Peres and Zhai.** [Paper](maximal.pdf) · [LaTeX](main.tex) · [First exact check](check.py) · [Second exact check](exact.py)

For simple random walk from $x$ on a connected regular graph of order $n$, set $M(x)=\sum_y\sup_{s\ge0}\Pr_x(X_s=y)$ with integer times. Does every $\varepsilon>0$ admit a threshold after which $M(x)\le(4/\sqrt{2\pi e}+\varepsilon)\log n$ for every starting point?

The proposed answer is **no**. For every fixed $d\ge3$ and $0\le\gamma\le1/100$ we construct connected simple $d$-regular bipartite graphs of diverging girth $g$ with $\liminf g/\log_{d-1}n\ge\gamma$ and starting points with

$$\liminf M(x)/\log n\ \ge\ 0.67869(1-\gamma)/\log 2\ >\ 4/\sqrt{2\pi e}.$$

## Source and status search on 2026-12-15

[Norris, Peres and Zhai, Surprise probabilities in Markov chains, arXiv:1408.0822v1](https://arxiv.org/abs/1408.0822v1) · [2017 journal publication](https://doi.org/10.1017/S0963548317000074). Numbering follows the preprint. Proposition 1.5 gives the logarithmic upper bound using Starr's inequality. Section 2.1 gives the cycle example. Remark 2.3 mentions regular graphs before asking the asymptotic question. The construction here addresses that narrower reading as well. The use of binary trees on a path is inspired by the separate lower example for first hitting in Claim 2.2.

I searched before and after derivation for Remark 2.3, the paper and authors, Aldous, Ding and Oveis Gharan, maximal transition probabilities, regular graphs, Starr's inequality, the cycle constant, a counterexample, errata and recent preprints. I found no later answer. Priority remains uncertain.

## Derivation on 2026-12-15

I considered a family of weighted paths with successive masses in ratio $b$ and successive edge resistances in ratio $b^\alpha$. A rapidly increasing resistance would take too many extra vertices when realized by paths in an unweighted regular graph. The viable choice $b=2,\alpha=1$ already exceeded the cycle constant in a floating-point experiment. I replaced a deterministic observation time by a sum of independent geometric times, choosing the parameters by a second numerical scan. This retained a strict margin while allowing rational verification.

The proposed construction doubles both the size of the attached trees and the lengths of intervening paths. A current bound on each edge and piecewise linear test functions control the error when replacing each attached tree by a single site in a 44-site path calculation. A regular bipartite graph above the tree implements the holding probabilities and lets us add the contributions at consecutive times.

The initial degree-three example used four copies per tree vertex and a bipartite double cover. To force long cycles, we instead take many copies of the tree. We adapt the [Erdős–Sachs switching method](https://aeb.win.tue.nl/drg/graphs/cages/cages.html) to complete the graph by changing edges only among copies of the same vertex. This preserves every projected transition and gives the stated logarithmic girth bound. Optimizing the retained digits in the rational calculation leaves a strict margin at $\gamma=1/100$. A repeat search on the cycle question, maximal transition sums, graph covers and high girth located sources for the switching technique and no matching counterexample. All code here was written for this investigation.

## Verification

Run the following in this directory with Python 3.

~~~sh
python3 -B check.py | diff -u check.txt -
python3 -B exact.py | diff -u exact.txt -
python3 -B fibers.py | diff -u fibers.txt -
~~~

The first script computes a lower bound by exact rational elimination and downward rounding after each pass, checking all unrounded equations. The second computes the full rational result using integer minors and a common denominator, testing exact divisibility at every stage. Both certify Lemma 2. The proof depends on this finite calculation. The graph reduction and limiting argument await independent review. The [third script](fibers.py) checks the projection and the absence of short cycles on four instances, including 18 switches. It tests the numerical comparison separately with rational arithmetic.

The earlier floating-point experiments are optional. The C++ program uses a finite matrix with the prescribed masses and resistances and samples powers by repeated squaring. The Python scan compares smoothing parameters in the reduced system. Their last digits may depend on the platform. Neither is used to certify a bound.

~~~sh
clang++ -std=c++17 -O3 trial.cpp -o trial
./trial
python3 -B scan.py
~~~

The recorded results are [trial.txt](trial.txt) and [scan.txt](scan.txt). Internal review rederived the normalization from the geometric generating function, checked the error uniformly for indices above the square-root cutoff and checked the total variation comparison of the two parities. Determining the optimal leading constant remains open in this work.
