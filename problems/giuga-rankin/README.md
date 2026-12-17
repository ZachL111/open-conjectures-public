# Counting counterexamples to the Giuga primality test

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Refined upper bound for the Giuga primality test · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:41:42Z · Original manuscript completed 2026-12-17T17:38:06Z

[Paper (PDF)](giuga-rankin.pdf) · [LaTeX](main.tex) · [Finite checks](verify.py) · [Transcript](verify.txt)

Put $L=\log x$, $v=\log L$, $w=\log v$ and $D=\exp(Lw/v)$. The proposed bound on the number of counterexamples up to $x$ is

$$
\sqrt{x}\exp\left(-\frac{L}{2v}\left(\xi+O(w^2/v)\right)\right),
\qquad \int_0^\xi \frac{e^t-1}t\,dt=v .
$$

The same estimate holds for the union of the tests with exponents $hj(n-1)$ at a common $h\le x^A$ and all $j\le D^C$, for fixed nonnegative $A,C$. This refines the precision of the upper bound for residue $-1$. It does not exclude a counterexample.

## Method and attribution

[Grau and Sánchez Galán](https://arxiv.org/abs/2612.08266) give the divisor construction and the partition into witness primes. We keep the number of blocks during summation and record the final prime segment of the recovery divisor. The leading terms of the expansion already occur in [Pomerance’s bound on Carmichael numbers](https://math.dartmouth.edu/~carlp/PDF/paper32.pdf). The weak congruence treated in [paper 119](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/giuga-scales) lacks the reduced exponent condition needed here.

Run `python3 -I verify.py | diff -u verify.txt -` with assertions enabled. It checks the finite partition identity and reduced exponent arithmetic, then recovers five Giuga numbers at admissible multipliers. The large-scale estimates are written proofs.

Searches covered the web, arXiv and GitHub code and commits for Giuga, Agoh, Grau, Rankin, Carmichael numbers and iterated logarithms. No matching refined family estimate was found in that search. OpenAI Codex developed the proof and tests. Independent review and priority assessment remain open.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
