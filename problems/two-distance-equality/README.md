# Uniqueness of maximum two-distance sets in dimensions 22 and 24

Zachary J. Lewis · Independent researcher · AI-assisted preprint

[Read the paper](two-distance-equality.pdf) · [LaTeX](main.tex) · [Prior work and scope](PRIOR-WORK.md)

Every maximum two-distance set in Euclidean dimension 22 is similar to the 275-point McLaughlin configuration. In dimension 24 the only maximum is the set of 300 edge midpoints of a regular simplex. Adjoining the center gives the unique maximum isosceles set in dimension 24.

The first proof is short and uses no computer calculations. The second excludes all 300-point sets with squared distance ratio 2 to 3, including nonspherical configurations. It uses several lemmas and a four-point system from [the cardinality paper](https://github.com/ZachL111/open-conjectures-public/tree/a9db7fccc5f02be1d477ccdd477004f6c048e4a4/problems/two-distance-24). The earlier upper bound of 300 by itself permits equality at this ratio.

## Reproducing the finite checks

Run `sh verify.sh` in this folder. Use Python 3.9 or later with assertions enabled and a C++17 compiler supporting signed `__int128`. No solver, network access or external data are needed. The script compares its transcript with [results.txt](results.txt).

* [levels.py](levels.py) excludes pairs of large coordinate levels. [planes.cc](planes.cc) enumerates 69,561,260 triples of moment profiles. After the covariance and determinant tests, 69,478,601 remain, of which 3,978 require third moments.
* [type4](type4/) checks the binary calculation for the two marked octads, 203 shell profiles and 15,025 single-coordinate inequalities.
* [type3](type3/) checks the subsample bounds and all eighteen four-point certificates. A second implementation reconstructs the inequalities from inner products.

## Disclosure

Zachary J. Lewis initiated this work. OpenAI Codex developed the arguments, searched for prior results, wrote the manuscript and programs and performed the internal checks, including the second implementation. This is an unrefereed preprint. Independent human review of the proof and priority is outstanding.
