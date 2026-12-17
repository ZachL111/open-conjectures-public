# Prime gaps in complementary divisors of signed Giuga numbers

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Computer-assisted analytic bound · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:17:15Z · Original manuscript completed 2026-12-17T17:11:59Z

[Paper (PDF)](giuga-scales.pdf) · [LaTeX](main.tex) · [Integer certificate](verify.py) · [Transcript](verify.txt)

For either sign, the number of squarefree composite integers $n\le x$ satisfying $n/p\equiv\pm1\bmod p$ for all prime divisors $p$, with the same sign throughout, is at most

$$O\left(\sqrt{x}/(\log x)^{1/22}\right).$$

The previous [count by complementary divisors](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/giuga-count) gave exponent $1/250$. The new exponent also works for variable nonzero residue $h$ with the same error term and the same subtraction of distinct prime pairs summing to $h$. The special cases $h=\pm1$ do not require that earlier paper's exceptional-product estimates. This does not improve the much smaller upper bound for actual Agoh–Giuga counterexamples, which must also be Carmichael.

## Argument

Use a pair of divisors near the square root. At log-prime scale $t$, a small early product and a gap on one side force a large early product and a gap on the other side at scale $5t/6$. The exception is controlled by spacing of single reciprocals. Integrating over offsets makes the two different scales comparable. A one-step exponential moment inequality for a random prime set bounds how often the resulting imbalance can occur for an ordinary integer.

## Reproduction

From this directory run the following with Python 3 and TeX Live.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=giuga-scales main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=giuga-scales main.tex
~~~

The script generates a monotone 801-entry vector, then checks every row of the comparison with integer arithmetic. It also tests the elementary tail constants and exponent inequality. Transfer to the arithmetic model and the counting proof are outside the certificate.

## Related work

- [Grau and Sánchez Galán](https://arxiv.org/abs/2612.08266) and [Open Maths](https://hexagonmath.org/2612.00263v1) give square-root bounds. The paper distinguishes conventions for the word Giuga.
- [MIHUKUAKU's Lean project](https://github.com/MIHUKUAKU/weak-giuga-lean/tree/c7bd4690c38a7caed74f2f5e91f8e4165120b945) uses prime-factor exchanges for a logarithmic exponent of $10^{-6}$ for both signs.
- Searches of the web, arXiv and GitHub included signed weak Giuga counts, logarithmic savings, Sondow numbers, arithmetic derivatives and complementary divisors. No matching stronger estimate was located. Coverage of recent and unindexed work is incomplete.

OpenAI Codex developed the argument, manuscript and certificate. Independent expert review and priority checks are outstanding.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
