# Proof checks and limitations

The manuscript is a proposed proof. These notes record where an error would matter and how to inspect each step. They are an internal review, with AI assistance. No external mathematical referee has certified the claims.

## Dependency chain

1. Lemmas 6–8 and Proposition 9 establish estimates (10) and (11) on one large family for each **prescribed** scale $N(T)$. Both estimates concern a single form. The selection of the family can depend on the scale.
2. Lemmas 10 and 11 use the Bessel integral and a derivative determinant. Section 3.1 transfers moments only for the field with a fixed cutoff. Removing the cutoff uses mean square convergence. Interior elliptic estimates then give tightness in the smooth topology.
3. Lemmas 12–13 separate terms with four copies of the same mode from the other terms. This gives the additive asymptotic (4) and the vertical analogue (9).
4. Proposition 14 and the end of Section 5 identify the law over forms. Theorem 5 changes only the short-sum inputs. Proposition 16 concerns the limit of this proof method.
5. Theorem 4 uses (10) and (11) with two independent horizontal draws at the same height. Theorem 15 extends the convolution in Proposition 14 to higher powers after a separate Airy calculation.

## Failure modes examined

- **Choice of averaging measure.** Natural counting gives local density $D_p$ relative to Sato–Tate. Replacing it by Sato–Tate would change the Euler product. The square index in the trace formula has main term $1/\sqrt n$. The residue from Eisenstein unfolding uses unnormalized hyperbolic area on a form with normalized mean square one.
- **Uniformity over all vertical lines.** The exceptional set is selected before choosing the line. The grid in Proposition 9 has $O(N^3)$ points and there are $O(N)$ cutoffs. The 200th moment leaves $O(N^{6-9.9})$ after these losses, plus a term going to zero by subpower growth. Taking partial sums of an already twisted measure avoids differentiating the large residual frequency.
- **Phase collisions.** Repeated indices with zero signed multiplicity are retained. For the others, the derivative matrix is invertible after grouping equal indices. Bounds deteriorate with the fixed degree. No estimate uniform in all degrees is used. Proposition 16 displays four distinct indices whose aggregate absolute contribution persists at a fixed height for flat coefficients.
- **Moment transfer.** The independent-angle approximation is used after deleting every turning band. A second cutoff at fixed distance from the transition is essential to the Gaussian argument. The omitted field is controlled in mean square. The full moments of order four and higher cannot be transferred by uniform integrability.
- **Near diagonal.** Distinct turning heights create a logarithmic singularity in the integrated pair kernel. A cumulative weight discrepancy $\Delta=o(1/\log N)$ pays the resulting $\Delta\log N$ loss. Merely knowing $\Delta=o(1)$ would leave a gap.
- **Normalization of the extra term.** The single-mode factors are $64/\pi^2$, $1/2$, $3/8$ and $2/3$ from the amplitude, change of variable, fourth sine average and logarithmic range. Horizontal averaging contributes another $3/8$, giving $3/\pi^2$. The smooth weight integral in the limit is $\int sw(s)\,ds$.
- **Diverging correction scale.** The variable $R_T$ in (5) retains the exact finite sum and the ratio $\log t/\log T$. A weak convergence error multiplied by a diverging scale would give no valid additive bound.
- **Conditional sampling.** A measure is selected before choosing the height. The two replicas share their vertical phases. Rotating them independently would give the wrong second moment of the conditional average. Dividing by $\sqrt{(1+A)/2}$ bounds the squared amplitudes, allowing transfer of all fixed moments. One removes this factor in probability. For necessity, the two independent Gaussian draws are conditioned on the same height before applying the small-ball estimate.
- **Airy normalization.** Use $z=2^{1/3}t^{2/3}(r-1)$. The argument of the Airy function matters in both the window and its Jacobian. Horizontal averaging changes the power of 2 from $(8k-1)/3$ to $(2k-1)/3$ in the exponent. The generalized divisor sum contributes $1/(d_k-1)!$, first visible at $k=3$ as $1/24$.
- **Joint law.** Every order must use the same prime variables. Distinct leading polynomial degrees force nonconstant projection in every direction. Compactness makes the decay uniform, and the convex hull argument controls the support in all coordinates together.
- **Quantitative hypotheses.** The proof for almost all forms uses a zero-density estimate with fixed strip width, which may be very small. It does not give an empty exceptional set or a practical numerical threshold. The all-form assertions in Theorem 5 retain their individual assumptions. No proof depends on identifying the proposed Lean library with classical analytic theory without that comparison.

## Executable checks

| File | Scope |
| --- | --- |
| [check_arithmetic.py](check_arithmetic.py) | 11,134 exact comparisons of polynomial and series identities, Ramanujan sums, local factors and divisor convolution at the finite orders listed in the log. |
| [check_waves.py](check_waves.py) | 192 rational determinant tests through order eight, 78 exact Hecke evaluations, 15 numerical angular covariances, and two logarithmic slope comparisons for the leading oscillatory expression. |
| [check_bessel.py](check_bessel.py) | Independent calculation using the Bessel equation and damped contour integrals. At $t=2000,8000$ it integrates from nine transition widths above the turning point down to $r=2/3$. The contribution farther into the decaying range is dropped. The value and derivative at the turning point are checked with a second contour. |
| [check_sampling.py](check_sampling.py) | 48 comparisons of two-center covariances and direct integration of a finite flat-spectrum kernel against two interval lengths. |
| [check_airy.py](check_airy.py) | Direct damped Bessel quadrature against an Airy integral at orders 6, 8 and 10 on a bounded window. Checks the arithmetic normalizations and repeats at double resolution. |
| [checks.txt](checks.txt) | Captured output of all five scripts. The slope at two finite frequencies is a consistency test only. The bounded remainder in Lemma 12 alone does not imply convergence of every two-point slope at a fixed ratio. |

These computations use neither actual Maass eigenfunctions nor an exhaustive spectral sample. A successful run cannot establish the density-one assertion, the limiting distribution, uniform analytic error estimates, priority or the conjecture for a fixed region.
