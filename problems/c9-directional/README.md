# Directional intersections for the nine-cycle

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Computer-assisted upper bounds for the nine-cycle · Unrefereed preprint · Version 1**  
Published 2026-12-17T19:07:04Z · Original manuscript completed 2026-12-17T19:06:55Z

[Paper (PDF)](c9-directional.pdf) · [LaTeX](main.tex) · [Verifier](verify.py) · [Transcript](verify.txt) · [Lean arithmetic](lean/Directional.lean) · [Lean transcript](lean.txt)

Writing $a_d=\alpha(C_9^{\boxtimes d})$, the proposed bounds are
$324\le a_4\le338$ and $1458\le a_5\le1521$. The two upper bounds
improve the [signed-vote bounds](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/c9-votes)
of 341 and 1,534. The lower bounds are the standard products.
[Bohman, Holzman and Natarajan](https://doi.org/10.37236/2598)
ask whether the Shannon capacity of the nine-cycle equals $81^{1/3}$.
That question remains open.

## Method

In a hypothetical four-dimensional code of size 339, projecting each
adjacent pair on any one axis gives nine three-dimensional slices of total
size 678. Their total positive excess above 75 is at least three. The earlier
signed votes give a color to each slice of positive excess. Two such slices
from different directions with equal colors have transposed intersection
labels after normalization. Only 242 labels survive this test.

A heavy slice, of size at least 77, can meet its color in at most one
other direction with opposing excess at most two. For light slices,
of size 76, the four impossible same-color multiplicity patterns are
$(3,3)$, $(1,2,3)$, $(1,1,2,2)$ and $(1,1,1,3)$. Each pattern has
integer weights that count an intersection oppositely at its two ends,
while a lower bound computed separately at each slice forces a positive
sum. Together these tests rule out size 339. At size 338 the guaranteed
excess per direction is just one.

The second theorem gives additional restrictions at equality. In any
338-word code, all 36 adjacent-pair projections have size at most 78,
with at most two of size 78. Each of those two would force a unique
same-color partner of size 76. At size 1,521 in dimension five, every
double projection has size at most 77.

## Reproduction

The short check needs Python 3.9 or newer with no third-party packages.

```sh
python3 -I verify.py
```

This runs all incidence, antisymmetry, weight and count checks using
[rows.txt](rows.txt) and [weights.txt](weights.txt). The first 242 records
after the count in rows.txt encode the transpose involution and canonical
mask representatives. The next 1,333 records are the triples of multisets
from the finite search, omitting triples with no retained slot. Each record
starts with the slice size and has three sorted nine-entry rows padded with
zeros. Each weights.txt record starts with a pattern and an ordered pair
of multiplicities, followed by the 242 weights in label order.
The 44 entries of [joins.txt](joins.txt) specify pairs of retained
labels from different rows when the third row contains a mask of
margin at least eight. These pairs give 87 directed arcs. Repeatedly
deleting arcs ending at a sink leaves 25, four and finally zero arcs.
The integer checks require no optimization software.

To regenerate the rows, use GNU C++17 on 64-bit x86 with BMI2, keep
assertions enabled and allow at least 2 GiB of free temporary disk space.

```sh
python3 -I verify.py --full
```

This sequential replay can take over an hour on a dedicated core.
It recompiles [three.cpp](three.cpp), [two.cpp](two.cpp), [few.cpp](few.cpp)
and [special.cpp](special.cpp) from the earlier signed-vote search,
including [masks.hpp](masks.hpp), [table.txt](table.txt) and the output step
added to [vote.hpp](vote.hpp). It checks leaf counts, runs the two-pass
[reduce.cpp](reduce.cpp) and compares the resulting rows and join pairs byte-for-byte.
The mathematical justification of the search reductions is in Section 4
of the earlier paper. The new filtering, weighting and contradiction are
explained in this preprint.

During development the three-full and two-full branches were rerun.
The other branches used the earlier five saved files containing 29,716
leaves and the earlier empty special case. The two-pass reduction on these
inputs matched rows.txt and joins.txt exactly. The combined sequential driver has not
been run end to end in this revision.

## Arithmetic checks

```sh
(cd lean && sh verify.sh) | diff -u lean.txt -
```

The standalone Lean file checks the excess threshold, the final
heavy-slice contradiction, the four positive sums, the sorted count
argument, the fifth-power implication, persistence of three-step closed
walks under arc deletion and the final color argument for the partners. The finite search, intersection
labels and application of the weight inequalities are outside Lean.

OpenAI Codex developed the preprint and checks. Independent mathematical
and computational review and a definitive priority search remain outstanding.

## Formal scope

The excess threshold, pattern counting, closed walk persistence, partner colors and projection arithmetic. The slice enumeration, labels and numerical certificate are checked separately. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
