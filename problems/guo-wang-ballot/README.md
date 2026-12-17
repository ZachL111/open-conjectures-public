# Three conjectures of Guo and Wang on q-ballot numbers

[Paper (PDF)](guo-wang-ballot.pdf) · [Source (main.tex)](main.tex) · [Verification](verify.txt) · [Second check](second.txt) · [Audit](audit.md)

**Verdict: proved in the manuscript, all three conjectures.** Checked internally on 16 December 2026 by three referees, see the [audit](audit.md). An [earlier model-generated proof on ProbXiv](https://probxiv.com/problems/factors-of-sums-and-alternating-sums-of-products-of-q-binomial) already covers Conjecture 7.9 for both original weights. We treat that case as a rediscovery. Independent expert review is pending.

## Question

V. J. W. Guo and S.-D. Wang, [Factors of sums and alternating sums of products of q-binomial coefficients and powers of q-integers](https://arxiv.org/abs/1705.06236), arXiv:1705.06236v1 (2017), Taiwanese J. Math. 23 (2019). The conjectures are on [pp. 15 and 16](https://arxiv.org/pdf/1705.06236v1#page=15).

Write $[n]=1+q+\dots+q^{n-1}$, let ${n\brack k}$ be the Gaussian binomial coefficient, and let $A_{n,k}(q)={2n\brack n-k}-{2n\brack n-k-1}$ be the $q$-ballot number. Congruences are in $\mathbb Z[q,q^{-1}]$. The weight is $\eta_k=q^{j(k^2+k)}$ or $\eta_k=(-1)^kq^{\binom{k+1}2+j(k^2+k)}$ with $j\ge0$.

* **Conjecture 7.7.** For $n,r,s,t\ge1$ with $r+s+t$ odd, $[4n+1]\sum_{k=0}^n\eta_kA_{3n,k}^rA_{2n,k}^sA_{n,k}^t$ is divisible by ${6n+1\brack n}/[6n+1]$ and by ${6n+1\brack 3n}/[6n+1]$; $[8n+1]\sum_{k=0}^n\eta_kA_{4n,k}^rA_{2n,k}^sA_{n,k}^t$ and $[6n+1][8n+1]\sum_{k=0}^n\eta_kA_{4n,k}^rA_{3n,k}^sA_{2n,k}^t$ are divisible by ${8n+1\brack 3n}$.
* **Conjecture 7.9.** For $n,r_1,\dots,r_m\ge1$ with $\sum r_i$ odd, $\sum_{k=0}^n\eta_k\prod_{i=1}^mA_{n+i-1,k}^{r_i}$ is divisible by the $q$-Catalan number ${2n\brack n}/[n+1]$.
* **Conjecture 7.10.** Theorems 1.1 and 1.2 of the paper (congruences for cyclic sums $\sum_k q^{j(k^2+k)-\dots}[2k+1]^{\dots}\prod_i{n_i+n_{i+1}+1\brack n_i-k}$) hold for all $j\ge0$, not only $0\le j\le m$.

## Answer

**All three are true**, and they remain true with $j\,k(k+1)$ replaced by $f(k(k+1))$ for any integer polynomial $f$.

* **Earlier work on 7.9.** Comment 1 on ProbXiv (17 August 2026) applies $q$-Lucas and reflects the index in a block of length $d$ for $f(X)=jX$. The same reflection preserves any integer polynomial phase in $k(k+1)$. This paper gives a common residue criterion and applies it also to the four congruences of 7.7.
* **7.9 and 7.7.** At a primitive $d$th root of unity, indices $k$ and $k^*\equiv-1-k \pmod d$ in the same block of length $d$ are paired. A ballot factor either vanishes at both, or (for a node with residue at least $d/2$) takes opposite values at them, while both weights agree. So the terms cancel when the total power is odd. A residue analysis shows that at every root of each modulus either some term-by-term vanishing condition or this cancellation applies. Four short tables handle 7.7, split by $\lfloor 6x\rfloor$ or $\lfloor 8x\rfloor$ with $x=(n\bmod d)/d$.
* **7.10.** At each root of the modulus, the phase $q^{jk(k+1)}$ is interpolated as a polynomial in $q^{-k}[k][k+1]$. This reduces the claim to the authors' own Theorem 1.2 at $j=0$, plus a check at the possible double roots. Theorem 1.1 follows from Theorem 1.2 through $q^{-2k}[2k+1]^2=1+2(1+q)X_k+(1-q)^2X_k^2$ with $X_k=q^{-k}[k][k+1]$.

The only imported result is Guo and Wang's Theorem 1.2 at $j=0$ (proved in their Sections 3 and 4).

## Reproduction

Run in this directory with Python 3.9 or later. Both programs use only the standard library and exact integers. Neither is needed for the proofs.

~~~sh
./verify.sh
~~~

This reruns the following and compares the output with the recorded transcripts (about two minutes).

~~~sh
python3 -I verify.py > actual.txt
diff -u verify.txt actual.txt
python3 -I second.py > actual2.txt
diff -u second.txt actual2.txt
~~~

[verify.py](verify.py) checks every finite residue statement used in the proofs over a range of orders $d$ (up to 700 for the 7.7 tables). For 7.9 the 432 cases use $1\le n\le12$, odd total exponent, both weights and $1\le r_i\le3$ when $m=1,2$ or $1\le r_i\le2$ when $m=3,4$. It checks the three conjectures as polynomial divisibilities for every $j\ge0$ at once, and runs negative controls that must fail. [second.py](second.py) shares no code with it. It uses $q$-Pascal recursion, the ratio form of the ballot numbers and full long division, at fixed weights including $f(X)=-3X$, $X^2-2X$ and $j>m$.

Build the paper with

~~~sh
tectonic -X compile main.tex
~~~
