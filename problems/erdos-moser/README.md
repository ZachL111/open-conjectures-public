# Divisibility and denominator digits in the Erdős–Moser equation

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Computer-assisted partial result · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:56:12Z · Original manuscript completed 2026-12-17T11:51:52Z

[Paper (PDF)](erdos-moser.pdf) · [LaTeX](main.tex) · [Prior work and search record](sources.md)

The [Erdős–Moser conjecture](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Moser_equation) asserts that the only solution of $1^k+2^k+\cdots+(m-1)^k=m^k$ in positive integers is $(m,k)=(3,1)$. The conjecture remains open.

The proposed results give two tests for a hypothetical further solution.

- **Theorem 1** uses a finite calculation to force $D=\operatorname{lcm}(1,\ldots,5000)$ to divide $k$ and every prime factor of $m$ to exceed $200{,}000$. The integer $D$ has 2,171 digits. These restrictions refine published divisibility conditions. They give no improvement to the known lower bound for the size of $m$.
- **Theorem 2** gives an analytic refinement of a denominator test in the continued-fraction approach. For every $N\mid k$ let $P/Q$ be the reduced fraction $(k/N)/(2m-3)$. For a prime $p\mid Q$ set $h=v_p(N)$ and $w=v_p(3^{p-1}-1)$. If $p-1\nmid k$ then $v_p(Q)\le w$. Otherwise the known valuation $h+w+1$ is supplemented by a formula for the first $h+1$ base-$p$ digits of the unit part of $Q$. This theorem is independent of the finite calculation.

## Reproduce the checks

Run from this directory under a 64-bit C++17 implementation with assertions enabled. Python 3.10 or later suffices for the supplemental checks. The primary calculation took roughly three and a half minutes on six threads here. The time depends on vectorization, compiler and hardware.

```sh
g++ -std=c++17 -O3 -march=native -fopenmp verify.cpp -o verify
OMP_NUM_THREADS=6 ./verify > actual.txt
diff -u verify.txt actual.txt
python3 -I check_digits.py | diff -u digits.txt -
```

The original verification used GCC 14.2 on x86-64 with the additional compiler option `-mprefer-vector-width=512`. Omitting `-fopenmp` permits a single-threaded build. Build the manuscript twice under TeX Live with Latin Modern.

```sh
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser main.tex
```

## Audit guide

1. [verify.cpp](verify.cpp) checks the [64 starting steps](seed.inc) in order. Each step supplies the prime, prime power, index modulus and candidate cofactors. The code checks primality and verifies the antecedent divisibility using only earlier steps. It then runs 651 prime-power implications in parallel. Their logical ordering is by increasing powers of each prime.
2. To test the primes in the base, the checker computes a floor sum without Bernoulli tables. Its cyclic convolutions use integer transforms modulo two fixed primes and exact reconstruction. Direct modular sums on small inputs check the two implementations against each other.
3. The transform leaves 836 pairs. [helpers.txt](helpers.txt) records the possible prime factor, exponent residue and an auxiliary cofactor for each pair in order. The verifier recomputes every pair, checks all witnesses and rejects extra input. A larger search can regenerate the cofactor column by trying even divisors of $D$ up to 5000 in order.
4. [verify.txt](verify.txt) records the full run. [check_digits.py](check_digits.py) and [digits.txt](digits.txt) give separate small checks on the analytic proof and the decimal size statements. Sampling cannot establish Theorem 2.

The key steps needing independent review are the cancellation in equation (3) of the paper's power-sum argument, the precision retained after dividing by the common factor in the denominator calculation, and the integer transform implementation. The code uses exact arithmetic with bounded products. It is a computational proof component, with no formal verification claim.

[Preprint 89](../erdos-moser-lifts/) studies lifting under the exponent and unit conditions from this paper.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
