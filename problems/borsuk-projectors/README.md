# Borsuk partitions of Hermitian matrices

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Sharp bounds in two invariant classes · Unrefereed preprint · Version 1**  
Published 2026-12-17T16:55:56Z · Original manuscript completed 2026-12-17T16:08:53Z

[Paper (PDF)](borsuk-projectors.pdf) · [LaTeX](main.tex) · [Lean](lean/ProjectorCaps.lean) · [Transcript](lean.txt) · [Python](verify.py) · [Checks](verify.txt)

## Results

The preprint proposes the bound $d+1$ from [Borsuk's problem](https://en.wikipedia.org/wiki/Borsuk%27s_conjecture) for every bounded positive-diameter set of self-adjoint three-by-three matrices of a fixed trace invariant under conjugation over the relevant field. Distances are measured in the Frobenius norm. Unions of orbits are allowed.

| Field | Real ambient dimension | Upper bound | Example requiring every part |
|---|---:|---:|---|
| Real, orthogonal conjugation | 5 | 6 | All real rank-one orthogonal projectors |
| Complex, unitary conjugation | 8 | 9 | All complex rank-one orthogonal projectors |

The complex rank-one projector set in size $n\ge2$ requires at least $n^2$ smaller-diameter sets. In size three it follows that the complex analogue of the nine-dimensional real projector counterexample meets Borsuk's bound exactly. The unrestricted low-dimensional cases remain open here.

## Argument

1. A projective open set covered at multiplicity at most two by sets without orthogonal pairs admits a continuous choice of unit representative on each complex line. The proof joins local sections through a common line on each component of a pairwise overlap. This construction handles disconnected sets.
2. Grouping adjacent multiplicities and applying Borsuk–Ulam gives a line in at least $2n-1$ members of any such unrestricted complex cover. They all miss its perpendicular projective subspace. Iteration gives $n^2$.
3. Nine explicit centers in $\mathbb C^3$ give squared overlap greater than $259/500$ everywhere. Six suffice over $\mathbb R$. Two vectors in one corresponding cap have absolute inner product at least $9/250$.
4. A diameter pair can be diagonalized in opposite eigenvalue order. Repeated eigenvalues can obstruct using the top eigenspaces to separate every diameter pair, or the bottom ones. They cannot obstruct both choices for the same set. This makes one cap construction work for the whole union of orbits.

## Priority and comparisons

- [Myeongjin Kang](https://doi.org/10.5281/zenodo.23432031) previously proved the exact value nine for the complex projective plane and identified the Hesse boundary issue. The present treatment covers arbitrary invariant unions and gives an alternative lower-bound proof and explicit squared overlap above 0.518.

- [OpenAI's real projector counterexample](https://github.com/openai/math/blob/main/preprints/A-nine-dimensional-counterexample-to-Borsuks-covering-assertion-September-23-2026/paper.pdf) concerns lines in $\mathbb R^4$. It motivates the overlap argument. The real lower bound is included for comparison, with no priority claimed. The proof here uses Borsuk–Ulam directly.
- [acprk's numerical note](https://github.com/acprk/openai-math-followups/blob/884a363738c1c91d1232698e6c35091ac023c34c/results/03-borsuk.md) suggested nine parts for complex lines in size three using [nearest Hesse lines](https://github.com/acprk/openai-math-followups/blob/884a363738c1c91d1232698e6c35091ac023c34c/scripts/borsuk/sic_cover.py). That particular partition has a class of full diameter even after discarding all ties. For $0<t<1$ the lines of $(1,-t,0)$ and $(t,-1,0)$ have the same unique nearest center and tend to perpendicular lines. Section 3 changes the centers and proves a uniform gap. The proposed new contributions include the complex lower bound, the strict cap cover and the transfer to arbitrary spectra and unions.
- [Govc, Marzantowicz and Pavešić](https://arxiv.org/abs/1710.03333) obtain the related covering-type lower bound for good covers. Our covering sets and intersections may have several components. The same cardinality cannot be inferred by assuming a good cover.
- Searches of papers, web indexes and GitHub combined Borsuk with complex projective spaces, projectors, Hermitian matrices, unitary conjugation, orthogonality-free sets, covering radii, Hesse SIC and related terminology. No claim of exhaustive priority is intended.

## Reproduction

Use Lean and Mathlib v4.33.1 from the pinned Lean project.

~~~sh
(cd lean && lake exe cache get && lake env lean ProjectorCaps.lean)
~~~

The file proves the real inequalities combining three estimates on the best squared overlap. It assumes those estimates and the stated order relations. The arguments selecting phases, gluing sections, invoking Borsuk–Ulam and analyzing diameter pairs are in the paper.

Use Python 3.10 or later with assertions enabled.

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

This separate check uses rational interval bounds on the magnitude ratios for both cyclic orders and all choices of the pair with better phase. It also checks eigenspace dimensions for nine pairs of multiplicity patterns. The analytic proof is independent of the program.

Compile twice with TeX Live and Latin Modern.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=borsuk-projectors main.tex
~~~

OpenAI Codex generated this preprint and the companion checks. Independent review, full formal verification and assessment of priority are outstanding.

## Formal scope

The real inequalities in the three overlap estimates. The topology, choice of phases and matrix arguments remain on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
