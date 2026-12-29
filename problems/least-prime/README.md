# The least prime in a progression and a sharp Fourier inequality

Zachary J. Lewis · 29 December 2026 · Unrefereed, AI-assisted preprint

[Paper](least-prime.pdf) · [LaTeX](main.tex) · [Rational checks](check.py) · [Transcript](verify.txt)

## Result and scope

Assume Dirichlet GRH. Write $P(a,q)$ for the least prime in a reduced residue class and $Y_q=\varphi(q)\log q$. Theorem 1 gives

$$
\limsup_{q\to\infty}\max_{(a,q)=1}\frac{P(a,q)}{Y_q^2}
\le \mathcal C(11/5)^{-2}<0.857629.
$$

For every sufficiently large modulus the proof also gives at least $10^{-6}Y_q$ primes per class by $0.858Y_q^2$. No effective starting modulus is given. Chowla's conjectured exponent $1+\varepsilon$ remains open in this paper.

The arithmetic change is in the estimate for primes above the threshold. Keeping the two signed endpoint errors inside the sieve gives the coefficient $16/5$ in fixed proportional intervals at the square-root boundary. The parameter in the Fourier problem becomes $11/5$. Section 8 treats an additional Frobenius condition with separate hypotheses.

Theorems 4–6 are independent of GRH. They give the sharp value and equality cases under a half-line sign constraint, a strict gap on removing it, compactness of normalized maximizing sequences, and equality of the primal and dual values. For a finite positive parameter the unrestricted optimum is attained, every maximizer has Fourier support unbounded above, and no integrable dual kernel attains the infimum. The exact unrestricted numerical value remains unknown here.

## Comparisons

- [Carneiro, Milinovich, Quesada-Herrera and Ramos](https://arxiv.org/abs/2404.08380) introduce the two extremal problems and prove weak duality in Proposition 8. Their least-prime result uses parameter 3. [Bailleul](https://hexagonmath.org/pdf/2612.05981v1) reports 0.8866 with this parameter. See also [ToukoUrsin](https://github.com/ToukoUrsin/linnik-least-prime) and [IsItSolved](https://isitsolved.com/journal/ff4c5fdff0f9).
- The bilinear estimate and the boundary coefficient go back to [Iwaniec](https://doi.org/10.2969/jmsj/03410095). The proof uses the sieve in [Xi and Zheng](https://arxiv.org/abs/2404.01003), Lemma 4.1.
- [Jinkun He](https://github.com/HJimmyK/research/blob/main/grh-mr-explicit/tex/main.tex) already gives the sharp self-convolution value at $B=2$ and the main multiplier construction there. Section 5 credits the extent of this overlap, including consequences for the sign condition at that parameter. The proof here treats all $B>1$ and classifies equality.
- The [Langlands project](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) and [Sutherland's verification report](https://math.mit.edu/~drew/grh/) are discussed in Section 1. The analytic input is stated explicitly. These external Lean builds were not reproduced for this paper.

The search covered papers, preprints and GitHub, including the numerical constants, both extremal problems, duality, extremizers and the sign constraint. Some GitHub searches were rate limited. No matching proof of the full results was located. Priority and correctness await independent review.

## Reproduction

Run `sh verify.sh` here with Python 3.10 or later and assertions enabled. Only the standard library is needed. It checks the coefficient identities, count inequalities and root brackets with rational bounds, then compares the output with the transcript. The sieve, analytic estimates and extremal arguments require proof review. There is no Lean proof for this paper.

Run `tectonic main.tex` to build `main.pdf`.
