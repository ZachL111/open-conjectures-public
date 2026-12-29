# Simultaneous trace zero for elliptic curves and modular forms

[Preprint](joint-trace-zero.pdf) · [LaTeX](main.tex) · 29 December 2026

The paper evaluates the Littlewood norm of simultaneous involutions with common determinant square class. For several curves the calculation excludes mixed split and nonsplit choices. Each auxiliary prime then contributes a saving. A separate inequality limits the exponent achievable by a class of nonnegative majorants, including ones coupling distinct primes.

The prime estimates assume Artin holomorphy and GRH for the specified residual extensions. The finite group identities and norm inequalities are unconditional. The argument does not establish the predicted Lang–Trotter asymptotic or Lehmer’s nonvanishing conjecture.

## Relation to prior work

* [Zywina](https://arxiv.org/abs/1508.07682) proves the single-curve trace-zero bound of order x^(3/4)/√log x under GRH. [Pham](https://github.com/robertkohahimn/cartan-involution-frobenius-traces/blob/a335343ed80afab81f257260bda8dc8c3db3292a/main.tex) already computes the exact one-prime norm and gives this scale for rational newforms. The extra √log log x saving in this paper follows by combining the local input at many primes under stronger analytic assumptions. The individual norm is prior work. A parallel draft in this project obtains the same single-curve estimate. It is included here for comparison.
* The main contributions proposed for review are the joint exact norm, the corresponding optimized simultaneous estimate and the limits of this method. [Murty, Murty and Wong](https://www-math.nsysu.edu.tw/~pjwong/stuff/PCC-JRMS.pdf) give stronger estimates under additional pair correlation assumptions. No record is claimed across different hypotheses.
* The text points to [constantterm/gln](https://github.com/constantterm/gln/tree/2e2c0bfdd88e) and [a separate statement of the analytic input](https://github.com/openai/math/blob/main/preprints/Artin-holomorphy-and-positive-interpolation-December-25-2026/build/main.tex#L142-L162). It gives a conditional argument in classical terms. No independent certification of those projects is claimed.

Run `sh verify.sh` with Python 3.10 or later to reproduce the 30 exact finite group comparisons, using only the standard library. The program enumerates projective matrices without relying on the character table. Run `tectonic main.tex` to rebuild. The calculations do not test the prime estimates. The literature review is current to 29 December 2026. Priority and the general proof await independent review.
