# Recovering the local laws in vertical Sato–Tate

[Preprint](ma-vertical.pdf) · [LaTeX](main.tex) · [Rational certificate](check_mellin.py) · [Transcript](check.txt) · [Prior work](PRIOR-ART.md)

Over a prime field, choose an integer trace uniformly in the Hasse interval and count elliptic curve isomorphism classes with that trace. As the prime varies, the shape of the resulting distribution can change. [Zhao Yu Ma](https://arxiv.org/pdf/2310.08791v2) described these changes using independent random factors, one at each prime. Conjecture 5.9 asks whether the law of the product uniquely determines the choices of factors.

This preprint proposes an affirmative answer for every almost surely finite product.

| Result | Claim |
| --- | --- |
| Theorem 1 | Distinct local choices give distinct product laws. The theorem includes the extra types in Ma’s table whenever the product is finite. |
| Corollary 2 | Along increasing primes, the joint laws converge precisely when the Legendre symbol at every fixed odd prime and the type at 2 each eventually stabilize. The space of all subsequential limits is a Cantor space. |
| Theorem 6 | If the first differing prime is $m$, the Wasserstein distance of order one is at least $\exp(-Cm\log\log(3m))$ for some absolute $C$. This applies even to the normalized class-size coordinate alone. |

### Why the convergence condition matters

For odd primes, Ma’s type 0 occurs at $p=\ell$. It can never be the eventual choice along increasing primes. If one chooses type 0 at infinitely many primes in an abstract product, their reciprocal sum must converge. Otherwise the product diverges to positive infinity almost surely and different choices can produce the same infinite value.

### Checking the argument

Run `sh verify.sh` with Python 3.10 or later. The code reproduces the rational comparisons for two disks of radius 0.001 in Lemma 5, including the errors from the omitted atoms and polynomial approximations. The paper explains why these inequalities certify the zeros by Rouché’s theorem. Run `tectonic main.tex` to rebuild.

This is an AI-assisted, unrefereed manuscript. The calculation checks the finite comparisons in the proof. The remaining mathematical argument awaits independent review. The [companion preprint](../short-vertical/) treats a different question about the length of trace intervals.
