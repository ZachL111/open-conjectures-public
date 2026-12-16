# The second interior index

2026-12-15 · Candidate proof for $\min(k,l)=2$ in [Rodelet–Causse and Tevlin, Conjecture 2](https://arxiv.org/pdf/2505.09821#page=24). This is a partial result on the full conjecture.

Use the notation and the [Gaussian expansion](README.md). It suffices to handle $k=2\le l$ by reflection. In the expansion $t\le4$, $P\le d\le4-t$, $P+V\le2t$ and $P\equiv V\pmod2$. We may interchange $P,V$ in (A) to put $P\le V$. We may also ignore $2y+1\ge (V-P)/2$ and $(P,V)=(0,2t)$ by the two cases proved there. The lower indices of the Gaussians sum to $(P+V)/2+2y$, so $2y\ge(P+V)/2$ makes the next row zero. The remaining $(t,P,V,2y)$ are exactly

$$
(3,1,5,0),\quad (4,0,4,0),\quad (4,0,6,0).
$$

This short enumeration is reproduced by `python3 edge2.py`. We prove all three comparisons for every $m\ge0$.

## The third diagonal

Let $C=G(2m,m)/[m+1]$. It has nonnegative coefficients by [Stucky, Theorem 1.2 and following remark](https://arxiv.org/pdf/1812.04578#page=2) for $m\ge1$, and $C=1$ at zero. Use $T_0=[m+1]C$, $T_1=[2]C$ and $[m+3]T_3=(1+q^3)[5]T_2$. Summing the two surviving terms on each side gives

$$
\begin{aligned}
A_0-A_1
&=\big(2G(5,2)-[5]\big)T_1T_2-T_0T_3 \\
&= C\big([5](q+2q^2+q^3)T_2+q^{m+1}[2]T_3\big)\succeq0.
\end{aligned}
$$

Here $G(5,2)=[5](1+q^2)$.

## The fourth diagonal

Put $X=A_0=G(V,V/2)T_2^2$ and $Y=A_1=G(V,V/2+2)T_1T_3$. These are nonnegative symmetric unimodal polynomials by [Qin, Theorem 1.1](https://arxiv.org/pdf/2611.38062#page=2) for the $T_i$ and [Gaussian unimodality](https://doi.org/10.1016/0097-3165(90)90018-R), using closure under products. Their degrees differ by two. The identity $[m+i]T_i=(1+q^i)[2i-1]T_{i-1}$ yields

$$
\frac X Y=\frac{[m+3]}{[m+2]} B,\qquad
B=\begin{cases}
G(4,2)^2/((1+q^3)[5])& V=4,\\
(1+q^2)^2/(1+q^3)& V=6.
\end{cases}
$$

In both cases $K=(B-1)/(1-q)$ has nonnegative formal coefficients. To check by multiplication, $K=U/(1-q^a)$ where the following lists give the coefficients of $U$ from exponent zero to $a$.

- For $V=4$, $a=30$ and the list is `0 1 4 4 5 1 1 0 4 5 5 1 0 0 5 5 5 0 0 1 5 5 4 0 1 1 5 4 4 1 1`.
- For $V=6$, $a=6$ and the list is `0 0 2 1 2 0 1`.

Write $h=m+2$. Splitting at the common expression $X[h]/[h+1]=YB$ gives

$$
\begin{aligned}
X-Y &= (1-q)X\frac{q^h}{1-q^{h+1}}+(1-q)Y K,\\
X-q^2 Y &= (1-q)X\frac{1}{1-q^{h+1}}+q(1-q)Y (K+1).
\end{aligned}
$$

Both have nonnegative coefficients up through $\lfloor\deg Y/2\rfloor$ by unimodality. They are reversals in degree $\deg X$, hence this compares the high coefficients as well. On the intervening indices the coefficients of $X$ dominate its coefficient at $\lfloor\deg Y/2\rfloor$ and therefore the maximum of $Y$. This proves (A) in the remaining cases and concludes the proof for $k=2$.

## Record

The enumeration, third-diagonal regrouping and periodic kernels were derived during this investigation. The final split extends the lead researcher's two-ratio argument. The script `edge2.py` checks the kernels and rational simplifications by exact polynomial multiplication. It passed on 2026-12-15. The proof does not assume Conjecture 1. Searches for super q-Narayana log-concavity, Conjecture 2 and the $k=2$ specialization turned up no known resolution of this case. [Zeng, Remark 9.17](https://arxiv.org/pdf/2610.28691) discusses the different Conjecture 3. Priority remains uncertain.
