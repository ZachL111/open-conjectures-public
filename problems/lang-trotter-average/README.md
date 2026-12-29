# The Lang–Trotter average for products of two elliptic curves

[Preprint](lang-trotter-average.pdf) · [LaTeX](main.tex) · [Individual constants](constants.tex) · [Reproduce the checks](verify.sh) · [Transcript](check.txt) · [Prior work](PRIOR-ART.md)

Fix an integer $T$ and count primes $5\le p\le x$ of good reduction for which

$$
a_p(E_1)+a_p(E_2)=T,\qquad a_p(E)=p+1-\#E(\mathbb F_p).
$$

The two short equations $y^2=x^3+ax+b$ are drawn independently and uniformly from $|a|\le A$, $|b|\le B$, excluding singular equations. Each model is counted with its ordinary multiplicity. This preprint proposes unconditional proofs of the three expectations in the final paragraphs of [Chen, Jones and Serban, §2.4, pp. 401–402](https://doi.org/10.1007/s11139-021-00543-3).

| Question | Claim | Location |
| --- | --- | --- |
| What is the average number of such primes? | The proposed mean is asymptotic to $C_T\sqrt{x}/\log x$ when $\min(A,B)\ge x^{1/4+\varepsilon}$ and $AB\ge x^{1+\varepsilon}$. An integral formula handles moving targets. | Theorem 1 |
| How often is the mean representative? | The ratio to the predicted count tends to one in probability when $\min(A,B)\ge x^{1/2+\varepsilon}$ and $AB\ge x^{2+\varepsilon}$. This also holds simultaneously for a small power range of targets. | Theorem 1 and Corollary 7 |
| Do the conjectural constants themselves have the predicted average? | The supremum over $T$ of the absolute error tends to zero in each fixed absolute moment of order at least one as $A,B\to\infty$ independently. This holds on the eligible pairs or with the stated zero convention for all other pairs. | Theorem 8 |

The universal constant is $C_T=16F_G(T)/(3\pi^2)$. Theorem 2 evaluates the density for arbitrary open joint images, including at zero. Section 6 explains a normalization discrepancy in a printed expression using exact counts at levels 9 and 27.

## Relation to earlier work

- [Akbary and Parks](https://arxiv.org/abs/1711.00176) prescribe both traces separately. Here the first trace ranges over an interval of length comparable to $\sqrt p$.
- Proposition 4 applies [David, Koukoulopoulos and Smith, Theorem 4.2](https://arxiv.org/abs/1510.05935). The proof checks its hypotheses when the two discriminants coincide at zero. Lemma 5 projects the distribution of equations onto trace tuples and bounds the squared error before taking the convolution at one or two primes.
- Section 5 builds on [Jones’s constant averages](https://homepages.math.uic.edu/~ncjones/avgconstants.pdf), [his sieve for pairs](https://homepages.math.uic.edu/~ncjones/serreproducts.pdf) and [Lombardo’s index bound](https://arxiv.org/abs/1501.04600). The proof fixes both coefficients on the shorter side and sieves in the two longer intervals. [Hamakiotes, Lee, Mayle and Wang](https://arxiv.org/abs/2603.24915) treat moments for a different constant involving coprimality of two group orders.

## Verification and limits

Run `sh verify.sh` in this directory with Python 3.10 or later. The scripts use the standard library. They check finite matrix counts and lifts at 13 moduli, counts of pairs of equations at one and two primes, a character identity for changes of variables, and the three corrections for index-four images. The small numerical comparison is illustrative only. The infinite estimates require the written proofs.

This AI-assisted preprint has had internal review. The arguments have not been formally verified or independently peer reviewed. Priority remains subject to further checks. These averages allow a given pair to remain exceptional in every box. The [companion paper](../lang-trotter-fixed-pair/) explains the conditional estimates available in that setting.
