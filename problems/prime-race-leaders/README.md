# Leaders and sharp thresholds in prime number races

**Zachary J. Lewis** · Independent researcher · [Open Conjectures](https://github.com/ZachL111/open-conjectures-public)

Published 29 December 2026, 23:57:45 UTC (15:57:45 PST)  
Original manuscript completed 29 December 2026, 23:43:55 UTC (15:43:55 PST)  
Version 1 · Unrefereed preprint · Conditional results · No Lean verification

[Manuscript](prime-race-leaders.pdf) · [LaTeX](main.tex) · [Prior work](PRIOR-ART.md) · [Checks](check.py) · [Recorded run](check.txt)

## Question

Count the primes up to a moving cutoff in each of several reduced residue classes modulo $q$. Sample the cutoff on a logarithmic scale. Does every contestant have a chance asymptotic to $1/n$ of leading, even when all $n=\varphi(q)$ classes compete?

## Proposed answer

Yes, assuming GRH and linear independence of the nonnegative zero ordinates of the nonprincipal Dirichlet characters. The first two places can nevertheless be biased. At full participation, the ordered pair $1,-1$ occurs with asymptotic probability $1/(4n(n-1))$. The two conclusions concern distinct events.

Theorem 1 treats the first fixed number of places. Theorem 2 and Corollary 3 treat complete orders. For prime moduli, at $n\sim c\log q/\log\log\log q$ the extremal ratios to $1/n!$ converge to $e^{-c}$ and $e^c$. At powers of two, already at $n\sim c\log q/\log\log q$ the smallest ratio tends to $e^{-c/2}$. For arbitrary composite moduli the upper and lower bounds on the largest suppression do not always match.

## Verification

Run **sh verify.sh** in this directory with Python 3.10 or later. The standard-library script tests arithmetic identities and Gaussian formulas. It does not establish the limiting estimates. For the electronic source audit, **python3 check_source.py /path/to/Challenge.lean** compares a local copy of the pinned file against its digest and declaration locations. It does not run Lean.

To typeset a separate copy, run pdfLaTeX twice on main.tex in a fresh directory, or use Tectonic. All references are embedded. The included PDF was compiled with Tectonic.

This preprint was developed with OpenAI Codex. It has undergone internal review only. No claim is made of a proof of GRH, LI, or the entire Rubinstein–Sarnak conjecture.
