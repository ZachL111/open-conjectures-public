# Parity conjectures of Guo and Zeng on the Catalan triangle

[Paper (PDF)](catalan-triangle-parity.pdf) · [LaTeX](main.tex) · [Lean proof](lean/README.md) · [Lean transcript](lean/check.txt) · [Verification](verification.txt) · [Second check](second.txt) · [Audit](audit.md)

**Conjectures 7.2 and 7.4 proved; Conjecture 7.3 false as printed, corrected form proved for $s=1$ and conjectured in general.** The even case of 7.2 and 7.4 uses a published $q$-integrality theorem (Guo and Wang 2017, Theorem 1.3) and is proved on paper only; the odd case (with the divisibility theorem of Guo and Wang as a hypothesis), the case $s=1$ of 7.3 and the counterexamples are checked in Lean.

## Question

V. J. W. Guo and J. Zeng, [Factors of binomial sums from the Catalan triangle](https://arxiv.org/abs/0909.0307), J. Number Theory 130 (2010). With $B_{n,k}=\frac kn\binom{2n}{n-k}$, [Section 7, pages 12 and 13](https://arxiv.org/pdf/0909.0307v2#page=12) states:

- Conjecture 7.2: for $n,r\ge1$, $\sum_{k=1}^nB_{n,k}^{2r+1}\equiv\binom{2n-1}{n}\pmod{\binom{2n}{n}}$ if and only if $n=2^a-2^b$ with $0\le b<a$.
- Conjecture 7.3: for $r\ge0$, $s\ge1$, $n\ge4^s-1$, $\sum_kk^{2r+1}B_{n,k}^{2s}\equiv\binom{2n-1}{n}4^{s-1}$ if $n=4^s-1$ or $n=2^a+1$, and $\equiv0$ otherwise, modulo $\binom{2n}{n}4^{s-1}$.
- Conjecture 7.4: for $n,r,s\ge1$, $\sum_kk^{2r}B_{n,k}^{2s+1}\equiv\binom{2n-1}{n}$ if $n=2^a-1$, and $\equiv0$ otherwise, modulo $\binom{2n}{n}$.

## Answer

Write $Q=\binom{2n-1}{n}^{-1}\sum_kk^mB_{n,k}^p$ for $m+p$ odd and $p\ge2$; it is an integer by Guo and Wang. Then $Q$ is odd exactly when $n=2^a-2^b$ (for $m=0$), when $n=2^a-1$ (for even $m\ge2$), and when $n=1$ (for odd $m$). This proves 7.2 and 7.4.

The smallest counterexample to 7.3 has $n=3$, $r=0$, $s=1$. The entries $5,4,1$ give the sum $60\equiv0\pmod{20}$, whereas 7.3 predicts $10$. For $s=1$ it fails at every $n=2^a+1\ge3$ for every $r\ge0$. For $s=2,3$ the first failures at $r=0$ are $15,63$, respectively.

**The proposed correction is proved for $s=1$ and remains open for $s\ge2$.** It replaces $4^{s-1}$ by $2^{2s-1}$ in the residue and the modulus. The two programs confirm it on $4^s-1\le n\le300$, $1\le s\le3$, $r\in\{0,1,2\}$ and on $4^s-1\le n\le420$, $1\le s\le4$, $r\in\{0,1,3\}$, respectively.

The printed example $\sum_kB_{16,k}^3\equiv0\pmod{601080390}$ under 7.2 is a misprint: the sum is odd, and its residue is $300540195=\binom{31}{16}$, as 7.2 predicts.

## Why it works

Vandermonde's identity, applied once per power, gives $2n^p\sum_kk^mB_{n,k}^p=\binom{2n}{n}G_{p-2}(n)$ with an explicit chain sum $G$. For odd $n$ the factor $n^p$ is odd, and Lucas' theorem counts odd chains: they delete binary digits of $n$ other than the last, and only digits whose lower neighbour is also present. For even $n=2n'$ the Guo and Wang $q$-analogue $P(q)$ has integer coefficients, $P(1)=Q$, and at $q=-1$ the odd $k$ drop out, $[2k']$ vanishes when $m\ge1$, and $B_{2n',2k'}(-1)=B_{n',k'}$; so $Q(2n')\equiv Q(n')$ for $m=0$ and $Q(2n')$ is even for $m\ge1$.

## Reproduction

Run in this directory with Python 3.9 or later (standard library, exact integers):

~~~sh
./verify.sh
~~~

This runs [verify.py](verify.py) and [second.py](second.py), a separately written check that uses Pascal rows, the difference formula for $B_{n,k}$ and $2$-adic valuations, and compares their outputs with [verification.txt](verification.txt) and [second.txt](second.txt). The formal proof is rechecked by [lean/verify.sh](lean/verify.sh). Build the paper with

~~~sh
tectonic -X compile main.tex
~~~
