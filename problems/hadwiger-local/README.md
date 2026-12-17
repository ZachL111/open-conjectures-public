# Local constraints and illumination of signed polymatroids

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Bounds for signed polymatroids · Unrefereed preprint · Version 1**  
Published 2026-12-17T18:27:12Z · Original manuscript completed 2026-12-17T18:27:09Z

[Paper (PDF)](hadwiger-local.pdf) · [LaTeX](main.tex) · [Exact checks and certificate](verify.py) · [Output](verify.txt) · [Lean](lean/Local.lean) · [Transcript](lean.txt)

For a normalized monotone submodular function with arbitrary positive singleton values, form the body given by the inequalities bounding the sum of the absolute coordinates on each subset by its function value. Let $d$ be the dimension. A set is additive when its value equals the sum of its singleton values. Write $k$ for the minimum number of coordinates whose removal makes the remaining set additive. Write $m$ for the analogous minimum when only sets of size at most 64 must be additive. Simplicity means each pair has larger value than either singleton.

## Results

- Fewer than $104\cdot2^d$ individual illuminating directions, in opposite pairs, for every signed polymatroid.
- At most $2^d$ directions in opposite pairs when $k\le3$, with a strict saving in dimensions at least three unless the body is a parallelotope. The proof uses the companion deletion and absorption reductions and an integer direction table. The case $k\le2$ also has a shorter direct construction after reduction.
- A strict paired saving for every simple function with $m\ge27$. The ratio to $2^d$ tends to zero at rate $O(m\log(m+1)(3/4)^m)$ as $m$ grows.
- For simple functions with $k\ge4$ the ratio is also at most $(3/4)^k k\log(2d)+2^{1-k}$.

The first and third results use small tight sets to encode intermediate states. A random pool of illuminating directions at one state supplies trials for every extension. The proof charges additional directions only when a list falls short of a predetermined count. Only orders are used in later tests, which allows pooling two sign classes without resampling.

The paired bound in general and Hadwiger’s conjecture remain unresolved here.

## Verification

Run with Python 3.10 or later and assertions enabled.

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

The verifier checks the numerical parameters, exercises the encoding and conditional order estimates on 186 greedy vectors, and verifies the integer certificate for three exceptional coordinates. The certificate appears in both the Python file and the PDF. A mixed-integer search suggested the lists. Their verification uses only exact arithmetic and requires no optimization software. The small examples do not prove the general sampling argument.

With Lean and Mathlib 4.33.1 on the search path, run the following command.

~~~sh
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
~~~

Lean checks a growth inequality, an exponent implication, the numerical threshold at 27, an integer failure count and a covariance sign. It does not prove the geometry, sampling argument or table verification.

Compile twice with TeX Live and Latin Modern.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=hadwiger-local main.tex
~~~

Sections 7 and 8 use the companion papers *Absorption and spanning in signed polymatroids* and *The paired bound for signed polymatroids*, including their use of [Sun and Vritsiou](https://arxiv.org/abs/2407.11331). Other background includes the signed orders of SauersML and the project’s [earlier polymatroid paper](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/hadwiger-polymatroids). Web, arXiv, GitHub code and commit searches for signed polymatroids, matroid bodies and unconditional illumination were limited. OpenAI Codex generated this paper and its checks. Independent review and assessment of priority are pending.

## Formal scope

A growth inequality, an exponent implication, the threshold calculation at 27, an integer count and a covariance sign. Geometry, sampling and the table reduction remain outside Lean. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
