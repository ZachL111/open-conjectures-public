# Lifting the Erdős–Moser congruences through every prime up to 5000

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Exact local criterion · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:49:16Z · Original manuscript completed 2026-12-17T15:27:46Z

[Paper (PDF)](erdos-moser-lifts.pdf) · [LaTeX](main.tex) · [Lean expansion](lean/MoserLifts.lean) · [Lean lifting](lean/ResidueLifting.lean) · [Finite check](verify.py) · [Results and residue table](verify.txt) · [Prior work](sources.md)

Fix a base $m>1$ coprime to $R=\prod_{p\le5000}p$. For a given $h\ge3$, allow the exponent $k\ge h$ to vary over multiples of $N=\operatorname{lcm}(1,\ldots,5000)$. We study the congruence

$$\sum_{1\le j<m} j^k\equiv m^k\pmod{R^h}.$$

The proposed criterion determines exactly when the congruence is solvable and the single residue class of permissible exponents when it is. **Solvability at $h=14$ guarantees solvability at every higher precision.** There are infinitely many bases for which $h=13$ succeeds and $h=14$ fails. The exponent can change with precision. This leaves the [Erdős–Moser conjecture](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Moser_equation) open.

For a single exact solution satisfying the hypotheses, each odd prime $p\le5000$ and $r=m\bmod p$ must satisfy

$$v_p((p-1)m+r-2p)=v_p(k)+2+\sigma_p(r).$$

Of the 1,547,464 unit residues at primes from 5 through 5000, 669 require the extra digit $\sigma_p(r)=1$. For example, if $5\mid 2m-1$, then $v_5(4m-7)=v_5(k)+3$. This example uses only $20\mid k$ and the local equation at $5$. The full local theorem takes the input hypotheses explicitly and is independent of the companion draft proposing that every nontrivial solution meets them.

## Verification

Use Python 3.10 or later with assertions enabled and standard Lean 4.33.1. Each Lean file imports only Std. Build the paper twice with TeX Live and Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
lean lean/MoserLifts.lean
lean lean/ResidueLifting.lean
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-lifts main.tex
~~~

The Python program computes the entire exception table with integer arithmetic. It independently checks the six exceptional classical shifts by interpolating three complete blocks and compares small cases with direct modular sums. The last columns use the representative where $B_p$ vanishes modulo $p^2$.

The Lean theorems power_expansion and sum_expansion prove the second-order congruence at a multiple $t p^b$ in the single-term and signed finite-sum cases. Here $t$ in the Lean source is the factor left after removing $p^b$ from the exponent parameter used in the paper. The theorem singular proves the exact valuation $b+2$ for the signed sum of weights when the first slope vanishes, the next slope is a unit, $b\ge1$ and the unit power sum vanishes modulo $p^{b+3}$. The source uses an explicit Bézout condition for $6$ and $p$. The checked axiom dependencies were propext, Classical.choice and Quot.sound.

The Lean file ResidueLifting.lean derives the exact local criterion, unique residue class and lifting to all higher precisions from the scaled isometry hypothesis. It checks the finite permutation argument directly. The transfer from the original equation to the scaled isometry, the finite table, the final Chinese remainder step and the power-series proposition are outside the Lean formalization. The AI-assisted preprint awaits independent review of both the proof and its priority.

## Formal scope

The second-order expansion, exceptional valuation step and lifting from a scaled isometry. The derivation of the isometry, residue scan and combination of primes are outside Lean. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
