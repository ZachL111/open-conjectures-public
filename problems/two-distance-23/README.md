# Uniqueness of the maximum two-distance set in dimension 23

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Manuscript](two-distance-23.pdf) · [LaTeX](main.tex) · [Exact statement](Statement.md) · [Prior work](PRIOR-WORK.md) · [Verification script](verify.sh)

Every set of 277 points in $\mathbb R^{23}$ with exactly two distances between distinct points is similar to the example of Ge, Koolen and Munemasa. The result answers their [uniqueness question after Proposition 3](https://arxiv.org/html/2504.18110v4), also posed in [Lee and Yu, Section 6](https://arxiv.org/html/2612.35306v1#S6).

Lee and Yu established the maximum of 277. Their distance-ratio restriction lets us scale the two squared distances to four and six. The main challenge is to show that every such set has 276 points on one sphere, without assuming a spherical subset at the outset.

## Structure of the proof

* Sections 2–4 derive binary moment identities and embed the difference lattice in the orthogonal complement of a vector of squared norm six in an even unimodular lattice of rank 24.
* Sections 5–6 use those binary identities and covariance bounds to exclude every ambient lattice with roots.
* Sections 7–9 use integral coordinates arising from the 276 equiangular lines in the Leech lattice. They identify every configuration on the two smallest concentric spheres about a suitable center with at least two points on the inner sphere. They then bound occupancy on any such inner sphere for a hypothetical different configuration.
* Sections 10–11 combine a finite search over compatible subsets of the 276 labels with a global inequality summed over all coordinates. Its upper bound is a strictly negative quadratic, a contradiction.

The proof is computer-assisted. The finite calculations below are part of the argument. General maximum-size questions in other dimensions remain outside the scope of the theorem.

## Reproduction

Run **sh verify.sh** from the directory containing these files with Python 3.9 or newer, a C++17 compiler named **c++** supporting the GCC or Clang bit-counting builtins, and **diff**. The compiler helper uses a temporary subdirectory in this folder. No external data, package installation, network or numerical solver is needed. The first three scripts can also be run independently. The last automatically imports its two local dependencies and compiles its C++ helper.

| Source | Purpose | Transcript |
|---|---|---|
| [ArithmeticCheck.py](ArithmeticCheck.py) | Rational checks on level inequalities, eigenvalue bounds, moments and sphere cutoffs | [Output](ArithmeticCheck.txt) |
| [ShellCheck.py](ShellCheck.py) | Binary labels, weight ranges, 128800 distinct high blocks and the 42 remaining small supports for a positive triple | [Output](ShellCheck.txt) |
| [LayerCheck.py](LayerCheck.py) | Intersections among 119049 candidates for the outer sphere, with maximum 38 | [Output](LayerCheck.txt) |
| [LeechVerify.py](LeechVerify.py) and [LayerOrbit.cc](LayerOrbit.cc) | Orbit representatives, binary elimination, compatibility search and 9280 exact rational inequalities | [Output](LeechVerify.txt) |

The search retains 1517 marked and 2077 unmarked representatives. Eighteen reach the binary completion step. Only 85 choices from one representative remain after the distance and size tests. Each would require 180 points on the middle sphere, and none admits even one.

To rebuild the PDF, run **pdflatex -jobname=two-distance-23 main.tex** three times for cross-references.

OpenAI Codex developed the arguments, searched for prior work, conducted internal proof reviews and prepared the manuscript and software in response to a research request from Zachary J. Lewis. Independent human review of correctness and priority is outstanding.
