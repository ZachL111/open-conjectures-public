# Reciprocal squares and primes missing from the Erdős–Moser exponent

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Necessary conditions for the Erdős–Moser equation · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:17:15Z · Original manuscript completed 2026-12-17T17:17:15Z

[Paper (PDF)](erdos-moser-reciprocals.pdf) · [LaTeX](main.tex) · [Sharp bound](lean/Sharp.lean) · [Endpoint](lean/Endpoint.lean) · [Square obstruction](lean/Reciprocal.lean) · [Prior bound](lean/Denominator.lean) · [Axioms](lean.txt) · [Arithmetic checks](verify.py) · [Transcript](verify.txt)

For $1^k+\cdots+(m-1)^k=m^k$ and $k\ge2$, every odd prime $p$ with $p-1\mid k$ must satisfy $m\ge p^2+2p+4$. This rules out the endpoint left by the [denominator paper](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/erdos-moser-denominator/) and also excludes $p^2+p+3$.

For each of the four numbers $m-1,(m+1)/2,2m-1,2m+1$, write $n$ for that number. At least one prime $q\mid n$ is missing from $k$ and satisfies $q\le10n^{1/3}$. In sufficiently large solutions each $n$ has at least two primes missing from $k$. These results do not resolve the Erdős–Moser equation.

## Proof and checks

At the former endpoint $U=p-1$ is squarefree. For every odd $q\mid U$, the unit count gives $U/q\equiv-1-2q\pmod{q^2}$. Combining the squared conditions implies that $\sum_{q\mid U}1/q^2 +4/U-1/U^2$ is an integer. It lies strictly between zero and one for $U\ge12$.

Lean 4.33.1 with Mathlib verifies the bound $m\ge p^2+2p+4$ directly from the power-sum equation and the stated hypotheses on $m,k,p$. The theorem is `Reciprocal.sharp`. The first module is a verbatim copy from the denominator paper. The other three derive the prime-product contradiction, rule out the endpoint from the power sum and exclude the next possible digit. The general reciprocal-square identity, finer residue restrictions, missing-prime bounds and analytic estimates remain written arguments.

Use Python 3.9 or later, Lean 4.33.1 with Mathlib and TeX Live with Latin Modern. Run from this directory.

~~~sh
(cd lean && lake exe cache get >&2 && REPLAY=1 lake env sh verify.sh) | diff -u lean.txt -
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-reciprocals main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-moser-reciprocals main.tex
~~~

Python checks small unit counts, the four shifted expressions, the local square identity for representative parameters, the modulo-nine alternatives and the numerical margins. These are regression tests. No conclusion uses a finite search.

## Sources and limitations

- [Moree, §2](https://arxiv.org/abs/1011.2940) gives Moser's four congruences. [Sondow and MacMillan](https://arxiv.org/abs/1011.2154) supply a supercongruence criterion for the first shift. [Sondow and Tsukerman](https://arxiv.org/abs/1401.0322) study related reciprocal sums and power-sum congruences.
- [Gallot, Moree and Zudilin](https://arxiv.org/abs/0907.1356) give the asymptotic linking the exponent and base. The bound for the product of missing primes, the second missing prime and two extra exponent estimates rely on [Liu, Jiang and Zhang, Theorem 1](https://arxiv.org/abs/2610.10192v3). That recent preprint proves an asymptotic approximation inequality for logarithms of rationals, also treated in [Chudnovsky](https://arxiv.org/abs/2610.28079). The new elementary conclusions use neither paper.
- Literature and arXiv searches combined Erdős–Moser with Bernoulli denominators, reciprocal squares, Wilson quotients, supercongruences, prime divisors, primary pseudoperfect numbers and gcd conditions. GitHub code and commit searches included the phrases “Erdos-Moser” and “reciprocal squares”, and combinations with prime, exponent and denominator. No identical obstruction was located. Different formulations, private work or recent unindexed results could overlap.

OpenAI Codex developed the proof and checks. Independent expert review and priority checks remain outstanding.

## Formal scope

The full bound m ≥ p² + 2p + 4 directly from the equation for positive m and k, p an odd prime and p−1 dividing k. The additional residue conditions, shift bounds and analytic estimates remain on paper. [Lean project and reproduction commands](lean/).

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
