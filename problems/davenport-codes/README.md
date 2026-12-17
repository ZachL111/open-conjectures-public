# Parity tests and dissociated columns

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Exact plus-minus Davenport constants and a finite classification · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:41:42Z · Original manuscript completed 2026-12-17T17:40:05Z

[Paper (PDF)](davenport-codes.pdf) · [LaTeX](main.tex) · [Lean](lean/ParityBound.lean) · [Lean transcript](lean.txt) · [Verifier](verify.py) · [Verification transcript](verify.txt)

## Results

A sequence in a finite abelian group is dissociated if its subset sums are all distinct. Write $d(G)$ for the largest possible length. The plus-minus weighted Davenport constant is $D_{\pm}(G)=1+d(G)$. Here $C_b$ is the cyclic group of order $b$.

| Group | Proposed maximum length |
|---|---|
| $C_2\oplus C_3^r$ | $r+\max\{t\ge0:3^t\le 2(r+t)+1\}$ |
| $C_2^q\oplus C_3^r$, $1\le q\le r$ | $r+q\log_3(r/q)+O(q)$ uniformly |
| $C_3^r\oplus C_9^s$, $r\ge3s$ | $r+4s$ |
| $C_3^r\oplus C_9$ | $r+3$ for $r<3$, then $r+4$ |
| $C_9^s$, $s\le31$ | $3s$ by rounding the classical theta bound |

The answer for one binary factor also gives the longest sequence in $C_3^r$ with no nonempty **even** signed zero-sum. The ordinary subset-sum upper bound is strict for the mixed group exactly when $r\ge4$. At ranks 2 and 3 the bound is attained, so the small-rank qualification matters.

For $C_3^3\oplus C_9$, all seven-column extremizers are equivalent up to signs, order and group automorphisms. This classification uses a finite calculation. The seven columns themselves and the upper bound give $D_{\pm}(C_3^3\oplus C_9)=8$ without relying on the classification.

## Connection to the nine-cycle

A subgroup of the length-$m$ word space is an independent code in the strong power of the nine-cycle exactly when the coordinate generators have dissociated images in the quotient. Write the quotient as $C_3^r\oplus C_9^s$. For $r\ge 2s$ the proposed bound implies that every such code has size at most $81^{m/3}$. For $r\ge3s$ the exact maximum length for a fixed quotient follows too. The case of unbounded pure $C_9$-power quotients and the general capacity question remain open.

## Proof and scope of verification

1. On each fiber of the ternary map, distinct words must differ in positions whose binary labels have nonzero sum. A product of binary tests therefore gives an identity matrix. Functions involving at most $q$ coordinates bound its rank. With one binary factor a ternary simplex code attains the bound.
2. Over the field with three elements each signed column contributes a squared difference in the group algebra. This bounds the length by $r+4s$. A direct sum of seven-column examples and single-coordinate sequences attains it when $r\ge3s$.
3. At equality with $s=1$ the columns generate the group. Their reduction modulo three has a kernel of dimension three. The verifier checks all $3^{10}$ choices of the free coefficients on the 13 projective forms, each with 27 linear adjustments. It finds 3,744 possibilities supported on seven forms, all in one orbit under the 11,232 invertible changes of three variables. The paper proves that equivalence of this data suffices for equivalence of the sequences.

[ParityBound.lean](lean/ParityBound.lean) checks the general implication from binary separation to $3^m\le 3^r(2m+1)^q$ and the seven-column signed relation test. The axioms reported are standard. The stronger binomial sum estimate, algebra argument, projective classification, and transfer to graphs remain in the written proof.

## Context and priority

- [Marchan, Ordaz and Schmid, §6](https://arxiv.org/abs/1308.3316) single out $C_3^3\oplus C_9$, ask for families beyond elementary 3-groups with an unbounded gap below the subset-sum bound, and discuss examples strictly between the cyclic and counting bounds. Taking $r=4s$ gives lengths $8s$ strictly between $7s$ and $\lfloor6s\log_2 3\rfloor$, with both gaps unbounded.
- [Perez-Lavin's 2021 dissertation abstract](https://uknowledge.uky.edu/math_etds/79/) discusses the even constant and asks whether the elementary bound stays unattained as the rank grows. Our all-rank formula resolves the eventual comparison for $r$ copies of $C_3$ and one $C_2$. The abstract's notation is ambiguous and its small-rank wording needs care. The full text was inaccessible during the search, so overlap with the dissertation remains an open review item.
- The proof builds on [Olson's group algebra method](https://doi.org/10.1016/0022-314X(69)90021-3). The [seven-cycle notes by Casey-allard](https://github.com/Casey-allard/shannon/blob/006ed6b350f1ce90826d5f814b3eb83e03a5e6f0/research/socratic_step19_blackboard/blackboard/L1_linear_state.md) describe the connection with linear codes and [Lovász's bound](https://doi.org/10.1109/TIT.1979.1055985) for prime cycles. [Bohman, Holzman and Natarajan](https://doi.org/10.37236/2598) give the nine-cycle capacity conjecture.

The 17 December search covered web results, arXiv and GitHub files and commits. Terms included plus-minus weighted Davenport constant, even signed sums, dissociated sets, mixed groups of exponent nine, simplex codes, odd weights, linear Shannon capacity, Marchan, Schmid and Perez-Lavin. No priority claim is made. The search was incomplete and related literature uses several conventions for the same lengths.

## Reproduction

Use Python 3.10 or later, pdfLaTeX and Lean 4.33.1 with Mathlib revision `0df444a360eaa60ab8c11dca51a86af692955474`. From this directory run the checks and build the paper with the following commands.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=davenport-codes main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=davenport-codes main.tex
cd lean
lake exe cache get
lake env sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

OpenAI Codex developed the preprint and verification code. External mathematical review is outstanding.

## Formal scope

Lean proves the binary syndrome bound with factor (2m + 1)ᵠ and dissociation of the seven columns. The group algebra, sharper dimension estimate and orbit classification are outside Lean. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
