# Proof and computation checks

31 December 2026, Pacific time · [Manuscript](gauss-windows.pdf) · [Prior work](PRIOR-WORK.md)

Researchers studying lattice-point error distributions can apply the theorem to all consecutive windows at the square-root length, where estimates that discard the starting phase can cost a constant in mean square.

## Scope of review

Two separate OpenAI Codex reviewers checked the full draft. A third checked the revised source. Each received a different deliberately damaged control first and detected its error. These are internal AI checks with a shared model family. Independent human review remains outstanding. A Lean development would need the two-dimensional Poisson and Bessel estimates, the bilinear reduction and the quantitative translation lemma together. There is no Lean certificate for this paper.

The first control replaced the second derivative coefficient −15/32 by −11/32, giving a different leading term. The second added one to the extraction denominator and failed already on a single eligible split prime. The third changed the smoothing scale to $QB^{1/2}$, giving only $B^{-1/4}$ in the critical sum. None of these changes is present in the paper.

The reviews prompted explicit real-valuedness of the phase parameter, positive lower bounds on the low indices and clarifications for repeated and opposite shifts. The final check found no remaining gap.

## Inference checks

The following records the rederivations and imported facts. Section numbers refer to the paper.

1. **Interpolation and translations, Section 2.** Root spacing is at least $1/(4L)$ on the sampling interval. Disjoint supports give the absolute integral bound. Translation invariance is exact on the real line. Two Cauchy–Schwarz inequalities remove both test functions, since the shifted product of the second retains its period. The small-difference probability is $O(L^{-1/8})$.
2. **Cells.** Squaring the shifted support condition fixes each offset to within $O(\rho)$ of $2h\sqrt m+h^2$. Each nonconstant expression is monotone with range $O(LV_0)$. Integer crossings leave boundedly many triples per cell. Intersecting the four index intervals gives one interval. Monotonicity of the inner arguments controls variation, including at zero shift.
3. **Phase.** With offsets fixed, the scaled first two derivatives have leading terms $ab'$ and $-3ab'$. Their errors are $O(1+V_0^3/L)$. The first derivative remains away from zero and below one half in modulus. Telescoping and partial summation give the cell bound. Counting cells and applying the Jacobian gives $O(\rho L^{-0.115})$.
4. **Return to samples.** The disjoint segments are on the real line before reducing modulo one. Integrating the derivatives by Cauchy–Schwarz and using Parseval gives worst exponents −0.01503125 and −0.0053125 for the two normalized terms. Each saves more than 0.003.
5. **Sampling, Section 3.** Integrating the variation of the squared modulus on disjoint neighborhoods costs $O(R+H)$ per unit interval. The dual factor is $4R^{-3/2}H^{-1/2}$.
6. **Exceptional terms.** The argument uses Jacobi's two-squares formula, the divisor bound and Chebyshev's estimate. The square-divisor error is $O(XM^{-57})$. The split prime reciprocal sum up to $M^{60}$ costs at most half the log log of that cutoff plus a constant. Higher powers and primes beyond the upper cutoff cost bounded factors in the Euler product. The logarithmic weight then gives $O(XU^2/M)$.
7. **Prime extraction.** The identity is exact off the two exceptional sets. For a split prime of exponent $v$, the factor ratio is $2v/(v+1)$. The extracted weight never exceeds twice the original. The projection error is absorbed using $H/R\le2M^6$.
8. **Prime blocks.** Grouping equal primes by their product with the outer index costs at most $O(M)$ multiplicity. Unequal primes have $|C|$ between a constant times $Q^{1.99995}$ and a constant times $Q^{2.00005}$. The hypotheses of Lemma 2 follow from $Q^{0.9999}\le L\le Q^{1.0001}$. After Cauchy–Schwarz the diagonal costs $O(R^4M^{10}/P)$, and the other terms cost $O(R^4M^3Q^{-0.0029997})$. Summing the square roots is sufficient.
9. **Positive majorant, Section 4.** The symmetric integer convolution has nonnegative Fourier transform. This permits enlargement of the coefficients after translation. Poisson summation and the first three terms of [DLMF 10.17.3](https://dlmf.nist.gov/10.17) give a total remainder $O(R^{-3/2})$. Near a dual length $h$ each thin group meets $O(1+h/R)$ squared lengths. Integration by parts handles the other lengths. Both nonzero costs fit $O(R/H)$ for $H\le R^{5/4}$. A cover of total length at most $2H$ handles larger $H$.
10. **Disk and tails, Section 5.** The two convolutions bound even the closed boundary. The disk transform and the leading Bessel term give the factor $1/\pi$ and phase $-3\pi/4$. The normalized remainder sums absolutely to $O(T^{-1})$. The small and large frequency ranges each cost $O(M^{-2})$ or less. In the critical range, multiplying the two costs by $B^{1/3}$ bounds them by $U^{4/3}M^{-1/6}$ and one.
11. **Low moment and conclusion.** The algebraic-integer norm gives spacing at least a constant times $K_0^{-3/2}$. All squares combine before squaring, while each nonsquare contributes half its squared amplitude. The low-frequency error is negligible. Cauchy–Schwarz transfers the estimate from the two smoothed bounds. For long windows the subdivision keeps each new parameter at least half the original.

## Numerical checks

The [transcript](window.txt) records the C++17 scan. The direct counts for radii 1 through 100 and 23,512 direct summations passed. An undefined-behavior sanitizer run agreed. Five temporary variants were rejected separately after changing the disk boundary, normalization, rounding of the window length, outgoing index or last start. The released verifier has none of those changes.

An independent octant count used $m=\lfloor n/\sqrt2\rfloor$ and

$$
1+4(n+m)+8\sum_{y=1}^{m}(\lfloor\sqrt{n^2-y^2}\rfloor-y).
$$

It reproduced all five table rows. The Euler factors at split primes were rederived and the product through one million gives about 12.1546549704. The finite data play no role in the proof.
