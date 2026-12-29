# Recovering elliptic L-functions from short prime products

[Preprint](prime-windows.pdf) · [LaTeX](main.tex) · [Checks](check.py) · [Recorded output](check.txt) · 29 December 2026

**AI-assisted, unrefereed preprint.** The reconstruction and isogeny criteria are proposed without an assumption on the zeros. The pointwise prediction for the original Birch and Swinnerton-Dyer product remains unresolved here.

## What can be recovered

Choose any $x_n$ in $[n^A,(n+1)^A]$. At each location take the logarithm of the product of $\#E(\mathbb F_p)/p$ over good primes in $(x_n,x_n\exp(x_n^{-\alpha})]$, then multiply by $x_n^\alpha\log x_n$. For example, when $A=2$ and $\alpha=1/5$ the interval length is asymptotic to $x_n^{4/5}$.

Theorem 9 treats $0<\alpha<\min(1/2,1/(2A))$. With the locations known, the infinite sequence determines the local factors even if the **scaled** data have additive errors of bounded mean square with weights $A\log(1+1/n)$ and normalization by the total weight. For two nonisogenous curves the mean squared difference of the exact scaled data tends to infinity. The recovery uses meromorphic continuation and limiting averages. It gives no finite stopping rule or finite-data stability guarantee.

The proof first recovers the poles in a strip by a Laplace transform. A forward difference specifies how to subtract the recovered terms at the actual sample points. Repeating this operation reaches the critical line. Errors may leave persistent Fourier coefficients there. A threshold in the Landau sum makes their total contribution negligible.

Theorems 1 and 2 handle refitting at every sample length and testing isogeny with one fixed ratio of cutoffs. The final theorem gives an expansion for a quotient of nearby products under elliptic RH. Its weight vanishes at the endpoint. For the original product the remaining analytic estimate is pointwise control of the unsmoothed prime-power sum.

## Prior work checked

* [Preprint 195](../bsd-sampling/) varies a vertical shift in its zero-location criterion. Here the vertical parameter stays at the center, the sample in each cell is arbitrary, and the data can be short-window differences alone.
* [Sheth](https://arxiv.org/abs/2312.05236), [twinheterodox](https://hexagonmath.org/2612.04721v1), [Kistner](https://github.com/KyleJKistner/ecpoints/blob/f25430b7217795d4ab9957aba62367c6c3343fd1/papers/twists/product.tex) and [a working note on local means](https://github.com/1337isnot1337/bsd-further/blob/320679dba9852a7791e9bf854816601d271c49a7/strong-bsd/notes/torsor-duality.md) cover exceptional sets, local expansions, frequency estimates and related recovery questions. The crossing paper already recovers traces from selected bands under elliptic RH.
* [Akbari Esfahani](https://github.com/aakbarie/SPTB-RiemannHypothesis/blob/00e3b7aba661a5adcddcc4219e66f662409c1540/paper_spectral/Paper-III-v6.tex) uses finite translations to isolate exponential terms. [Holtz](https://arxiv.org/abs/2612.03144v1), [Park](https://arxiv.org/abs/2612.25953v1) and [Liu](https://hexagonmath.org/pdf/2612.02665v1) give precedents for sparse sampling and spectral information. The short-window argument here combines repeated subtraction with an error estimate at the critical line.

The search covered journal sources, arXiv, Hexagon and public GitHub material. The proposed results remain subject to independent review and priority checks.

## Reproduction

Run `sh verify.sh` with Python 3.10 or later and the standard library. The finite examples cover point counts, prime powers, endpoint identities, a frequency killed by doubling, the tent transform, a moving cutoff and a synthetic threshold test. The spectral fit has a 20 percent diagnostic tolerance. The checks cannot certify asymptotics or the behavior of actual zeros. Build with `tectonic main.tex`.
