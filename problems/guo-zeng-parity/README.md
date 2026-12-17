# The parity conjecture of Guo and Zeng

[Paper (PDF)](guo-zeng-parity.pdf) · [LaTeX](main.tex) · [Lean proof](lean/README.md) · [Lean transcript](lean/check.txt) · [Verification](verification.txt) · [Second check](second.txt) · [Audit](audit.md)

**Verdict: first half proved, second half false, corrected second half proved; all three checked in Lean.** Checked internally on 16 December 2026. Independent expert review is pending. The [audit](audit.md) records the literature search and the referee rounds.

## Question

V. J. W. Guo and J. Zeng, [Factors of sums and alternating sums involving binomial coefficients and powers of integers](https://arxiv.org/abs/1008.3316), Int. J. Number Theory 7 (2011). [Conjecture 6.2, page 10](https://arxiv.org/pdf/1008.3316#page=10) reads, for $a,n\in\mathbb Z^+$ and $r\in\mathbb N$,

$$\binom{2n}{n}^{-1}\sum_{k=0}^{n}(2k+1)^{2r+1}\binom{2n+1}{n-k}^{2a+1}\equiv\begin{cases}1 & n=2^b-1\\ 0&\text{otherwise}\end{cases}\pmod 2,$$

$$\binom{2n}{n}^{-1}\sum_{k=0}^{n}(-1)^k(2k+1)^{2r+1}\binom{2n+1}{n-k}^{2a+1}\equiv\begin{cases}1 & n=2^b+2^c\ (b,c\in\mathbb N)\\ 0&\text{otherwise}\end{cases}\pmod 2.$$

The quotients are integers by their Corollary 6.1.

## Answer

The first congruence holds for all $a\ge1$, $r\ge0$, $n\ge0$. The second is false. The correct criterion: the alternating quotient is odd exactly when $n$ is even and no two adjacent binary digits of $n$ are both $1$.

| $n$ | binary | printed rule | alternating quotient at $a=1$, $r=0$ |
|---:|---|:---:|---:|
| 3 | 11 | odd (if $0\in\mathbb N$) | 840 |
| 6 | 110 | odd | 352716 |
| 42 | 101010 | even | 646975651246079559514389468279407625 |

For $1\le n\le 64$ the printed rule is wrong exactly at $n=3,5,6,9,12,17,24,33,42,48$ (with $b,c\ge0$) and at $n=2,6,12,24,42,48$ (with $b,c\ge1$).

## Why it works

Vandermonde's identity, applied for each summation index, gives one integer identity for both signs,

$$\sum_{k=0}^{n}\varepsilon^k(2k+1)^{2r+1}\binom{2n+1}{n-k}^{p}=(2n+1)\binom{2n}{n}\,G_{p-2}(n),$$

where $G$ is a sum over chains $n=z_0\ge z_1\ge\dots\ge z_{p-2}$ weighted by $\prod\binom{z_{i-1}}{z_i}\binom{2n+1}{n-z_i}$ and an explicit end factor. The exponent $r$ enters only through a recurrence for the end factor, which is odd at $0$ and keeps its parity. Lucas' theorem then counts the odd chains: they delete binary digits of $n$, and only digits shared by $n$ and $2n+1$ may be deleted. The identity also reproves Corollary 6.1 of Guo and Zeng for these sums.

## Reproduction

Run in this directory with Python 3.9 or later. Both programs use the standard library and exact integers.

~~~sh
./verify.sh
~~~

This runs [verify.py](verify.py), which checks Lemma 5, Theorem 4 and Lemma 9 of the paper on finite ranges and the parities for $n\le96$, $p\le11$, and [second.py](second.py), an independent program that decides parity through $2$-adic valuations and enumerates chains one by one, and compares their outputs with [verification.txt](verification.txt) and [second.txt](second.txt). The formal proof is rechecked by [lean/verify.sh](lean/verify.sh).

Build the paper with

~~~sh
tectonic -X compile main.tex
~~~
