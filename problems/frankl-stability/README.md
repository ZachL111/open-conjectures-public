# Sharp stability for dense union-closed families

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Stability theorem for dense union-closed families · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:29:56Z · Original manuscript completed 2026-12-17T17:18:56Z

[Paper (PDF)](frankl-stability.pdf) · [LaTeX](main.tex) · [Finite checks](verify.py) · [Transcript](verify.txt)

## Result

Let $n\ge2$, $\beta$ be the density in the $n$-cube and $d$ its distance to $\{1/2,1\}$. For $\beta\ge17/48-\varepsilon$ with some absolute positive $\varepsilon$, the proposed minimum excess of the highest membership fraction over one half has order

$$
\frac{d}{n}\log\frac{en}{d}.
$$

This holds uniformly for every attainable size, including one-set deviations. At $d=0$ the minimum is zero. The lower bound uses the stronger distance to the nearest family of the following forms.

- The full cube.
- All subsets omitting one fixed point.
- All subsets in which two fixed points have identical membership.

A second bound sums $t/\log(e/t)$ over all positive frequency excesses $t$. The dependence of the lower constants is qualitative. The exact sizes of the upper constructions follow by adding minimal missing sets to a decreasing block family. No step settles Frankl's or Poonen's conjecture at unrestricted densities.

## Exact values near a power of two

Section 6 gives a partial result on the [Pulaj–Raymond–Theis conjectures](https://arxiv.org/abs/1512.00083). For all sufficiently large $k$ and all $0\le s\le 2^{k/8192}$, the minimum maximum frequency among families of $2^k-s$ members is unchanged from dimension $k$ to $k+1$. Every optimizer in dimension $k+1$ has fewer than $\lceil\log_2 k\rceil$ rows outside a half-density family of the listed forms, and at most one such row when $s\le 2^{\sqrt{k}/64}$. A randomized restoration procedure converts these optimizers to optimizers on $k$ points. The numerical constants are conservative.

There are explicit formulas on shorter intervals. For each fixed $0<\delta<1/2$ and sufficiently large $k$, take $0\le s\le(3/2-\delta)k$ and $M=2^{k-1}$. Among families of $2^k-s$ members, the proposed minimum maximum frequency is the same in dimensions $k$ and $k+1$. It equals $M$, $M-1$ or $M-2$ according as $s<k$, $k\le s<4k/3$ or $s\ge4k/3$. For $2^k+s$ members in dimension $k+1$ and $0\le s\le(7/3-\delta)k$ the value is $M+s$ minus the number of thresholds reached by $s$ among $k+1$, $k+1+\lfloor k/2\rfloor$ and $2k$. The first missing-row bound on the full cube was known, see [Amaral et al.](https://arxiv.org/abs/2004.05210). The construction with two required omissions per point extends [Renaud’s example with six points, as reported by Bruhn and Schaudt on p. 30](https://arxiv.org/pdf/1309.3297#page=30). Searches also covered those authors, near-power frequencies, missing sets and $4n/3$.

## Dependencies and review

The lower bound **from one half upwards** does not use the companion density paper. It uses the shadow inequality of [Karpas](https://arxiv.org/abs/1708.01434), via Kotlov's cube theorem. Below half, the countable rigidity and scalar comparison lemmas from the [companion paper](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/frankl-density/) enter Section 3. That manuscript extends a method of [Long](https://hexagonmath.org/2612.01185v1). We give a short Fourier proof of the version of Talagrand's influence inequality (1994) needed here. The new proposed steps are compactness with a sum of positive-bias contributions, a local estimate in symmetric difference around each extremizer, and uniform constructions at exact sizes.

Searches of the web, the arXiv full-text index and GitHub code and commits on 17 December 2026 included union-closed families, Talagrand, strict Poonen, dense stability, maximal frequency and 17/48. No matching uniform estimate was located. These searches are incomplete. OpenAI Codex prepared this preprint for independent expert review. No formal proof is claimed.

## Reproduction

With Python 3.10 or later and pdfLaTeX run

```sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -halt-on-error -jobname=frankl-stability main.tex
pdflatex -halt-on-error -jobname=frankl-stability main.tex
```

The script tests the missing-row bounds on all union-closed families in dimensions 2 through 4. It also checks the factor four in the randomized restoration step under two tie orders in those dimensions. It checks the shadow and perturbation budgets and equality cases by exhaustive enumeration in dimensions 2 through 4 at density at least one third. It tests exact cardinalities and distances on the small-cube construction through dimension 9 and the block parameters on 946 dyadic examples. It verifies the three upper threshold constructions by checking the omission lists for each $9\le k\le128$. These finite tests do not establish the analytic inequalities.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
