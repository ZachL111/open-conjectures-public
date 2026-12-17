# Three primes at a divisor gap and the odd weird number problem

[Preprint](ternary.pdf) · [LaTeX](main.tex) · [Lean certificate](lean/) · [Checks](check.py) · [Transcript](check.txt)

[Erdős 470(i)](https://www.erdosproblems.com/470) asks whether any odd weird number exists. This unrefereed preprint gives a sufficient condition on the starting integer. Finding an odd starting integer that works is open.

## A test on the base alone

Write $S=\sigma(m)$ and $d=2m-S>0$. Let $h(v)$ sum the positive divisors of $m$ strictly below $v$. For sufficiently large $m$, if some integer $1\le v\le m^{1/10000}$ satisfies

$$
v>d+3h(v) \quad\text{or}\quad
(v-2h(v))(v+2)>d(2v+1),
$$

there are three distinct odd primes $p,q,r$ coprime to $m$ such that $mpqr$ is weird and every proper divisor is deficient. The output is odd when $m$ is odd. The existence of the primes uses no conjecture on prime gaps.

If the least prime factor of $m$ is at least $d+4$, then $v=d+4$ works for all sufficiently large $m$. The number of distinct extensions in that case is at least a constant times $m^2/((d+4)^5\log^3 m)$. In particular, arbitrarily large odd bases with $\sigma(m)=2m-2$ and $\gcd(m,15)=1$ would answer the problem affirmatively. This implication is per base and supplies no such family.

## What the proof does

For $T=pqr$, the excess of $mT$ is

$$
E=S(1+p+q+r)+T\big(S(1/p+1/q+1/r)-d\big).
$$

The aim is to place $E$ above the total of every divisor that fits under it. The paper treats three independent cutoffs, one for each pair of prime factors. A Fourier estimate for three prime reciprocals gives the required primes. For small cutoffs the inequality on the three cutoffs is also necessary for this specific certificate.

The final section studies an argument that allows every real contribution between zero and the total from divisors omitting at least two new primes. If $d=2$ and the largest gap between subset sums of all divisors of $m$ is at most four, no number of comparable new primes $k\ge3$ can give an obstruction in that relaxation for large $m$. Actual divisor sums can have additional holes.

[Regnier's earlier notes](https://github.com/AndrewRegnier/erdos-470/blob/7580fedcdc31c770290b30ea3fc725aba17452ee/research/erdos470/constructive/unbounded195.md) give a two-prime construction under Cramér's conjecture for a wider class of bases. The bibliography also compares the single-prime layers of [Amato, Hasler, Melfi and Parton](https://arxiv.org/abs/1803.00324) and earlier two-prime work.

## Verification

Run `sh verify.sh` with Python 3.9 or newer. The script checks finite instances of the arithmetic, subset-sum gaps and the converse. Its three positive controls replace the divisors by an artificial list. Each actual integer in these controls is deficient. No example of an odd weird number is claimed.

The [Lean project](lean/) verifies the integer certificate, including weirdness and deficiency of every proper divisor. The Fourier argument, selection of primes and converse depend on the written proofs. OpenAI Codex assisted with the derivations, code, internal checks and manuscript. Independent human review and full priority checks remain outstanding.
