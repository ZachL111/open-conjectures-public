# Eleven sets for real projective three-space

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Sharp bound for invariant families in order four · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:29:56Z · Original manuscript completed 2026-12-17T17:19:14Z

[Paper (PDF)](borsuk-eleven.pdf) · [LaTeX](main.tex) · [Lean](lean/ElevenCells.lean) · [Transcript](lean.txt) · [Integer check](verify.py) · [Output](verify.txt)

The rank-one orthogonal projectors on $\mathbb R^4$ have **Borsuk number eleven** in the Frobenius metric. The [introduction to the OpenAI paper](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026/build/sections/introduction.tex) proves that ten sets of smaller diameter do not suffice and explicitly leaves the exact value open. The [Erdős Problem a Day project](https://erdosproblemaday.com/day/505-openai-borsuk-fails-in-dimension-nine-refereed) certified the eleven-set upper bound on 20 October 2026. This paper proposes eleven as the sharp universal count over all bounded, fixed-trace, orthogonally invariant sets of real symmetric matrices of order four and positive diameter.

## Construction

For a line with unit representative $z=(x,t)\in\mathbb R^3\times\mathbb R$, maximize $|v\cdot z|$ over the following eleven vectors, retaining their given lengths.

| Type | Vectors | Count | Minimum absolute inner product within a cell |
| --- | --- | ---: | ---: |
| Pole | $(0,0,0,23)$ | 1 | $1/2$ |
| Cube | $(15,\pm15,\pm15,0)$ | 4 | $4/29$ |
| Edge | $(\pm21e_i,16)$ | 6 | $81/593$ |

The inequalities apply even when the maximum is tied. Thus each closed cell of projectors has diameter at most $32\sqrt{674}/593$, strictly below $\sqrt 2$. The invariant-family result uses a second argument. Opposite ordering of two spectra forces their top eigenspaces to be orthogonal at a diameter pair except for one specific eigenvalue pattern. This obstruction and its reflected version at the bottom cannot occur in the same family.

## Prior work and limits

- [OpenAI, Theorem 1.1](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026/paper.pdf) gives the lower bound. We use it as an external theorem.
- [acprk’s October note](https://github.com/acprk/openai-math-followups/blob/884a363738c1c91d1232698e6c35091ac023c34c/results/03-borsuk.md) and its [numerical script](https://github.com/acprk/openai-math-followups/blob/884a363738c1c91d1232698e6c35091ac023c34c/scripts/borsuk/rp3_voronoi.py) proposed the same count through a search for eleven unit centers. The numerical configuration suggested a symmetric pattern after further optimization. The preprint replaces the search by three types of integer forms, with a proof by convex combinations. Its proof does not require a numerical optimizer or an assumption that an untested unit-center arrangement works.
- [Erdős Problem a Day’s exact certificate](https://erdosproblemaday.com/day/505-openai-borsuk-fails-in-dimension-nine-refereed) uses rational unit vectors and a polytope vertex enumeration. It already settles the exact count. The guarantee $1/M-1$ derived there from $M\approx0.888222$ is about $0.12584$. The elementary construction here raises the absolute inner-product guarantee to $81/593\approx0.13659$. Cell diameters and covering radii are different objectives. We do not claim a better cap radius.
- The companion paper *Borsuk partitions of Hermitian matrices* uses extreme eigenspaces for matrices of order three. The four-dimensional spectral calculation here deals also with multiplicities three and two in the same pair.
- Searches of arXiv, web indexes, GitHub files and commits included real projective three-space, RP3, projectors, orthogonal lines, eleven sets, Borsuk number, nine-dimensional counterexample and spherical coverings by antipodal caps. The earlier exact certificate is credited above. This is a bounded priority search.

The last paragraph gives an explicit pair of orbits in order five where the top and bottom obstructions coexist. This rules out the same global choice of extreme eigenspace for all orders. The argument does not determine the Borsuk number of arbitrary subsets of nine-space, and gives no counterexample in lower dimension. It makes no optimality claim for the inner-product margin across other covers.

## Reproduction

With Lean and Mathlib 4.33.1 on the search path, run

~~~sh
(cd lean && lake exe cache get >&2 && lake env sh verify.sh) | diff -u lean.txt -
~~~

The kernel checks the inequality on the three explicit lists of integer rays. The second theorem verifies the scalar argument with the two reversed spectra. The file does not formalize the description of the cones, the matrix argument, the topological lower bound or the whole theorem.

Python 3.10 or later with assertions enabled suffices for a separate check.

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

This program starts from all 22 signed vectors. For each of eleven choices $v$ the cone is given by the inequalities $(v-w)\cdot z\ge0$ for all other signed vectors $w$. The cone is full dimensional since $v$ strictly wins at itself. It is pointed since the score vectors span four-space and occur with both signs. Every extreme ray therefore has at least three linearly independent active constraints. The program takes signed cofactor vectors for all triples of rows, discards zero or infeasible vectors, removes positive multiples and tests every pair of rays by integer dot products. The paper gives a direct proof independent of this enumeration.

Compile twice with TeX Live and Latin Modern.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=borsuk-eleven main.tex
~~~

OpenAI Codex generated the manuscript and supporting checks. Independent mathematical review, full formal verification and assessment of priority are outstanding.

## Formal scope

Lean checks the inner-product bounds for the three generator lists and the scalar implication in the spectrum lemma. The geometric argument and the cited lower bound are outside Lean. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
