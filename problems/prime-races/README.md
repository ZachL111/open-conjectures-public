# Positive lower density in the Shanks–Rényi prime number race

Zachary J. Lewis · 29 December 2026 · Unrefereed, AI-assisted preprint

[Paper](prime-races.pdf) · [LaTeX](main.tex) · [Verifier](check.py) · [Signed witnesses](points.txt) · [Transcript](verify.txt)

## Result and scope

Assume GRH for the nonprincipal Dirichlet characters of the prime modulus in question. Theorem 1 gives positive lower natural density for the following orderings of ordinary prime counts, with every adjacent gap greater than a positive multiple of $\sqrt{x}/\log x$.

| Moduli | Certified coverage |
| --- | --- |
| Every prime from 5 through 97 | All 4,313,184 ordered triples |
| 7, 11, 13 and 17 | All 60,960 ordered quadruples |
| 5 | 21 of the 24 full orders |

The proof uses the explicit formula at both positive and negative logarithmic times, followed by recurrence. Theorem 1 imposes no independence condition on zero ordinates.

The remaining orders modulo five are **1423, 1432 and 4132**, listed from most primes to fewest. Theorem 2 gives a sufficient condition on one quadratic zero. Theorem 6 shows that failure would force every quadratic ordinate in $[6.648453,6.648454]$ to be an integer combination of other distinct positive ordinates up to $10^{40}$ with coefficients of size at most $10^{157}$. The numerical checks do not rule out these relations. The last three orders under GRH alone and the general Shanks–Rényi conjecture remain unresolved here.

## Comparisons

- Kaczorowski's [1993 paper](https://www.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1993.Kaczorowski.pdf) supplies the recurrence method. His [1995 table](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1995.Kaczorowski.pdf) covers all 24 orders for von Mangoldt weights. Prime squares affect the passage to ordinary counts. That table with the correction and his [1996 paper](https://personal.math.ubc.ca/~gerg/teaching/592-Fall2018/papers/1996.Kaczorowski.pdf) already give several of the 21 orders. Section 1 identifies the overlap.
- [Ford and Konyagin](https://ford126.web.illinois.edu/wwwpapers/racefk.pdf) discuss the two counting functions. [Martin and Ng](https://arxiv.org/abs/1710.00088) use independence from a rational span. The criterion here permits certain relations involving multiples of the selected ordinate.
- The [Langlands project](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451) and [Dirichlet GRH report](https://math.mit.edu/~drew/grh/) motivate the precise analytic assumption. Their formal builds were not independently rerun for this work.

The comparison covered papers, preprints, the [annotated bibliography](https://arxiv.org/abs/2309.08729) and GitHub work on [weighted races](https://github.com/raghavs1729/weighted-prime-races), [integrated errors](https://github.com/leecrossley/integrated-prime-errors-mod-11) and [two-way races](https://github.com/sugish/prime-race-23-83). No match for the combined lists under the same assumptions or the bounded relation obstruction was located. Search coverage is incomplete and priority requires independent review.

## Reproduction

With Python 3.10 or later and assertions enabled, run the following here.

```sh
python3 -m pip install python-flint==0.9.0
sh verify.sh
```

The verifier uses Arb balls at 105 bits. It sieves to 133,874,639, checks 3,125 signed entries and their coverage, verifies the Hardy function signs and phase inequalities and tests the numerical estimates in Section 6. The output must match the transcript. The recurrence argument and the analytic tail estimates require proof review. There is no Lean proof for this paper.

Run `tectonic main.tex` to build `main.pdf`.
