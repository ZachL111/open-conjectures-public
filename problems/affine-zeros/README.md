# Affine pair correlation and strongly distinct zeros of L-functions

[Preprint](affine-zeros.pdf) · [LaTeX](main.tex) · [Finite checks](checks.py) · 29 December 2026

**Status** — AI-assisted, unrefereed preprint. The results are conditional. The full Montgomery pair correlation conjecture and the density-one question for distinct automorphic zeros remain outside the conclusions.

## Results for review

Suppose a zero of one function has order two and the other function has a simple zero there. The multiplicities differ, but the locations coincide. This paper asks how often a zero stays a definite distance from *every* zero of the comparison function.

* **Theorem 1** takes a fixed unitary cuspidal automorphic $L$-function $A$ over $\mathbb Q$ and a primitive Dirichlet $L$-function $B$ in a different imaginary twist class. Assume RH for both. For some $c,\eta>0$, every sufficiently high window $[T,T+H]$ with $T^{1-\eta}\le H\le T$ contains at least $cH\log T$ distinct zero ordinates of $A$ at distance greater than $c/\log T$ from the entire zero list of $B$. The direction matters. The proof uses the prime coefficient estimates in Section 2, with references to [Jiang](https://arxiv.org/abs/2507.20653v2).
* **Theorem 2** permits a moving affine comparison $F(t)=V+a(t-Y)$, with $Y,V$ comparable to $T$ and $a_0\le a\le 1+\eta$ for fixed $0<a_0<1$. It assumes RH also for the twist by the conjugate of the target character. For self-comparison of a primitive Dirichlet function, the scaled displacement in the paper must be bounded below by a fixed $\kappa>0$. In particular, under RH for zeta, the estimate holds uniformly for each translation with $2\pi\kappa/\log T\le |\tau|\le T/2$ at $Y=T$. The separated zeros can depend on the translation.
* **Theorem 3** evaluates a smoothed pair statistic with Fourier support in $[-\sigma,\sigma]$ for $H\ge T^\theta$ and $\sigma\max\{a,(1+a)/2\}<\theta$ with fixed margin, for $a_0\le a\le 3/2$. The extra twist assumption can be omitted for $Y=V$. At $H=T$, the support bound is $4/3$ for slope $1/2$ and stays at $1$ for the identity map.

The proof combines two tests. Were nearly every source zero assigned a nearby target, a nonnegative mixed pair sum would approach its smallest possible value at the edge of the support range. A signed sum for pairs of source zeros would then tend to zero. Its independently computed limit is $-1/(2\pi^2)$. Section 5 allows multiple source zeros to use the same target.

## Prior work and scope of the search

[Perelli, p. 107](https://www.rivmat.unipr.it/fulltext/2004-3s/pdf/04.pdf) records Problem 7.2 and the earlier conditional positive proportion of strongly distinct zeros for two Dirichlet functions. [Banks](https://arxiv.org/abs/2612.25738) already treats nonvanishing at automorphic zeros unconditionally, including symmetric powers of Ramanujan's cusp form against zeta. His result allows linear combinations and counts zeros with multiplicity. Theorem 1 considers a single target and seeks a positive fraction of separated locations under RH.

[Banks on shifts](https://arxiv.org/abs/2405.11084) and [Ebadi](https://arxiv.org/abs/2601.15610) consider avoidance of one or two fixed translates. [Chan](https://arxiv.org/abs/math/0305340), [Rodgers](https://arxiv.org/abs/1203.3275) and [Ye](https://arxiv.org/abs/2611.02058) provide context for the correlation formula. The changing slope leads to a uniform count of unequal integers with $\log m$ near $a\log n$.

A [public GitHub manuscript](https://github.com/yifen9/math/blob/96147700ab4528aaca1ee9737a04e8fbc37712dfe9cf9927681adfbc02886ed9/papers/P0022/sections/intro.tex) reports a counterexample to the general Selberg-class conjecture. This paper uses specific automorphic hypotheses. The [Langlands project](https://github.com/constantterm/gln/blob/2e2c0bfdd88e/Challenge.lean) motivated the distinction between the standard functions and the twist in the moving statistic. The proof states each RH assumption explicitly.

Searches of arXiv, public GitHub repositories, Hexagon and indexed literature found no matching theorem combining the indicated degree range, positive proportion of separated locations and uniform moving comparisons. The search cannot guarantee priority.

## Reproduction

Run `sh verify.sh` with Python 3.10 or later and the standard library. The script compares the output with [checks.txt](checks.txt). It checks finite Fourier moments, iteration identities and examples with repeated or shared targets. It does not verify the asymptotic arguments. Run `tectonic main.tex` to compile the manuscript. The published PDF is named `affine-zeros.pdf`.
