# A common modulus in squarefree covering systems

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Read the paper](common-modulus.pdf) · [LaTeX](main.tex) · [Prior work and scope](PRIOR-WORK.md)

A covering system is a finite family of congruence classes whose union is the integers. Take two such systems, each with distinct squarefree moduli greater than one. Their common moduli below $10^{30}$ with all prime factors at most 32,768 have reciprocal sum greater than $10^{-5}$. In particular, the two sets of moduli must intersect. The shared modulus may occur with two different residues.

This gives the exact maximum of **one** system for the squarefree version of [Filaseta, Kalogirou and Klein’s Question 2](https://arxiv.org/pdf/2610.34541v2#page=14), settling the pair question in [Eriksson, Section 4](https://airr.science/papers/ARR-2026-5F92SJSF3Z9A3VFK/versions/v1/). The theorem concerns two full covering systems. The general prime-power case and the question of covering every integer twice without a partition into two systems are separate.

## Reproduce the proof calculation

From this directory run `sh verify.sh` with Python 3.9 or later and a C++17 compiler named `c++`. The build takes place in a temporary subdirectory. No third-party Python packages or network access are required.

* [prefix.cpp](prefix.cpp) enumerates 950 assignments after symmetry reduction and gives each of them six choices of weights. It computes eight maxima of weighted positive parts and eight single-cylinder maxima for each row.
* [certificate.py](certificate.py) bounds the diagonal of the comparison function, the fourth moment product and the cost of large common moduli. It combines the three estimates separately for each row. All rounding is upward using integers.
* [check.txt](check.txt) records the expected results. The script compares the entire output. The largest of the 950 minimized bounds is 999,726 millionths, strictly below one.

The finite calculation is part of the proof. The argument for arbitrarily large primes, the projection of repeated supports and the reduction to this finite computation are mathematical arguments in the paper.

## Disclosure

At Zachary J. Lewis’s direction, OpenAI Codex selected the problem, developed the argument, searched for prior work, wrote and ran the code, and drafted this preprint. Separate AI passes reviewed the proof and reproduced the finite calculations with different implementations. No independent human review or formal verification is claimed.
