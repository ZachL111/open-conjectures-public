# Sharp bounds for Hartman–Maldacena growth under the null energy condition

Zachary J. Lewis · 31 December 2026 · Unrefereed candidate proof

[Read the paper](entropy-growth.pdf) · [LaTeX source](main.tex) · [Run the checks](check.py)

Published `2027-01-01T00:47:07Z` (`2026-12-31T16:47:07-08:00`). Original manuscript completed `2027-01-01T00:30:25Z`. Run [verify.sh](verify.sh) with `sh verify.sh` to reproduce the [recorded checks](check.txt). Compiling [main.tex](main.tex) produces `main.pdf`.

## The question

How fast can the connected surface linking two sides of a static anti-de Sitter black hole grow when the horizon area density or the mass density is fixed? [Li and Yang, Section 6](https://arxiv.org/abs/2205.15154v3) raised the hyperbolic extension and the role of weaker assumptions on matter. The candidate answer depends on horizon curvature.

| Horizon geometry and matter hypothesis | Fixed horizon area density | Fixed mass density |
| --- | --- | --- |
| Planar or spherical, null energy condition | Vacuum maximizes growth | Vacuum maximizes growth |
| Hyperbolic, dominant energy condition | Vacuum maximizes growth | Vacuum maximizes growth |
| Hyperbolic, null energy condition alone | The sharp supremum equals the planar value at that area density | Growth is unbounded |

The comparison is for the symmetric connected Hartman–Maldacena branch turning in the first interior interval of a nondegenerate horizon. The mass statement uses Schwarzschild–AdS falloff. A disconnected surface may give the physical entropy before the connected branch reaches its peak rate. The counterexamples use conserved effective matter sources in Einstein gravity. Their microscopic realization, stability and existence of a boundary field theory remain open.

## Proof and prior work

The timelike coordinate changes across the horizon. The proof derives the null inequalities on each side, bounds the initial interior slope and compares the interior equations with a function equal to the vacuum solution up to its growth maximum. Past that radius the comparison function holds the normalized growth constant. For negative curvature, varying the location of a smooth exterior transition allows the mass to stay fixed as the horizon grows.

- [Hartman and Maldacena](https://arxiv.org/abs/1303.1080) developed the connected surface description.
- [Mezei, Section 3](https://arxiv.org/abs/1612.00082) already derived the planar Schwarzschild velocity bound. Section 3 of this note distinguishes the interior differential condition used there from the Lorentzian null energy condition and constructs an example separating pointwise metric comparison from the growth bound.
- [Li and Yang](https://arxiv.org/abs/2205.15154v3) already proved planar and spherical bounds under dominant energy. The proposed extensions here concern null energy for curved horizons and the hyperbolic case under dominant energy.
- [Xiao and Yang](https://arxiv.org/abs/2204.12239) already proved the planar and spherical null-energy Penrose inequality and exhibited its hyperbolic failure. Their redshift construction motivates the hyperbolic family here. The additional claims concern optimal interior growth and unboundedness at one prescribed mass.

A search through 31 December 2026 used web and arXiv literature searches for the original paper and its identifier, Hartman–Maldacena growth, entanglement velocity, black-hole interior null inequalities, hyperbolic Penrose counterexamples and fixed-mass bounds. A targeted search of publicly indexed GitHub pages also looked for hyperbolic growth results. No matching resolution of this combination of curved-horizon questions was identified. Search coverage is incomplete and priority remains unverified.

## Reproduction

With a standard TeX Live installation, Python 3, SymPy and mpmath, run

```sh
pdflatex -halt-on-error main.tex
pdflatex -halt-on-error main.tex
python3 check.py
```

The checks were run with SymPy 1.14.0 and mpmath 1.3.0. They derive mixed Ricci components directly from the two diagonal metrics in bulk dimensions 4, 5 and 6. They also integrate a twice continuously differentiable quintic transition in the four-dimensional hyperbolic example and tune its location by bisection. With mass parameter 1 and horizon radii 3, 10, 30 and 100, the sampled squared factors at half the horizon radius are approximately 34.87, 4,368.75, 354,318.75 and 43,749,375. The proof itself uses arbitrary smooth transitions. These checks test identities and examples. They do not constitute formal verification.

OpenAI Codex, including parallel agents, developed the candidate proof, drafted the paper and assisted with literature searches and computational checks.
