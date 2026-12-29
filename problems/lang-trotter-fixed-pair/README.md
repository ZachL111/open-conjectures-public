# Small sums of two Frobenius traces

[Preprint](lang-trotter-fixed-pair.pdf) · [LaTeX](main.tex) · [Squarefree model](squarefree.tex) · [Reproduce the checks](verify.sh) · [Transcript](check.txt) · [Prior work](../lang-trotter-average/PRIOR-ART.md)

Take two geometrically nonisogenous non-CM elliptic curves over $\mathbb Q$. Hypothesis R is the Riemann hypothesis for all the mixed symmetric-power Rankin–Selberg functions specified in §1. The claims about prime counts for actual curves are conditional on R.

For $S_p=a_1(p)+a_2(p)$ the proposed estimate is

$$
\#\{p\le x: |S_p|\le H\}\ll \frac{H\sqrt{x}}{\log x}+\frac{x^{5/6}}{(\log x)^{2/3}}.
$$

If $(x\log x)^{1/3}=o(H)$ and $H=o(\sqrt{x})$, the proposed count is asymptotic to $32H\sqrt{x}/(3\pi^2\log x)$. The same estimates hold for the difference. At a single permitted trace the expected order is only $\sqrt x/\log x$. The fixed-pair Lang–Trotter conjecture remains open in this work.

## What the moment bounds can establish

Theorems 5 and 6 do not use R. They address separate models.

- Theorem 5 constructs a single pair of Hasse-bounded integers at each prime. Even with all the stated degree and prefix bounds, the count at a prescribed sum can attain the order of the upper bound.
- Theorem 6 constructs a measure on angles and finite matrix data at every odd squarefree level. Under its mixed character inequalities, including a $(q/\varphi(q))^4$ factor, the largest possible mass on the common diagonal has order $\delta^{1/3}$. Here the angles and matrices need not arise from a common pair of integral traces.

These examples do not contradict Lang–Trotter. They isolate information that the separate moment bounds leave undetermined. The [companion paper](../lang-trotter-average/) varies the two curves and uses different, unconditional inputs.

## Prior results and assumptions

[Wong, Theorem 1.11](https://www-math.nsysu.edu.tw/~pjwong/stuff/RefinementsSMO.pdf) already proves the exponent $5/6$ for equality up to sign under a smaller set of Riemann hypotheses. For fixed forms his denominator is $(\log x)^{1/3}$. The present paper treats a moving band, a different logarithmic saving under R and two limitations of the moment method. [Grenfell](https://github.com/macklpgr/joint-sato-tate-moments/blob/0c9f02d3ee25a696b20492c2a95856c944b10a71/paper/main.tex) studies the related question for boxes. [Amri](https://arxiv.org/abs/2211.10523) treats nonzero fixed sums under a separate error conjecture.

Section 1 identifies the [precise Lean declaration](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Results/Main.lean#L132-L138) and the [statement it targets](https://github.com/constantterm/gln/blob/2e2c0bfdd88ec0fd0bc137d3b503558aeb2d7474/Challenge.lean#L22055-L22073). See also [Chen, Theorem 1.3 and Lemma 13.2](https://hexagonmath.org/pdf/2612.04694v2) and [Sutherland’s verification report](https://math.mit.edu/~drew/gln/). This manuscript does not certify those claims.

## Verification

Run `sh verify.sh` in this directory with Python 3.10 or later. It checks angular identities at 3,600 degree pairs, 980 triangle integrals and frequency tests, and trace collisions over five finite fields. These finite checks leave the analytic and probabilistic arguments to the written proofs.

This AI-assisted preprint has had internal review. Independent human review, formal verification and full priority checks remain outstanding.
