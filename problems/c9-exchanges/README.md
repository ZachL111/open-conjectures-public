# A sharp radius of local optimality for products of nine-cycle codes

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Computer-assisted classification of local exchanges · Unrefereed preprint · Version 1**  
Published 2026-12-17T16:55:56Z · Original manuscript completed 2026-12-17T16:08:53Z

[Paper (PDF)](c9-exchanges.pdf) · [LaTeX](main.tex) · [Lean projection](lean/WeightedProjection.lean) · [Weighted covers](covers.py) · [Certificate data](covers.txt) · [One cube](cube.cpp) · [Transcript](verify.txt)

Take a product of $k$ maximum three-letter codes on the nine-cycle, with $81^k$ words. If at most 81 product words are deleted, the only way to add as many new words is to change the maximum code along a single fiber while fixing the other blocks. The closest change preserving size deletes exactly 54 words. In particular **53 is the exact radius of strict local optimality**, uniformly in $k$.

| Deleted words | Number of equal-size replacements per fiber |
| --- | --- |
| 54 | 3 |
| 72 | 54 |
| 81 | 14 |
| Any other positive number through 81 | 0 |

The theorem also gives a loss of at least two if at most 53 words are deleted and any new word is added. A word with at least two off-plane blocks forces a loss of at least three through 59 deletions.

This would settle [Mergen’s second open question in §VII](https://github.com/gokhanmergen/agentic-information-theory/blob/dc0f70dc1e09eb274a1e27258265c4d704901e74/paper/shannon-capacity-c9-bounds/main.tex#L1020-L1030), which asks to determine the strict local radius for $k\ge2$. The full question is whether the capacity of the nine-cycle is $81^{1/3}$. A counterexample could be far from every product. The paper gives a necessary condition on every triple of coordinates in a shortest violating power with length divisible by three, and proves exact capacity for some restricted three-letter alphabets. In particular a 513-vertex induced subgraph of the cube has capacity 81 and unique maximum codes in every strong power.

## Proof and verification

We project onto cliques containing plane points, using weights that depend on which off-plane symbols can occur. When the projected symbols collectively meet few plane points, every off-plane symbol receives strictly more weight than a plane point. Most cases then follow by induction. The remaining case involves just two active blocks and at most 27 product words close to the words active in both blocks.

[WeightedProjection.lean](lean/WeightedProjection.lean) proves preservation of independence, injectivity of each restricted projection, and a weighted counting inequality for general finite codes in a product of two relations. Its natural-number weights allow a common denominator to be cleared. The Lean proof does not certify the finite searches, the component variant or the full local theorem.

[covers.py](covers.py) verifies 188 rational weight lists and the reduction to nine cosets, with no optimizer or numerical tolerance. In each row of [covers.txt](covers.txt) the first integer encodes the forbidden plane points, the second is the denominator, and 648 integer weights follow. The paper specifies the ordering. Linear programs maximized minimum coverage. Integer rounding with the largest-remainder rule at each anchor gave candidate lists. Only feasibility of the listed weights is used. The checker also counts the alphabet for mask 50929.

[cube.cpp](cube.cpp) independently verifies all one-cube facts used in the proof. It covers the maximum two-letter masks and the three-letter codes of size at least 79. The leaf counts include multiplicity and depend on normalization. The computation uses the same projection and strip ideas as the earlier finite-power papers.

## Reproduction

Use Python 3.10 or later and GNU C++17 with unsigned 128-bit integers. Keep assertions enabled. From this directory the following commands reproduce the first six lines of [verify.txt](verify.txt).

```sh
g++ -std=c++17 -O3 -Wall -Wextra cube.cpp -o cube
python3 -I covers.py
./cube
```

The final two lines use Lean 4.33.1 with Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`. In the project repository use the local Lean project.

```sh
cd lean
lake exe cache get
lake exe cache get
lake env lean -DwarningAsError=true WeightedProjection.lean
```

Build the paper twice with TeX Live and Latin Modern.

```sh
pdflatex -no-shell-escape -halt-on-error -jobname=c9-exchanges main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=c9-exchanges main.tex
```

## Predecessors and priority

[Bohman, Holzman and Natarajan (2009)](https://holzman.technion.ac.il/files/2012/09/maxindejc.pdf) classify the maximum planes. Their [2013 paper, p. 4](https://holzman.technion.ac.il/files/2012/09/indcubesejc.pdf#page=4) states the capacity conjecture. [Mergen’s December 16 preprint summary](https://www.gokhanmergen.com/agentic-information-theory/papers/shannon-capacity-c9-bounds.html) and [December 13 supporting notes](https://www.gokhanmergen.com/agentic-information-theory/problems/shannon-capacity-c9.html) give the 26-deletion lower guarantee and the example at 54. We credit that work for the block decomposition, the one-cube estimates and the use of cliques at plane points. The weighted cover argument and the classification through 81 deletions are the proposed advances here.

On 17 December 2026 the search covered web and arXiv results for Shannon capacity, C9, odd cycles, the nine-cycle, product rigidity, local exchanges, planes and the numerical thresholds. It included recent construction papers [arXiv:2607.21517](https://arxiv.org/abs/2607.21517) and [arXiv:2607.29681](https://arxiv.org/abs/2607.29681). GitHub file, repository and commit searches paired Shannon capacity with C9, nine-cycle, rigidity, anchor and 54. Some C9 hits refer to a benchmark label for the seven-cycle. No earlier sharp local classification was identified. Search coverage was incomplete and priority remains uncertain.

OpenAI Codex and parallel agents developed this preprint and reviewed the main argument and checks. External expert review is outstanding.

## Formal scope

The weighted projection inequality and injectivity on each restricted projection. The finite searches and the classification of exchanges are outside Lean. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
