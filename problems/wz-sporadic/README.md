# Dilations of Bober's 52 sporadic factorial ratios

**Candidate proof, December 15, 2026.** For each pair $(a,b)$ of Bober's Table 2, the symmetric polynomial

$$D_n(a,b;q)=\prod_i[na_i]!/\prod_j[nb_j]!$$

has unimodal coefficients for every integer $n\ge2$. Here $[r]!=\prod_{s=1}^r\big((1-q^s)/(1-q)\big)$. Together with the candidate proof in [wz-b](../wz-b/), this would complete the balanced height-one case of Warnaar and Zudilin's Conjecture 5. The argument does not address the full conjecture in arbitrary height.

**Sharp threshold.** For $n\ge4$ every coefficient from the linear term through the lower middle increases strictly after the preceding one, apart from $[q^0]=[q^1]=1$. Across all 52 rows, the only further ties occur 35 times at $n=2$ and once at $n=3$. The last is at index 45 in row 9.

- [Paper](wz-sporadic.pdf) · [LaTeX](main.tex) · See Table 1 for the complete list.
- [Input data](cases.json) are the numerical pairs in the second column of [Bober, Table 2, pp. 19–22](https://arxiv.org/pdf/0709.1977). A second pass matching the extracted arrays against all 104 tuples gave no discrepancy.
- [Analytic results](analytic.log) and [finite sweep](finite.log) are exact program outputs. Full mathematical review and formal verification remain outstanding.

## Reproduction

Run the command below from this directory with Python 3.9 or newer and a C++17 compiler providing 128-bit integers and signed overflow trapping. The standard library suffices. Keep Python assertions enabled.

~~~sh
./verify.sh
~~~

The compiler can be set with CXX and the number of finite-sweep workers with JOBS, from 1 through 6. The default is 3. The runner compiles in a temporary directory, compares the analytic and finite outputs against both logs, then performs a separate direct multiplication test for the first four dilations of all 52 rows. The full run passed locally. The second calculation checks 208 examples using the same input data. It also recovers all 36 additional ties. It does not constitute independent review.

For an optional check of the source data, give [source_check.py](source_check.py) a local copy of [Bober's PDF](https://arxiv.org/pdf/0709.1977) as its sole argument. Using `pypdf` 6.10.0 the check matched all 104 tuples from the PDF with SHA-256 `5f3cb3b1e7f74b791608669ce22a6d07ab51faac68436d806c9b329c9abf3201`.

## Research record

### December 15, 2026

1. Read [Warnaar and Zudilin, arXiv:2502.03993v2, pp. 4–5](https://arxiv.org/pdf/2502.03993). Lemma 7 handles the primitive sporadic rows with the multiplier $1+q$. The text following it predicts ordinary unimodality in all dilations $n\ge2$ and lists the 16 exceptions at $n=1$. The authors already established positivity in the balanced coprime height-one case. I found no prior proof of the all-dilations statement in searches for “52 sporadic”, “Bober”, “q-rious unimodality”, “Warnaar Zudilin”, “height one”, “Qin” and equivalent factorial-ratio language. Priority is uncertain.
2. Checked [Bober's Theorem 1.2 and Tables 1–2](https://arxiv.org/abs/0709.1977). Combined with Sylvester's Gaussian theorem as cited on p. 5 of Warnaar and Zudilin, [Qin, Theorem 1.1](https://arxiv.org/abs/2611.38062) for the super Catalan family, and [the companion B draft](../wz-b/main.tex), the result would imply the height-one corollary. The corollary depends on review of both candidate proofs.
3. Converted all tuples to signed blocks of length $n$. The nonnegative prefix sums permit pairing every numerator length with a shorter denominator length. This gives positive second logarithmic derivative without assuming positivity of the coefficients. The floor condition was checked at every rational breakpoint and the resulting linear profile bounds were certified.
4. Developed a signed finite sweep. Cancellation in the transition from $n-1$ to $n$ keeps the update short. A partition-product bound controls the bit length even for the rows where the first differences at $n=1$ are negative. The sweep recovers exactly the 16 listed exceptions and certifies 4,390 dilations with $n\ge2$ and $n\max a_i<1400$. The initial cutoff 800 left a narrow low-index estimate at row 38. Raising it to 1400 accommodates $M<35$ uniformly.
5. Adapted the half-integer contour and annular estimate from [Qin, §§2–3](https://arxiv.org/abs/2611.38062) and the local ratio calculations from our [super Narayana](../super-narayana/unimodality/) and [B-family](../wz-b/) drafts. Integrated tables for the signed blocks simultaneously certify variance lower bounds and upper bounds on third and fourth moments. Frequency intervals use shifted envelopes to cover the discrete endpoints.
6. A first harmonic test beyond $w=16$ failed near small angles. Extending the bounded calculation through $w=64$ removed those failures. Bounds on individual harmonics still lost too much near $\pi$, especially for rows 46 and 52. The decisive correction was to combine the even harmonics exactly into $\frac12\log|P(z^2)|$ and induct on the real radius parameter. The proof handles that arc uniformly without presupposing nonnegative coefficients.
7. Ran the combined checks and the direct small-case cross-check. Further review should focus on the interval endpoints and tails of the signed integrals, and on the dyadic induction in Section 6. A natural next problem is the three-parameter quotient from Dixon's summation on p. 5 of Warnaar and Zudilin.

8. On a second pass we tightened the low-degree partition comparison to strict inequality after the linear term. The direct multiplication through dilation four revealed a short list of equal consecutive coefficients. We tested every digit of the exact signed first differences in the full finite sweep and obtained the same list. The contour argument is already strict. We checked the base and step of the radius induction and compared each arc bound with the integer calculation. Additional searches for strict unimodality of the sporadic ratios and stronger height-one results found no matching theorem. Priority remains uncertain.

A later scope check on 2026-12-15 located [A q-rious counterexample, Corollary 6.1](https://projectdiderot.com/papers/ae0f59f5-0adf-4644-8fc3-9962ffac8876) and [Correia, Theorem 1](https://doi.org/10.5281/zenodo.24997906). The preprints report counterexamples to the unrestricted conjecture and to eventual positivity and unimodality under dilation. We checked their statements in the papers. Their proofs have not been independently verified here. The positive claim in this folder is confined to the stated family.

## Code provenance

- [cases.py](cases.py), [profiles.py](profiles.py) and [inputs.py](inputs.py) process Bober's numerical data. [audit.py](audit.py) is a direct series calculation. [finite.cpp](finite.cpp) adapts the signed carry recurrence of [wz-b/finite.cpp](../wz-b/finite.cpp) to shifts by full factorial lists.
- [checks.py](checks.py) reuses the exact scalar and local routines in [super-narayana/unimodality](../super-narayana/unimodality/). [moments.cpp](moments.cpp) includes its hyperbolic table via [c2/large/compact.cpp](../super-narayana/unimodality/c2/large/compact.cpp).
- [compact.cpp](compact.cpp) extends the same profile table through frequency 64. [harmonic.cpp](harmonic.cpp) adapts the integer arc routines of [wz-b/harmonic_b.cpp](../wz-b/harmonic_b.cpp). The signed profile comparisons and the even-harmonic recursion were developed here.
