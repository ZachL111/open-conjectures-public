# Sharp bounds for winding currents on bidirectional Markov rings

Zachary J. Lewis · Independent researcher · 31 December 2026 · Unrefereed candidate proof

[Manuscript](winding-skewness.pdf) · [LaTeX](main.tex) · [Third cumulant](verify.py) · [Fourth cumulant](verify_kurtosis.py) · [Ten-state example](witness.py) · [Affinity calculations](affinity.py)

Published `2027-01-01T00:47:07Z` (`2026-12-31T16:47:07-08:00`). Original manuscript completed `2027-01-01T00:38:51Z`. Run [verify.sh](verify.sh) with `sh verify.sh` to reproduce the [recorded checks](check.txt). Compiling [main.tex](main.tex) produces `main.pdf`.

## Question and result

Count net crossings of one marked bond in a continuous-time nearest-neighbor Markov ring. Let `C_j` denote the long-time cumulant of order `j` per unit time. The quantity studied is the ratio `S = C_3 / C_1`. Its value is unchanged on reversing the counting orientation.

[Ptaszyński, Physical Review E 106, 024119 (2022)](https://arxiv.org/pdf/2204.08421v4) proposed the universal interval in Eq. (21). Section III E 2 reports numerical checks on bidirectional rings of up to six states. The manuscript gives an analytic argument for every finite size and in particular identifies the sharp lower limit at fixed size.

$$
\inf \mathcal S=-\frac{N^2-8N+8}{16(N-1)^2}.
$$

Here the infimum ranges over all positive rates with nonzero cycle affinity. For three states or more the infimum requires diverging absolute affinity. A negative ratio excludes rings of at most six states. Values below $-1/576$ also exclude seven states. The result assumes time-independent rates, a single cycle, and the net current convention. At two states the channels must be distinguished. At equilibrium the ratio is undefined and the continuous extension is stated separately.

**A sharp threshold for driving.** Write $A=\log\prod_i(p_i/q_i)$ for the dimensionless affinity. A negative $C_3/C_1$ is possible at prescribed nonzero affinity for some finite ring if and only if $|A|>2\pi$. For a fixed size $N\ge3$, the minimum stays at $1/N^2$ until $|A|=2N\operatorname{arcosh}(\sec(\pi/N))$. After this it decreases strictly. The threshold for negativity at a given size is higher. For instance, the numerical crossing occurs at about 9.786 for ten states.

**Other ratios.** Write $K=C_4/C_2$. The proposed proof covers Ptaszyński's Eqs. (21), (22), (24) and (25), giving sharp bounds for $S$, $K$, their sum and their product. Theorem 10 also establishes the sharp upper bound on $S-K$ from Eq. (78). In arXiv v4, Eq. (23) prints $K-S$ with the interval for $S-K$. Forward rates $(2,10,10)$ and reverse rates $(1,1,1)$ give $K-S<-0.24$ exactly. This example addresses the printed sign. The sharp lower bound for $S-K$ in bidirectional rings remains outside this result.

The proof allows a larger class of polynomials than is needed to bound physical generators. A minimizing polynomial at finite nonzero affinity can have at most one open gap among its real spectral bands. At a stationary open gap, shifting the counting field changes the ratio by a third central power sum. An integral over that gap determines its sign. The remaining zero- and infinite-affinity boundaries can be optimized separately.

## Related results and priority screen

- Ptaszyński's Eq. (76) gives the same finite-size expression on the proposed extremal family of **unidirectional** rings. The [trureturing record for issue 22468](https://www.trureturing.org/research/ptaszynski-2022-unicyclic-skewness-minimum/) reports a proof for arbitrary positive forward rates on that face. This paper treats that part as prior work and supplies a short alternative argument. The step requiring justification for bidirectional rings is the exclusion of an improvement at finite affinity.
- The [trureturing summary of one-way results](https://github.com/the-omega-institute/trureturing/issues/29339) includes a stronger family of linear combinations on the unidirectional boundary. [PROMETHEUS](https://github.com/ArtificialZeng/PROMETHEUS/blob/main/categories/partial-results/README.md) records results allowing irreversible bonds. The paper credits the prior one-way inequalities. The proposed contribution extends the specified bounds to positive rates in both directions and determines the fixed-affinity minimum of the third cumulant ratio.
- [Wampler and Barato](https://arxiv.org/abs/2110.14540) study the timing of entropy thresholds. Recent related work includes [Petkov's three-state paper](https://hexagonmath.org/pdf/2611.00566v1), [Gupta's entropy-passage bounds](https://www.alphaxiv.org/abs/2612.entropy-passage-skewness-kurtosis-markov-rings), and [Yioráen II](https://doi.org/10.5281/zenodo.25540628) with its [supplement](https://doi.org/10.5281/zenodo.25575564). The last two research programs use independent variations of critical values. The tangent in the manuscript is the one on page 7 of Yioráen II rescaled by a factor of one half. At fixed normalized variance, minimizing the winding ratio amounts to maximizing the third passage cumulant. The sign argument under an affinity shift is needed to optimize over the drive. Section 6 also uses the inverse construction and the first critical point evolution on pages 6 and 12 of Yioráen II. It applies them to the winding ratio and derives the two distinct thresholds for that observable.
- Searches on 31 December 2026 covered arXiv and indexed full text, web-indexed GitHub records including PROMETHEUS, trureturing, alphaXiv, Hexagon and Zenodo. Search terms included both spellings of Ptaszyński, the paper identifier, winding-current skewness, bidirectional unicyclic networks, sharp cumulant bounds, and the value $-1/16$. No earlier proof of the full bidirectional bound was located in that search. Unindexed manuscripts, private work, and papers indexed under different language may have been missed. Priority and independent human review remain open.

## Reproduction

Run from this directory with Python 3.9 or later.

```sh
python3 verify.py
python3 verify_kurtosis.py
python3 witness.py
python3 affinity.py
```

Only the last script requires NumPy and SciPy. The first three use the standard library.

- [verify.py](verify.py) compares two exact rational calculations on 523 examples. One differentiates a normalized eigenvector equation for a tilted bond. The other computes the characteristic polynomial by the Faddeev–LeVerrier recursion. Tests include a complete two-value grid for two through four states, seeded samples through twelve states, homogeneous and equilibrium cases, and the limiting one-slow-bond family. Another test evaluates the affinity shift at a stationary one-gap cubic. With $X=s/\sqrt{161}$ the polynomial is $1+(161/4)(1+3X)^2(1+7X)$. The scaled derivative is $-3528/2197$, computed both by implicit differentiation and by Newton sums on the four endpoints.
- [verify_kurtosis.py](verify_kurtosis.py) uses the linear solver in verify.py for 512 fourth-cumulant tests and a separate three-state sign check. It compares the fourth derivative from the tilted eigenvector with the decomposition in Section 7, and checks the mixture identities and selected bounds from Section 8.
- [witness.py](witness.py) uses Newton identities and rational arithmetic to certify a negative ratio strictly between $-0.000684$ and $-0.000683$ in a ten-state ring. The reported decimal affinity is approximate.
- [affinity.py](affinity.py) numerically follows critical points and locates crossings for selected state counts. The floating-point outputs illustrate the analysis. They do not certify the continuum of allowed rates.

To rebuild the PDF, run `tectonic main.tex` or run pdfLaTeX twice. OpenAI Codex, including parallel agents, assisted with the literature search, proof, internal checks, code and manuscript. The numerical and algebraic checks are limited to their stated inputs. No general formal verification is claimed.
