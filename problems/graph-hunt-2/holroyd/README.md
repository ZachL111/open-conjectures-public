# Sharp hitting windows in reversible Markov chains

**Candidate theorem, 2026-12-15.** [Paper](holroyd.pdf) · [Source](main.tex) · [Derivation and failed approaches](derivation.md) · [Tests](check.py) · [Output](check.txt)

Take the supremum of the probability that the first hit of a specified state occurs in $[t,t+w-1]$ on an irreducible reversible chain with $n$ states. Assume $n\to\infty$ and $t/n\to\infty$.

| Width | Candidate sharp equivalent |
|---|---|
| One step | $\sqrt{n/\pi}/t$ |
| Any $w\ge2$ | $2\Phi(w\sqrt n/(2t))-1$ |

Here $\Phi$ is the standard normal distribution function. In Holroyd’s window $[t,t+n]$, the maximum ratio of the probability to $n/t$ over $t>n$ is asymptotic to $\sqrt{n/(2\pi)}$. Theorem 3 also gives an exact finite formula when the killed matrix has nonnegative spectrum. Corollary 8 gives the continuous-time consequence for arbitrary rates.

## Prior work and status, 2026-12-15

* [Norris, Peres and Zhai, preprint](https://arxiv.org/abs/1408.0822v1) give the sharp order of the single-time bound in Theorem 1.3. Their Remark 3.4 records the equal-parameter maximizer for a single geometric sum atom. Their §4 supplies the loop-erasure method. [Conjecture 7.2](https://arxiv.org/pdf/1408.0822#page=21) is Holroyd's interval question, disproved by [Chiclana, Appendix B](https://arxiv.org/pdf/2605.17513#page=19). We make no claim for the earlier counterexample or the order of the reversible correction.
* [Miclo](https://www.numdam.org/item/PS_2010__14__117_0/) supplies the spectral waiting-time background. After deriving the equal-parameter mixture I located it in [Yu, Theorem 5 proof](https://arxiv.org/pdf/0909.4570#page=10). That identity is prior work. Here it permits one optimizer for the entire window.
* The proposed contributions are the exact window optimization, the two endpoint estimates for the Fourier integral, the comparison when the alternating contribution survives, and the sharp leading constants. Pre- and post-derivation searches included the question names, point and window probabilities, first hitting times on finite chains, phase-type distributions, Erlang and negative binomial extremizers, spectral representations, parity effects, and recent preprints. No matching earlier window result surfaced. Priority and independent review are pending.

## Checks

~~~sh
python3 -B check.py | diff -u check.txt -
~~~

Uses Python 3.9 or later. Exact checks cover 13,680 phase and radial comparisons, 4,032 window derivative identities and 6,070 killed-matrix and path expansions. The final convergence examples use floating point. None of the estimates in the proof is inferred from this data. Next seek independent review of the Fourier argument in §§4–6 and investigate sharp constants outside the reversible class.
