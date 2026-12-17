# Thin rectangles on modular hyperbolas and three arithmetic congruences

[Preprint](inversebox.pdf) · [LaTeX](main.tex) · [Arithmetic checks](check.py) · [Polynomial checks](content.py) · [Transcript](check.txt)

An odd solution of $\sigma(n)=2n+2$ would settle [Erdős 470(i)](https://www.erdosproblems.com/470). Its excess of two could never be paid with distinct odd divisors. This paper studies the frequency of such solutions, including cases where the excess grows with $n$.

## A uniform estimate

Let $F$ be the divisor sum $\sigma$, Euler’s totient $\varphi$ or Dedekind’s $\psi$. Consider

$$bF(n)=an+c,\qquad T=(\log X\,(\log\log X)^2)^{1/3}.$$

A solution is regular if $n=mp$ for a prime $p$ coprime to $m$ with $bF(m)=am$. Call all other solutions sporadic. For some absolute $\delta>0$, the proposed upper bound on the number of integers $n\le X$ that are sporadic solutions for **any** of these functions and **any** integers $1\le a,b,|c|\le e^{\delta T}$ is

$$\sqrt X\exp(-\delta T).$$

The same bound applies to weird numbers of excess at most $e^{\delta T}$, all solutions of $|\sigma(n)-2n|=2$, and composite integers satisfying any of $\varphi(n)\mid n-1$, $\varphi(n)\mid n+1$ or $n\mid\psi(n)-1$. Here $\psi(n)=n\prod_{p\mid n}(1+1/p)$. See also [Subbarao, Conjecture C](https://publi.math.unideb.hu/paper/451/download/10_5486_PMD_1998_2029.pdf) for the last congruence.

## Method and limitations

The argument builds on [Balancing divisors in two arithmetic congruences](../balancing/). A prime factor near the point where the product first passes $\sqrt n$ must satisfy a congruence in a thin rectangle. A determinant produces a rational function. A probability distribution on divisors bounds how often that function can have integer values.

Run `sh verify.sh` with Python 3.9 or newer. The two scripts test congruences, determinants, prime powers and the weights on residue classes. No finite computation is used in the proof. The estimate gives no effective search threshold and leaves isolated odd examples possible.

This is an unrefereed, AI-assisted preprint. OpenAI Codex assisted with the derivations, code, manuscript and checks. Formal verification, independent human review and full priority checks remain outstanding.
