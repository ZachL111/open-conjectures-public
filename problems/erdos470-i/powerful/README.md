# Odd powerful numbers with two odd primes in the divisor sum

[Preprint](powerful.pdf) · [LaTeX](main.tex) · [Reproduce the checks](verify.sh) · [Transcript](check.txt)

Suppose $n$ is odd and every prime dividing $n$ occurs to exponent at least two. Suppose also that $\sigma(n)$ has at most two **distinct odd** prime divisors, with any power of two allowed.

Under those hypotheses $\sigma(n)\ge 2n$ holds exactly when $3$ and $7$ both occur in $n$ to exponent three and $25$ divides $n$. The nondeficient case occurs at $231525=3^3\cdot5^2\cdot7^3$, whose divisor sum is $496000=2^7\cdot5^3\cdot31$.

Every number in that case is a multiple of $b=3^2\cdot5^2\cdot7^2$. The excess of $b$ has the representation

$$
\sigma(b)-2b=921=3+9+25+45+49+63+75+105+147+175+225.
$$

The complementary proper divisors sum to $b$. Scaling by $n/b$ gives a representation of $n$, so **no integer meeting the two hypotheses is weird**. In particular an odd square whose divisor sum has at most two distinct prime factors is deficient.

## Proof and checks

The proof first bounds a product over odd primes whose geometric sums of some odd prime length share two allowed primes. It uses the [weighted height estimate](../single/) and logarithmic forms. It then treats the exponents one below a power of two separately. The two-stage logarithmic argument builds on [Yamada](https://doi.org/10.5486/PMD.2018.7992) and [Regnier](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/uniform_smooth_sigma.md).

Run `sh verify.sh` on a machine with Python 3.9 or later. The [program](check.py) uses only the standard library. Allow several minutes for the full replay. The checks are part of the proof.

* Each of 3,758 possible triples is tested at three precisions. The certificate checks a determinant of absolute value one and exact Gram determinant inequalities. The basis search itself requires no trust.
* The comparison of two mixed values starts with 306,778,532 length pairs before modular tests. The program checks the surviving supports by integer gcds. Probable-prime tests are used only to discard impossible candidates.
* The final checks enumerate the small exceptional bases and verify the representation above.

The [Lean statement in the companion paper](../single/lean/) checks the weighted height lemma from the cited cyclic input. The remaining arguments here are written proofs and exact computations.

This AI-assisted preprint has had internal checks. External peer review and any claim of priority remain outstanding. [Erdős 470(i)](https://www.erdosproblems.com/470) remains open.
