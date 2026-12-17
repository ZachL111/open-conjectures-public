# Geometric sums of varying length and the rank of local divisor sums

[Preprint](localrank.pdf) · [LaTeX](main.tex) · [Reproduce the checks](verify.sh) · [Transcript](check.txt)

Let $P$ be the least prime factor of $n>1$. Form one row for each exact power $p^a$ in $n$, with entries the prime exponents in $1+p+\cdots+p^a$. Reduce this matrix modulo a fixed prime $\ell$ and write $r_\ell$ for its rank.

For example, $945=3^3\cdot5\cdot7$ gives local sums $40,6,8$. The rows in the columns $2,3,5$ are $(3,0,1),(1,1,0),(3,0,0)$. They have rank three over the rationals and rank two modulo three.

## Rank growth

For any fixed $\alpha>0$, among integers with $\sigma(n)/n\ge1+\alpha$ the ratio $r_\ell/\log P$ tends to infinity with $P$. So do the analogous ratios for rank over the rationals and for the number of distinct prime factors of $\sigma(n)$. This covers all abundant integers and allows arbitrary prime exponents. The conclusion is asymptotic and gives no cutoff for a search.

A related theorem controls the number of geometric sums in a prescribed coset modulo powers. For example, modulo cubes, the number of pairs $u\ge2$, $m\ge3$ with $(u^m-1)/(u-1)$ in a given coset of dimension $r$ is at most $C_\epsilon e^{\epsilon r}$ for every $\epsilon>0$. Both the length and the base vary. The applications at fixed excess leave the possibility $\sigma(n)=2n+2$ open.

## External inputs

The proof for $\ell\ge7$ uses the [integer abc theorem](https://github.com/openai/math/blob/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/ABC/Main.lean). The general proof also uses the [joint radical bound on marked lines](https://github.com/openai/math/tree/d8a83e95f2784780115951f4e26343f0de305676/lean/OAI/NumberTheory/Vojta/Unbounded/LinearForms). The paper spells out its specialization over the rationals, including the polynomial exceptional set. [MIT’s report](https://math.mit.edu/~drew/abc/) covers checks of the external projects. The applications in this paper have no Lean proof.

[Hanyong Wang’s work](https://zenodo.org/records/25226831) on valuation rank in odd perfect numbers and [Andrew Regnier’s reciprocal estimates](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/uniform_smooth_sigma.md) are close antecedents.

## Reproduction

Run `sh verify.sh` with Python 3.9 or later. The [program](check.py) compares ranks, verifies the weights of finite geometric sums and tests a family of repeated square classes. The proofs are independent of these checks.

This AI-assisted preprint has had internal checks. External peer review and any claim of priority remain outstanding. [Erdős 470(i)](https://www.erdosproblems.com/470) remains open.
