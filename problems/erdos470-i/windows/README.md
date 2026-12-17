# Prime pairs for almost-perfect bases

[Preprint](windows.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Transcript](check.txt)

This unrefereed preprint gives a sufficient test for producing primitive weird numbers from an almost-perfect number. [Erdős 470(i)](https://www.erdosproblems.com/470) remains open. No odd almost-perfect number larger than 1 is exhibited.

## How the test works

Set $S=2m-1$. For primes $p=2S-a$ and $q=2S+b$ with $0<a<S$ and $b>0$, set $E=S(1+a-b)+ab$. Count the pairs satisfying

$$
0<E<pq,\qquad 4\max(a,b)E<Sp,\qquad
|ab-(2j+1/2)S|<S/4
$$

for some integer $j$. Call that count $W(m)$. If **also** $\sigma(m)=S$, then each pair gives a primitive weird number $mpq$. The proof shows why no sum of divisors can reach $E$ by comparing residues modulo $2S$.

## Results

- For every $m\ge2$, the test gives $W(m)\ll m/\log m$.
- For every $\varepsilon>0$, all but $O_\varepsilon(X^{0.13+\varepsilon})$ positive integers $t$ with $X\le t^2<2X$ have $W(t^2)\gg_\varepsilon X/\log X$. This counts the full family of square parameters. The exceptional set could contain every odd almost-perfect base.
- If the sum of squared gaps between consecutive primes up to $x$, divided by $x\log x$, has a finite limit, every sufficiently large almost-perfect base $m$ gives $\gg_\varepsilon m^{1-\varepsilon}$ distinct primitive weird extensions. This hypothesis remains conjectural.

The argument extends a construction of [Melfi](https://doi.org/10.1016/j.jnt.2014.07.024) by taking prime offsets much larger than $\sqrt m$. Related intervals appear in [Regnier’s research notes](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/gap217.md). The unconditional exceptional-set estimate uses [Järviniemi’s Theorem 3.2](https://arxiv.org/abs/2212.10965).

## Verification

Run `sh verify.sh` with Python 3.10 or newer. The script encloses real roots using rational comparisons, proves primality by trial division and checks every possible coefficient of $p$ in a payment of the excess. The 70 examples use the even base $2^{36}$. None solves the odd case. The analytic proofs are independent of the program.

OpenAI Codex assisted with mathematical derivations, code, internal checks and manuscript preparation. Formal verification and independent human review remain outstanding. No priority claim is made.
