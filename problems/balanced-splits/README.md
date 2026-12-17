# Balanced splits of odd polygons with large total chord length

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate proof with prior small cases · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:12:16Z · Original manuscript completed 2026-12-17T12:29:08Z

[Paper (PDF)](balanced-splits.pdf) · [LaTeX](main.tex) · [Projection check](strip.py) · [Pair check](pair.cpp) · [Expected transcript](verify.txt)

[Tomar’s Conjecture 10.6](https://hexagonmath.org/pdf/2612.00226v5#page=57) asks for a balanced split of every convex polygon with an odd number of vertices and sufficiently large total chord length. The score penalizes pairs in the chosen block whose vertices are closer to opposite endpoints of its complementary chain.

Theorem 1 covers **every odd size from 15 upward**. It includes equality in the total chord threshold and charges every pair, so the split also handles all choices at ties. The new range compared with the December 17 manuscript of Yorgancı and Codex is 15 through 53 vertices, or $7\le m\le26$. The argument has two steps.

1. A probability distribution on pairs of edges translates the chord condition into an angular concentration bound. A Fourier coefficient then gives a direction in which half the vertices have large mean depth from the median line.
2. A two-point inequality bounds differences of distances to the cap endpoints. When the inequality is summed over distinct pairs, an extra term from the omitted diagonal is essential in the first three cases.

## What the full conclusion depends on

[İshak Bedir Yorgancı and Codex, version 5](https://github.com/isobed18/dots-maths/blob/6868586ba093a2ce5231b28ac2983bd91e551117/papers/odd-cycle-complements/manuscript.md) report the balanced cases of 5 through 13 vertices and all odd sizes from 55 onward. Their paper also treats a related marked chord inequality. Their [Appendix B](https://github.com/isobed18/dots-maths/blob/6868586ba093a2ce5231b28ac2983bd91e551117/papers/odd-cycle-complements/appendix-b-analytic.md) gives the metric form of the balanced score and employs a median strip. Our proof derives the score directly and uses different projection and pair inequalities.

The new proof for $m\ge7$ stands alone. Combining it with their Theorems 2a–2c for $2\le m\le6$ would settle Conjecture 10.6. Their work is an unrefereed GitHub preprint. Our review included the analytic five-vertex case and replayed the supplied certificates for seven through thirteen vertices at the pinned commit, including archive hash and manifest checks. Those replays use the authors’ checkers. Independent mathematical review of both arguments remains important.

This result concerns the geometry of a conjecture arising in the study of odd cycle complements. It gives no resolution of asymptotic tensor rank or the Shannon capacity of the nine-cycle.

## Reproduction

Use Python 3.9 or later and a GNU C++17 compiler on a 64-bit platform. Keep Python assertions enabled. Run the following commands in this directory.
```sh
g++ -std=c++17 -O3 -ftrapv pair.cpp -o pair
python3 strip.py > actual.txt
./pair >> actual.txt
python3 c9.py >> actual.txt
diff -u verify.txt actual.txt
```

The projection checker uses rational arithmetic and integer square roots. The pair checker bisects four-dimensional boxes, rounds intervals outwards and checks its square roots with integer comparisons. Its output columns are $100K$, $1000c$, $100P$, $100q$, $1/\lambda$ (zero for $\lambda=0$), and the number of visited boxes. The final command before the comparison checks the separate nine-cycle witnesses below. The calculations certify specific inequalities and witnesses. The logical reductions in the paper require mathematical review.

Build the paper twice for cross-references with TeX Live and Latin Modern.

```sh
pdflatex -no-shell-escape -halt-on-error -jobname=balanced-splits main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=balanced-splits main.tex
```

## Attempts on the Shannon capacity of the nine-cycle

[Bohman, Holzman and Natarajan](https://holzman.technion.ac.il/files/2012/09/indcubesejc.pdf#page=4) asked whether the third power already attains the [Shannon capacity](https://en.wikipedia.org/wiki/Shannon_capacity_of_a_graph) of $C_9$. The construction $z=2x+4y\bmod 9$ has 81 codewords. The corresponding lower bound is $81^{1/3}$ and the Lovász upper bound is $9\cos(\pi/9)/(1+\cos(\pi/9))$. The gap remains open.

We investigated whether the finite slice method of [Mergen’s December 16 summary](https://www.gokhanmergen.com/agentic-information-theory/papers/shannon-capacity-c9-bounds.html), extended to 77 words in a separate draft, could provide the required asymptotic bound.

* **Iteration.** Put $\alpha_d=\alpha(C_9^{\boxtimes d})$. Fixing a coordinate to each consecutive pair of symbols and then erasing it gives nine projected codes. Each word is counted twice, so $\alpha_{d+1}\le(9/2)\alpha_d$. Starting with the separate candidate bound $\alpha_4\le342$ yields $\alpha_5\le1539$, but the exponential base $9/2$ exceeds even the Lovász bound. A fixed finite improvement followed by this recurrence cannot settle the conjecture.
* **Extension to 76 words.** A 77-word argument can exploit an 18-word projected code in each coordinate direction. Deleting $(0,0,0),(1,1,6),(3,7,7),(5,5,3),(7,3,8)$ from the 81-word construction leaves no such projection in either of the first two directions.
* **Templates with full projections.** [A second explicit 76-word code](c9.py) has a full projection in each direction. For a template $z=ax+by+c$ with one coefficient in $\{2,7\}$ and the other in $\{4,5\}$, compare each of the 27 projected sets $S$ with its template projection $T$. Even the best of the 72 templates has minimum margin $2|S\cap T|-|S|$ equal to $-1$. The largest overlap in three dimensions is 59. Thus the simple majority rule for every projection fails even under the full-projection hypothesis.

The two witnesses rule out these particular extensions. They leave the capacity and the exact fourth-power independence number unresolved.

## Prior work search and review status

On 17 December 2026 we checked Tomar’s version 5, the cited GitHub preprint and its analytic appendix, and searched the web and GitHub files and commits for combinations of “Tomar”, “Euclidean prices for tensors”, “balanced split”, “10.6”, “cycle complements”, “median strip” and “polygon”. We found no earlier result covering the intervening sizes. Search coverage is incomplete and priority remains subject to review.

OpenAI Codex developed the argument, wrote the software and prepared this research draft. A second automated review reran both interval calculations. Neither draft has received external peer review as part of this project.

Run [verify.sh](verify.sh) to reproduce and compare the [saved transcript](verify.txt).
