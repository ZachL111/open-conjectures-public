# Exact supersaturation for Eventown

For $n\ge1$ and $0\le M\le2^{n-1}$ let $E_n(M)$ be the minimum number of unordered pairs of distinct sets with odd intersection in a family of $M$ distinct even subsets of $[n]$. Let $R=2^{\lfloor n/2\rfloor}$, and let $b=1$ for odd $n$ and $b=2$ for even $n$.

**Theorem 1.** For $n\ge3$ and $M\ge b$, write $M=b+\ell(R-b)+a$ with integers $\ell\ge0$ and $0\le a<R-b$. Then
$$
E_n(M)=\frac{\ell(\ell-1)R(R-b)}4+\frac{\ell R a}2.
$$
In the remaining cases $E_n(M)=0$.

In particular $E_n(R+s)=Rs/2$ for $0\le s\le R-b$ whenever these sizes are feasible. This implies [O'Neill's Conjecture 1](https://arxiv.org/pdf/2109.09925#page=2).

## Intermediate statements

**Lemma 2.** Let $W$ be the Walsh matrix $W_{xy}=(-1)^{x\cdot y}$ on $\mathbf F_2^j$, $N=2^j$, and let $r$ be a positive divisor of $N$. If $h\in W\mathbf Z^N+r\mathbf Z^N$, $\|h\|_\infty\le r/2$ and $\|h\|_2^2<Nr/2$, then $h\in W\mathbf Z^N$.

**Theorem 3.** Let $H_{xy}=(-1)^{[x,y]}$ for a nondegenerate alternating form on a $2d$-dimensional vector space over $\mathbf F_2$, and put $q=2^d$. If $f$ is any integer-valued function on this space and $a\in\{0,\ldots,q-1\}$ represents its sum modulo $q$, then
$$
q\|f\|_2^2-\langle f,Hf\rangle\ge a(q-a).
$$

**Proposition 4.** Assume $q\ge2$. For weights $0\le p_x\le1$ of total $m\ge1$, write $m=1+\ell(q-1)+t$ with $\ell$ integral and $0\le t<q-1$ real. The sum of $p_xp_y$ over unordered pairs with $[x,y]=1$ is at least
$$
\frac{\ell(\ell-1)q(q-1)}4+\frac{\ell qt}2.
$$
For $m<1$ the lower bound is zero.
