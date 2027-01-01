# Nowhere-zero 5-flows on two classes of cubic graphs of oddness six

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Manuscript](five-flow-six.pdf) · [LaTeX source](main.tex) · [Statements](Statement.md) · [Prior work](PRIOR-WORK.md) · [Checks](verify.py) · [Transcript](check.txt)

## Result

A cyclically 6-edge-connected cubic graph with two perfect matchings sharing at most three edges admits a nowhere-zero 5-flow. Independently, cyclic connectivity at least ten suffices for oddness six.

The general oddness-six problem remains open. Within the cyclically 6-edge-connected class, a counterexample of oddness six would have cyclic connectivity 6 through 9 and every two perfect matchings would share at least four edges.

## Proof guide

1. Section 2 derives the four possible cut profiles of an unsuccessful alternating signing. A successful signing gives an integer flow by one max-flow calculation.
2. Section 3 fixes the signs off three edges that pair the six odd circuits. A cut function becomes modular on positive ideals. The possible constraints on the eight endpoint choices reduce to zero, one, two or three constrained pairs of links. The one-pair case uses two intersecting families of witnesses.
3. Section 4 dispenses with the pairing assumption at cyclic connectivity ten. Four simultaneous 11-edge cuts would label the vertices by subsets of a four-element set. A bound on nonbacktracking walks forces large cells on both sides of each cut. A tree projection and degree parity then contradict the total Hamming length of 44.

## Verification

Run `sh verify.sh` in this directory with standard Python 3.9 or later. To compile the manuscript run `tectonic main.tex` or compile twice with pdfLaTeX. The mathematical proof can be read without running any code.

The tests enumerate the numerical cut possibilities, restricted terminal choices, small boundary budgets, walk inequalities and cube projections. The final test runs all eight choices on each of 80 constructed graphs, verifying the range and conservation of every flow returned. The examples have a specified factor with six odd circuits. Minimum oddness and cyclic connectivity are not certified for the examples. The histogram can depend on the Python version.

OpenAI Codex assisted with the derivations, writing, computations and internal adversarial review. The tests check finite steps. Independent human review, formal verification and a complete priority assessment are outstanding.
