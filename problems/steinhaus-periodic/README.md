# The measurable Steinhaus problem for periodic configurations

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Manuscript](steinhaus-periodic.pdf) · [LaTeX](main.tex) · [Theorems](Statement.md) · [Related work](PRIOR-WORK.md) · [Checks](verify.py) · [Transcript](check.txt)

The paper proves that no measurable set meets almost every translated and rotated copy of a fixed full-rank lattice in the same positive finite number of points, in any dimension at least two. This covers finite unions of cosets and a weighted version. Even tiling on any nonempty open set of rotations is impossible.

The case of a single lattice at multiplicity one is the measurable Steinhaus problem. The proof is independent of the author's earlier [rational planar](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/steinhaus) and [higher-dimensional](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/steinhaus-lattices) arguments. The unrestricted pointwise question without measurability is separate.

## How the proof works

1. Sections 2 and 3 compare spatial tails and Fourier energy by sampling on dual spheres and estimating smoothed radial lattice counts. The planar case uses tangential shifts in thin annuli.
2. Section 4 bounds how many disjoint chains of directions and inverse radii can have significant energy. This controls the cost of combining many frequency bands before a decay rate is known.
3. Sections 5 and 6 count simultaneous large values for configurations of three nearby points. In dimensions at least three this uses the projection of surface measure to a two-dimensional plane. The planar argument uses a trilinear Fourier estimate and [Raz and Zahl, Proposition 3.4](https://arxiv.org/abs/2108.07311v3).
4. Section 7 gives a power bound for the mass outside large balls. Improving it forces local translation estimates incompatible with the gap above zero in the values of the function.
5. Section 8 restricts the proof to a prescribed open set of rotations by localizing angular averages. For a fixed candidate the tiling rotations form a closed nowhere dense set.

## Reproduction

Run `sh verify.sh` with Python 3.9 or newer. The standard-library script checks exact exponent inequalities. Finite tests cover shifted profiles, phase and projection derivatives, coset weights, spline refinement, the disjoint tree decomposition, and rotation identities through dimension ten. The analytic proof does not depend on these tests.

Compile `main.tex` with Tectonic or run pdfLaTeX three times.

OpenAI Codex generated the argument and proofs, tested identities and parameter inequalities, screened the literature and assisted with manuscript preparation. Independent human review of the proofs and priority remains outstanding.
