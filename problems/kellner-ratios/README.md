# Uniform bounds for integer ratios of consecutive power sums

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Partial results on Kellner’s Conjecture 2 · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:49:16Z · Original manuscript completed 2026-12-17T15:27:46Z

[Paper (PDF)](kellner-ratios.pdf) · [LaTeX](main.tex) · [Small-prime checks](verify.py) · [Expected results](verify.txt) · [Prior work](sources.md)

Write $S_k(m)=\sum_{j=1}^{m-1}j^k$. For $m\ge4$ an integral ratio $S_k(m+1)/S_k(m)$ is equivalent to $aS_k(m)=m^k$ with a positive integer $a$. The proposed constraints apply even as $a$ varies.

- Every such exponent satisfies $k<m^{11}$. As $m$ increases the upper bound becomes $m^{1+o(1)}$, uniformly in $a$. With at most $h$ distinct prime factors in $a$ the paper gives $k\ll_h m(\log m)^{h+2}$.
- At a fixed $m$, each nonsingular irregular pair $(p,r)$ with $p\mid m$ admits at most one solution $(k,a)$ in the exponent class $k\equiv r\pmod{p-1}$. For example, any fixed multiple of $37$ admits at most one exponent giving an integral ratio.

The proof exploits the fact that every prime in the multiplier divides the base. Matveev’s inequality bounds the exponent. A separate comparison of the power sums at two exponents gives enough $p$-adic precision to force uniqueness within the specified class.

The conjectured nonexistence of an integral ratio for $m\ge4$ is open. In particular, the result permits a single solution of the original Erdős–Moser equation at $a=1$.

## Verification

The main estimates are proved in the manuscript. The optional Python 3.10+ standard-library script checks the stated example at $37$ and all 34 irregular pairs through $500$. It computes the Bernoulli numbers exactly by recurrence. Build twice with TeX Live and Latin Modern.

```sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=kellner-ratios main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=kellner-ratios main.tex
```

Independent mathematical and priority review remains necessary. The paper contains no claim to have solved either equation.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
