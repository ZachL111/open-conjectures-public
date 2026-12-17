# Illumination and the largest additive set

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Illumination for simple signed polymatroids · Unrefereed preprint · Version 1**  
Published 2026-12-17T19:07:04Z · Original manuscript completed 2026-12-17T19:06:55Z

[Paper (PDF)](hadwiger-stability.pdf) · [LaTeX](main.tex) · [Exact checks](verify.py) · [Output](verify.txt) · [Lean](lean/Stability.lean) · [Transcript](lean.txt)

For a simple signed polymatroid in dimension $d$, let $k$ be the minimum number of coordinates whose deletion leaves a box and let $J$ be the minimum number of opposite pairs illuminating the body. Simplicity means the function value on each pair exceeds either singleton value. We obtain the dimension-independent bounds

$$
 2^{-k} \le J/2^{d-1} \le O((k+1)^3\log(k+2)(3/4)^k).
$$

Thus the normalized cost tends to zero along a sequence exactly when $k$ tends to infinity. A second, explicit argument proves a strict paired saving for every simple function with $k\ge67$. Together with the companion reductions, a minimum failing restriction for the paired bound must have $4\le k\le66$. The dimension remains unbounded. The unrestricted conjecture and the full signed polymatroid case remain open here.

## Method and sources

The paper uses the local records from the companion paper *Local constraints and illumination of signed polymatroids*. We bound direction weights so that only small tight sets need testing. Their records yield a finite set of relevant coordinates whose size depends only on the number of nonfull entries at a greedy vector. We can then separate inside trials from outside sign choices. The latter use a version of [Noga Alon’s hypercube face construction](https://arxiv.org/abs/2403.16319), with its binary code argument included. The new step is the use of these face covers with the record reduction and partial sign tests. The explicit threshold uses a separate combination of ternary directions, face covers and a variable-cutoff form of the earlier trial pools.

The companion paper *Absorption and spanning in signed polymatroids* enters the final consequence about minimum failing restrictions. Earlier background includes the signed orders of [SauersML](https://github.com/SauersML/group-approximation/blob/dc7238667661d3ec738636a346e147265ab33d1c/research/op-hadwiger-matroid-bodies-proof.md) and the [polymatroid paper](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/hadwiger-polymatroids). Searches of the web, arXiv, GitHub code and commits were limited. Priority and independent review are pending.

## Verification

Run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

The verifier checks numerical thresholds and binary code inequalities and tests the gap rule on 373,760 finite trials around 125 unsigned greedy vectors. These examples do not establish the general proof.

With Lean and Mathlib 4.33.1 on the search path, run

~~~sh
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
~~~

Lean checks the scaling inequality, two growth steps, explicit prices and a scalar code-size implication. The geometry, sampling argument and binary construction are not formalized in Lean.

Compile twice with TeX Live and Latin Modern.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=hadwiger-stability main.tex
~~~

OpenAI Codex generated this preprint and supporting checks.

## Formal scope

The scaling inequality, two growth steps, explicit costs and two scalar code-size bounds. Geometry and the sampling proof remain on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
