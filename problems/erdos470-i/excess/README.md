# The excess of a primitive weird number and its distinct prime factors

[Preprint](excess.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Transcript](check.txt)

A weird integer $n$ is abundant and has no representation by distinct proper divisors. It is primitive if no proper divisor is weird. Any least example in [Erdős 470(i)](https://www.erdosproblems.com/470) must be primitive.

## A bound that permits arbitrary exponents

Let $E=\sigma(n)-2n$, $L=\log(2n/E)$ and $d=\omega(n)$. This preprint proposes that as $n$ tends to infinity through primitive weird numbers of either parity,

$$
d\log d\le (2+o(1))L,\qquad
\log n\le (1+o(1))\frac{L^2}{\log L}.
$$

In particular, the relative excess satisfies

$$
\frac{E}{n}\le\exp\left[-(1/\sqrt{2}-o(1))\sqrt{\log n\log\log n}\right].
$$

The least prime factor can stay fixed. With $Q$ the largest prime factor, the paper also bounds $E$ by $8d^{16/5}Q^5$ when $d\log d\ge(2+\varepsilon)\log Q$ and $d$ is sufficiently large in terms of $\varepsilon>0$.

## Method and limitations

The proof builds an interval of consecutive subset sums with four disjoint groups of primes. A separate argument gives enough mass in the unused small divisors to extend that interval to the excess if the excess is too large. The methods build on [Regnier](https://github.com/AndrewRegnier/erdos-470/tree/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/pilot), [grp06](https://github.com/grp06/erdos-470/blob/186acdfd54c868f4c3cbc95bb17a0c064a7e538f/index-bound/cut.md) and [earlier work on rough weird numbers](https://github.com/ZachL111/open-conjectures-public/tree/be92404197aa9f863445487692cbc33ea81b1ed9/problems/erdos470-i/rough).

The result does not rule out small positive excesses. An odd integer with $E=2$ would be weird, since its only positive divisor below two is one. Existence remains open.

Run `sh verify.sh` with Python 3.9 or newer to replay exact finite checks of the combinatorial steps. The asymptotic proof is independent of those checks. This is an unrefereed preprint. OpenAI Codex assisted with the derivations, code, internal checking and manuscript. Formal verification, independent human review and full priority checks remain outstanding.
