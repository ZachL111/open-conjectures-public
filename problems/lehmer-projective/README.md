# Prime zeros of Ramanujan’s tau function and projective character bounds

[Preprint](lehmer-projective.pdf) · [LaTeX](main.tex) · [Finite checks](check.py) · [Transcript](check.txt) · 29 December 2026

**Lehmer’s conjecture remains open.** A single genuine prime zero would refute it. The zeros in the constructions belong to sequences of integers indexed by the primes. Their modularity is neither assumed nor established.

## What the estimates can exclude

Write $B(x)=x^{3/4}/\sqrt{\log x\,\log\log x}$. The question is whether controlling each of the character sums separately can force fewer than order $B(x)$ zeros.

| Result | Claim and hypotheses |
| --- | --- |
| Theorem 1 | The conditional upper bound for genuine coefficients is recalled from [preprint 190](../joint-trace-zero/). It assumes Artin holomorphy and Dedekind GRH for the specified projective fields. |
| Theorem 2 | An unconditional construction attains order $B(x)$ under all the stated sharp interval tests. The same integer at a prime fixes the angle and all auxiliary trace valuations. One fixed modulus of agreement with Ramanujan’s coefficients can be specified before choosing the sequence. |
| Theorem 3 | Assuming Artin holomorphy and Dedekind GRH for the composita in Section 1, the matrices can have determinant $p^{11}$ and trace congruent to the chosen integer modulo a prescribed $m_p\le p^{4-\varepsilon}$ supported on the allowed primes other than $p$. All smooth tests hold. For sharp intervals the claim excludes pure determinant characters with angular degree zero. |
| Theorem 13 | In the unconditional model, the maximum number of prime zeros in an interval is determined up to constants by the scale and the actual number of primes in that interval. One sequence realizes the order in one prescribed interval per dyadic block. |

The sequence in Theorem 3 may depend on the prescribed moduli. Choosing least common multiples gives eventual agreement of the matrix traces and the constructed integers at every fixed permitted modulus. This is distinct from agreement with the genuine coefficients modulo the fixed integer in Theorem 2. The argument leaves open the exact local identity between the projective trace invariant and the square of a nonzero coefficient divided by $p^{11}$.

## Relation to prior work

[Pham](https://hexagonmath.org/2612.09532v1) evaluates the first two local norms and proves a one-prime bound under a weaker zeta hypothesis. [Blem](https://github.com/SlackEight/tau-vanishing) studies an uncertainty inequality and the cost of trace tests. [Preprint 190](../joint-trace-zero/) gives the product bound. [Preprint 194](../lang-trotter-fixed-pair/) gives integer pairs for angular estimates and a separate measure for mixed tests at squarefree levels. [Pande](https://arxiv.org/abs/0908.1752) constructs deformations at one auxiliary prime with exceptional trace counts.

The proposed contribution here is the simultaneous realization by integers at the primes, including prime powers in the local tests. Sections 4–6 construct the laws and choose one integer at each prime. Section 7 handles the prescribed determinant and trace congruences. Section 8 treats concentration on subintervals. The [Langlands comparator](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L22706-L22724) motivates the analytic hypotheses. They remain explicit in this paper.

## Reproduction

From this directory run the following commands with Python 3.10 or later and Tectonic.

```sh
sh verify.sh
tectonic main.tex
```

The script compares the results with the transcript. It uses the Python standard library, enumerates groups up to 1,875,000 elements and requires several hundred MB of free memory. The largest check computes the norm through a central convolution operator on the regular representation. It verifies an annihilating polynomial before interpolating the absolute value on its spectrum. Other checks cover the local formulas, sign filters, congruence lifts and placement of zeros. They do not verify the infinite existence arguments.

Zachary J. Lewis · AI-assisted, unrefereed preprint. OpenAI Codex assisted with derivations, literature comparison, internal review, drafting and finite checks. Independent peer review and a complete priority assessment remain outstanding.
