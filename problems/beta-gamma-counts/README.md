# Sharp counts for comparing beta and gamma probabilities

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate result · Unrefereed preprint · Version 1**  
Published 2026-12-17T11:35:22Z · Original manuscript completed 2026-12-17T11:00:42Z

[Paper (PDF)](beta-gamma-counts.pdf) · [LaTeX](main.tex) · [Argument and prior work](proof.md) · [Verifier](verify.py) · [Expected output](verify.txt)

## What is optimized

For a fixed negative binomial threshold $m$ and shape $k$, the objective is to locate the largest count that gives a lower bound on the corresponding gamma signed likelihood root **at every scale**. For integer $m\ge1$, the proposed count $h_*$ is the unique positive solution of

$$
\frac{\Gamma(m)}{\Gamma(m+k)} e^{-k}\frac{(h_*+k)^{h_*+k}}{h_*^{h_*}}=1,
\qquad m-\tfrac12<h_*<m .
$$

For example, $h_*(1,1)=0.542211419737745\ldots$. The proposed smallest upper count is $m$. The beta formulation also covers positive nonintegral $m$, for which a positive lower count need not exist. With $k=1$, this happens precisely for $m\le1/e$.

[Harremoës, Theorem 6.3 and Section 9](https://www.kybernetika.cz/content/2016/6/943/paper.pdf) gives the earlier integer bounds and proposes the half-step improvement. [Kang's abstract](https://aixiv.online/abs/2611.00186) claims the half-step result for every positive shape and scale. The proposed contribution here is the optimal count for each pair of parameters, the existence criterion for continuous shapes and the improvements implied for binomial tails. Only the abstract of Kang’s paper was available during review. Priority remains uncertain.

## What to check

1. **Endpoint criterion.** The derivative ratio at the right endpoint gives a necessary inequality for every proposed lower count. Its limiting value equals the left side of the equation above.
2. **Sufficiency.** At equality the derivative comparison reduces to a sign test for a function $E$. Its third derivative is strictly negative and the root at 1 is double. This limits the number of crossings and allows the endpoint condition to suffice.
3. **Upper count and consequences.** A quadratic sign test treats the upper count. The binomial estimates then use the gamma-to-normal comparison. Optimality of the beta-to-gamma counts does not establish optimality of the binomial estimates. The last section proves the sharp Poisson half-step directly.

## Reproduction

Use Python 3.11 or later with mpmath 1.3.0. Run the following command from this directory.

~~~sh
sh verify.sh
~~~

At 90 decimal digits of working precision, the program checks 63 shape pairs, including 11 with no positive lower count. It tests 468 lower and 567 upper comparisons at the proposed optimal counts, 126 strict reversals for attempted improvements and 70 Poisson comparisons. These numerical checks use the two real branches of Lambert W and direct beta and gamma integrals. They have no certified rounding guarantees. The proofs are analytic.

Run the following twice with TeX Live and Latin Modern to rebuild the paper.

~~~sh
pdflatex -no-shell-escape -halt-on-error -jobname=beta-gamma-counts main.tex
~~~

OpenAI Codex and parallel research agents derived and reviewed the arguments internally. The work awaits independent human review and formal verification.
