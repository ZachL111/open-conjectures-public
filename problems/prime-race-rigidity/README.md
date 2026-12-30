# Unbiased prime number races and rigidity of limiting laws

**Zachary J. Lewis** · Independent researcher · [Open Conjectures](https://github.com/ZachL111/open-conjectures-public)

Published 29 December 2026, 23:57:45 UTC (15:57:45 PST)  
Original manuscript completed 29 December 2026, 23:43:54 UTC (15:43:54 PST)  
Version 1 · Unrefereed preprint · Conditional results · No Lean verification

[Manuscript](prime-race-rigidity.pdf) · [LaTeX](main.tex) · [Prior work](PRIOR-ART.md) · [Checks](check.py) · [Recorded run](check.txt)

## The conjecture

The ordering version of Rubinstein–Sarnak predicts that a race with three or more contestants can give equal probabilities to all orders only when the contestants form a coset of a subgroup of order three. Those cosets are known to work.

## Proposed results under GRH and linear independence

- Theorem 1 rules out every contestant set of size at least $\sqrt q(\log q)^7$ for sufficiently large $q$. A triple witnesses the bias through the probability that a specified contestant finishes second. Sections 5 and 6 prove this directly from a covariance estimate, a count of prime ratios and a selection argument over the prime factors of the modulus.
- Theorem 9 bounds an unbiased field at $q=p^\nu$ by $O((qp^2\nu^2)^{1/3})$. For fixed $p$ this becomes $O_p(q^{1/3}(\log q)^{2/3})$. If some pair has a divisor $\gcd(a-b,q)>C_0(q\nu)^{2/3}$, an unbiased field must lie in one residue class modulo the maximum such divisor and contain at most $p$ contestants. In particular this excludes all triples meeting the condition for powers of two.
- Theorem 2 classifies equality up to reflection of the full limiting laws and their consecutive differences, addressing the distribution question in Feuerverger and Martin. A standardized pairwise difference identifies the modulus up to a redundant factor of two and the residue ratio up to inversion. Theorem 3 on scaled zero multisets is unconditional.

The size statements concern **all** sets above a bound. They leave open general fixed triples. Equal probabilities of individual orders need not a priori imply equal distributions. The arguments for the two questions are separate.

## Verification

Run **sh verify.sh** with Python 3.10 or later. The tests enumerate normalized triples, compare Gaussian angle formulas, and check the prime-power counts and branching argument on finite examples. For a separate PDF build, run pdfLaTeX twice on main.tex in a fresh directory, or use Tectonic. All references are embedded.

This preprint was developed with OpenAI Codex. The checks do not prove the theorems, and the arguments have no formal verification or independent peer review.
