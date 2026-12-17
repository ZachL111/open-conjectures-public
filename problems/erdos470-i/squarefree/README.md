# Squarefree odd weird numbers need at least eleven prime factors

Zachary J. Lewis · Independent researcher · December 2026

[Preprint](squarefree.pdf) · [LaTeX source](main.tex) · [Verification log](verify.txt) · [Additional check](audit16.txt)

The candidate theorem gives at least eleven prime factors in the odd squarefree case of Erdős 470(i), and at least seventeen when three is absent. Neither the magnitude nor the excess is bounded. The unrestricted existence question remains open.

## Reproduction

Run the following commands in this directory with Python 3.10 or newer and a C++17 compiler supporting unsigned 128-bit integers.

```sh
sh verify.sh
python3 -B audit16.py
```

The first command compiles the terminal test in a temporary directory. The second command repeats the last-pair check for the range coprime to three, testing all integers in each range. It reuses the Python prefix enumeration. No third-party Python packages are required.

| File | Scope |
| --- | --- |
| [check.py](check.py) | Starting intervals, bounded deficiencies, possible excesses, single-prime completions and final-pair input |
| [pairs.cpp](pairs.cpp) | Simultaneous last-pair congruence and ordering test |
| [cluster.py](cluster.py) | Squarefree replay of the 220,361 offset triples for 815634435 |
| [audit16.py](audit16.py) | Additional terminal calculation covering 377,298,248 integers |

The argument uses Lemmas 2 and 3 of [Odd weird multiples of 815634435 require five more primes](../structure/cluster/cluster.pdf). The programs check the finite calculations. The analytic steps require mathematical review.

Compile the paper twice with pdfLaTeX or once with Tectonic. This AI-assisted preprint has had no independent human peer review or formal proof verification. References and the scope of the earlier results are recorded in the paper.
