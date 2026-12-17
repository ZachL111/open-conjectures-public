# Illumination of signed polymatroids

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Partial result on Hadwiger’s covering conjecture · Unrefereed preprint · Version 1**  
Published 2026-12-17T16:55:56Z · Original manuscript completed 2026-12-17T16:08:53Z

[Paper (PDF)](hadwiger-polymatroids.pdf) · [LaTeX](main.tex) · [Rational verifier](verify.py) · [Transcript](verify.txt)

For a nondecreasing submodular function $f$ with $f(\varnothing)=0$ and all singleton values one, put

$$
K_f=\{x\in\mathbb R^d:\ \sum_{i\in A}|x_i|\le f(A)\quad(\varnothing\ne A\subseteq[d])\}.
$$

The paper proposes three results. Counts below are individual illuminating directions, always arranged in opposite pairs.

- For every such body, at most $(63/32)2^d$ directions suffice.
- If all two-element sets have value greater than one and $f(H)=|H|$ implies $|H|<d/2$, then in every dimension $d\ge18$ fewer than $0.9\cdot2^d$ suffice.
- If the $2^d$ bound in opposite pairs fails anywhere in this class, it fails on a restriction in dimension 3 through 17 with all pair values greater than one and total value below half its dimension. The possible normal cones are determined by a finite set of patterns. No enumeration of those patterns is claimed.

These results concern equal positive singleton values after a common scaling. They leave the finite question, the equality classification and the [general illumination conjecture](https://en.wikipedia.org/wiki/Hadwiger_conjecture_%28combinatorial_geometry%29) open.

## Proof and obstacles

At a greedy vector, each tight set contains a coordinate of magnitude one. A positive coordinate of intermediate magnitude can tolerate a sign error if a chosen such witness comes earlier in the illuminating order. Each zero has two distinct positive witnesses, one of magnitude one. The proof averages the sign savings jointly with the costs of these zero constraints. It samples random directions and adds a direction for each missed generator. For small dimensions the first round uses each pair of opposite signs once.

A separate parity argument removes a subset of coordinates when the total value is at least half the dimension. The remaining body is another signed polymatroid on the other coordinates.

The argument can fail on a general unconditional convex body for two reasons. Intersection of tight sets uses submodularity. The existence of a second positive witness at every zero uses the common singleton value. A larger singleton can absorb a smaller one without the reverse containment, so collapsing that pair is unjustified. For unrestricted convex bodies there is no distinguished system of coordinate signs in the first place. We also examined perturbations of the sign directions for a body between a cube and its half-sized copy. A contact can split the normal weight equally between coordinates at an endpoint and coordinates at zero. The proof in this paper resolves those ties when the submodular deletion inequality is available. We have no general replacement for that inequality.

## Prior work and scope

- [SauersML’s matroid proof](https://github.com/SauersML/group-approximation/blob/dc7238667661d3ec738636a346e147265ab33d1c/research/op-hadwiger-matroid-bodies-proof.md) uses random orders, the positive association bound in the all-signs-matched case and finite reductions for matroids.
- The companion paper *Illumination of symmetrized matroid bodies* treats matroid rank functions and nonnegative sums of such functions. It supplies the idea of changing one weight by parity. The paper here re-proves the necessary reduction for real submodular functions and estimates the costs of intermediate coordinates. No result from the companion paper is required.
- [Dughmi, Roughgarden and Yan](https://arxiv.org/abs/1103.0040) discuss the strict inclusion of matroid rank sums in the class of monotone submodular functions. Section 1 adapts their example to equal singleton values. This distinguishes the underlying classes without claiming that the example itself requires the new proof.
- [Sun and Vritsiou](https://arxiv.org/abs/2407.11331) treat real unconditional bodies in dimensions three and four and additional classes. The stronger paired statement and the larger dimensions motivate retaining a self-contained finite reduction.

The priority search covered papers, web results and GitHub combining Hadwiger, illumination, unconditional bodies, polymatroids, submodular functions, generalized permutohedra and matroid bodies. The earlier matroid notes were the closest matches found. This search cannot establish priority.

## Reproduction

Python 3.10 or later and the standard library suffice. Keep assertions enabled.

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
~~~

The verifier checks the three scalar moments and the bounds used in the table, with all exponential errors rounded outwards using integers. It also checks the initial values of the infinite tail. The expectation inequalities, geometric reductions and decision procedure require the proof in the paper. They have not been formalized.

Compile twice with TeX Live and Latin Modern.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=hadwiger-polymatroids main.tex
~~~

OpenAI Codex generated this manuscript and verifier. Independent review, assessment of priority and formal verification remain outstanding.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
