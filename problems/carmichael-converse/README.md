# A converse for Pomerance’s counting conjecture

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Necessary condition and conditional converse · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:41:42Z · Original manuscript completed 2026-12-17T17:36:51Z

[Paper (PDF)](carmichael-converse.pdf) · [LaTeX](main.tex) · [Finite checks](verify.py) · [Transcript](verify.txt)

If the conjectured count of Carmichael numbers holds, then for every large smoothness cutoff there is a scale with many primes whose predecessors are smooth after removal of one common factor. Its logarithm is negligible even relative to the logarithmic loss in the expected count. The paper states the quantifiers and the allowed scale explicitly.

The necessity argument keeps a reciprocal modulus weight at a stopping divisor. A second weighted estimate discards primes with an expensive rough part. The reverse implication assumes the generalized Riemann hypothesis for Dirichlet L-functions and adapts [Granville's construction with Claude](https://arxiv.org/abs/2612.25606). The classical counting upper bound belongs to [Pomerance](https://math.dartmouth.edu/~carlp/PDF/paper32.pdf). The criterion allows a common multiplier and an adjustable prime scale. It leaves the two density assertions open.

## Checks and related work

Run `python3 -I verify.py | diff -u verify.txt -` with assertions enabled. The script tests the stopping rule on all 43 Carmichael numbers below one million, groups primes by their rough parts and compares exact subset counts with group convolution. It does not check the asymptotic argument.

Searches covered arXiv, the open web and GitHub code and commits for Pomerance, Granville, smooth shifted primes, Carmichael numbers and converse results. The proposed necessity direction was not located in those searches. OpenAI Codex developed the paper and code. Mathematical review and priority checks remain open.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
