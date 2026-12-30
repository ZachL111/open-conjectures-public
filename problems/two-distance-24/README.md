# Two distances and isosceles triangles in dimension 24

Zachary J. Lewis · Independent researcher · AI-assisted preprint

[Read the preprint](two-distance-24.pdf) · [LaTeX](main.tex) · [Prior work](PRIOR-WORK.md)

The largest two-distance set in Euclidean 24-space has **300** points. The largest set in which every triple has a repeated distance has **301**. The main theorem excludes every set of 301 points with all squared distances four and six, including nonspherical sets. The lower examples use the edge midpoints of a regular simplex and those same midpoints with the center added. These are exact answers in a single dimension for [Erdős 502](https://www.erdosproblems.com/502) and [Erdős 503](https://www.erdosproblems.com/503). The all-dimension questions remain separate.

## Reproduce the computations

In this directory with Python 3.9+ and a C++17 compiler supporting signed `__int128`, run

```sh
sh verify.sh
```

The script uses the Python standard library and a temporary location for the compiled program. It checks the output against [results.txt](results.txt). Set `CXX` to specify a compiler executable instead of `c++`. Keep assertions enabled. No network, solver or data download is needed.

| Calculation | Files |
| --- | --- |
| Level sizes at a root | [levels.py](levels.py) |
| Planes with three root lines | [planes.cc](planes.cc) |
| Sign shell with a prescribed pattern | [golrank.py](type4/golrank.py), [nonalt.py](type4/nonalt.py) |
| Norm-eight center | [octdet.py](type4/octdet.py), [type4_301.py](type4/type4_301.py) |
| Norm-six center | [reduction.py](type3/reduction.py), [model.py](type3/model.py), [check.py](type3/check.py), [11 integer certificates](type3/) |
| Independent arithmetic replay of the norm-six case | [replay.py](type3/replay.py) |

The scripts verify finite calculations in the proof. The reduction to those calculations and the mathematical derivation of the constraints are in the paper. [search.py](type3/search.py) is optional numerical discovery code using NumPy, SciPy and Clarabel. It writes certificate files, so use it only on a working copy. The precise numerical output may vary. Only the exact integer and rational tests are used in the proof.

## Build the PDF

Run `pdflatex -no-shell-escape -halt-on-error -jobname=two-distance-24 main.tex` three times. No external files are needed for the text.

## Disclosure

Zachary J. Lewis initiated this research. OpenAI Codex developed the arguments, searched for prior results, wrote the manuscript and scripts, and performed internal reviews and independent computational checks. This is an unrefereed preprint. Independent human review of correctness and priority is outstanding.
