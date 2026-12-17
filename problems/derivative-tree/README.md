# Infinite chains for the arithmetic derivative

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed resolution of Ufnarovski–Åhlander 8 · Unrefereed preprint · Version 1**  
Published 2026-12-17T18:27:12Z · Original manuscript completed 2026-12-17T18:27:09Z

[Paper (PDF)](derivative-tree.pdf) · [LaTeX](main.tex) · [Lean](lean/Pruning.lean) · [Finite checks](verify.py) · [Transcript](verify.txt)

[Conjecture 8 of Ufnarovski and Åhlander](https://cs.uwaterloo.ca/journals/JIS/VOL6/Ufnarovski/ufnarovski.pdf) asks for an infinite chain of distinct positive integers starting at one, each the ordinary arithmetic derivative of the next. The proposed proof gives strictly increasing chains with three distinct prime factors at every step after the initial prime. It also gives lower natural density at least one quarter for starting integers that admit infinitely many successive integrations.

The argument depends on Theorem 1 in [An exceptional set for a ternary quadratic form over primes](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/ternary-exceptional-set/). That analytic input requires independent review. The weight in this paper controls all later generations at once because each product has a unique parent. A qualitative density-one statement for eligible target integers could miss every prime.

## Checks and related work

Run `python3 -I verify.py | diff -u verify.txt -`. The checks cover the residue table, finite derivative edges and all initial deletion sets in a small tree. The proof gives no numerical threshold for a viable first prime.

Searches included the original authors, arithmetic derivative, antiderivatives, backward orbits, infinite chains and prime triples on the open web, arXiv and in GitHub code and commits. The ordinary derivative differs from a partial derivative at one prime. The search found no prior resolution of this chain problem in those searches. OpenAI Codex developed the argument and checks. Mathematical review and priority checks remain open.

## Formal scope

Pruning with pairwise disjoint sets of children, the common-stage argument and construction of a strictly increasing infinite inverse chain under explicit weight and seed hypotheses. Prime estimates and the arithmetic application are on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
