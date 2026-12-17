# Signed votes and finite powers of the nine-cycle

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Computer-assisted finite-power bounds · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:49:16Z · Original manuscript completed 2026-12-17T15:35:01Z

[Paper (PDF)](c9-votes.pdf) · [LaTeX](main.tex) · [Lean arithmetic](lean/SliceBudget.lean) · [C++ replay driver](check.py) · [Expected transcript](verify.txt)

Let $a_d$ be the largest number of words of length $d$ over the nine-cycle for which each pair differs by more than one cyclic step in some coordinate. The proposed bounds are **$324\le a_4\le341$ and $1458\le a_5\le1534$**. The lower bounds are known constructions. The [earlier argument](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/shannon-nine) gave upper bounds of 342 and 1539. [Mergen’s December 16 summary](https://www.gokhanmergen.com/agentic-information-theory/papers/shannon-capacity-c9-bounds.html) reports 346 and 1557.

[Bohman, Holzman and Natarajan](https://doi.org/10.37236/2598) ask whether the Shannon capacity of the nine-cycle is $81^{1/3}$. This remains open. Iterating the projection estimate $a_{d+1}\le\lfloor9a_d/2\rfloor$ gives an exponential base of $9/2$, which exceeds the proposed capacity. Neither a single bound on a finite power nor this iteration controls the supremum at the required scale.

## Method

Each projected two-dimensional code casts a rational vote between two types of extremal masks. The default is a vote for the type with the larger overlap. A [table of 55 exceptions](table.txt) specifies replacements up to cycle symmetries and transposition. Linear optimization was used to find weights. The verifier uses integer arithmetic throughout.

A signed sum of 27 votes assigns a color to each three-dimensional slice of size at least 76. Two equally colored slices from different directions in dimension four disagree over their common projection. A bound on the total disagreement leads to a quadratic identity with a strictly positive constant term, ruling out 342 words.

## Scope of the formal proof

[SliceBudget.lean](lean/SliceBudget.lean) uses Lean 4.33.1 and its standard library. It checks the error estimate for a direction, the inequality excluding three monochromatic directions of a common color, and the final four-direction contradiction for arbitrary color counts satisfying the size restrictions. It was checked with the following command.

```sh
lean lean/SliceBudget.lean
```

[CycleProjection.lean](lean/CycleProjection.lean) proves both lower bounds from explicit cyclic codes and proves that the upper bound 341 in the fourth power implies 1,534 in the fifth power. It uses pairs of adjacent cyclic values, proves injectivity of each restricted projection, and counts every word twice. It defines a code as a finite set in which any two coordinatewise close words agree. Its lower bounds use a size-18 planar mask and the size-81 plane. All axiom reports use only standard Lean axioms.

This second file uses Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`. To use the pinned environment in this preprint, run

~~~sh
cd lean
lake exe cache get
lake env lean -DwarningAsError=true CycleProjection.lean
~~~

The fourth-power upper bound still relies on the written reduction to the color counts and the exhaustive computation.

## Exhaustive calculation

Run this in the paper directory on a 64-bit x86 machine with BMI2, GNU C++17 and Python 3.9 or later. The number selects the worker count. Each worker can use roughly 160 MiB of memory. Allow about an hour of total CPU time, with wall time depending on hardware and the worker count.

```sh
python3 check.py 4
```

The driver builds the four programs in a temporary directory, checks their assertions, combines parallel transcripts and compares them with [verify.txt](verify.txt). Keep assertions enabled. The reported quantities are size, number of leaves with multiplicity, minimum absolute vote sum in hundredths, minimum expected margin, maximum opposite margin floored at zero, and maximum number of opposite margins at least eight in a single code. The output describes representatives visited, so its counts depend on normalization.

| Program | Cases |
| --- | --- |
| [three.cpp](three.cpp) | Each direction has a size-18 projection |
| [two.cpp](two.cpp) | Exactly two directions have a size-18 projection |
| [few.cpp](few.cpp) | At least two directions lack size-18 projections, with the prefix test of Section 4.2 |
| [special.cpp](special.cpp) | The exceptional case where both sums of empty triples attain 41 |

The programs share [masks.hpp](masks.hpp) and [vote.hpp](vote.hpp). During development the first two searches evaluated the final weights directly. The third search saved its 29,716 leaves for a separate replay against the final weights, and the special case had no leaves. The supplied programs combine search and evaluation. The consolidated driver was then run from the beginning with six workers. It reproduced the complete transcript, including the 29,716 leaves in the third case and zero leaves in the special case. The normalization and the justification of the search still need independent mathematical review.

To build the paper, run twice with a TeX Live installation including Latin Modern.

```sh
pdflatex -no-shell-escape -halt-on-error -jobname=c9-votes main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=c9-votes main.tex
```

## Prior work and review status

On 17 December 2026 searches covered the literature, web pages, GitHub files, repositories and commits for combinations of “Shannon capacity”, “C9”, “nine-cycle”, “strong power”, “341”, “342”, “346” and “1534”. Some results use C9 as an index for a different optimization problem about the seven-cycle. No matching earlier bound was identified. The search was incomplete and does not establish priority.

OpenAI Codex developed the argument, verification code and paper. Independent mathematical and computational review is outstanding.

## Formal scope

Both lower bounds, the projection from the fourth upper bound to the fifth and the final budget inequalities. The coloring reduction and exhaustive search for the fourth power remain outside Lean. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
