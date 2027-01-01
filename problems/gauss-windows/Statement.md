# Uniform second moment on integer-radius intervals

Let $J$ consist of $H$ consecutive integers in $[T,2T]$. Use the closed disk and put

$$
Y_n=\frac{\#\{(a,b)\in\mathbb Z^2:a^2+b^2\le n^2\}-\pi n^2}{\sqrt n}.
$$

Write $r_2(k)$ for the number of signed, ordered representations of $k$ as a sum of two squares. Define

$$
\mu_2=\frac{1}{2\pi^2}\left[\left(\sum_{j\ge 1}\frac{r_2(j^2)}{j^{3/2}}\right)^2+
\sum_{\substack{k\ge 1\\ k\text{ nonsquare}}}\frac{r_2(k)^2}{k^{3/2}}\right].
$$

**Theorem 1.** For $Q=\sqrt T$ put $B=\min(H,Q)\log Q/(Q(\log\log Q)^2)$. Uniformly in $J$ for sufficiently large $T$ and $B\ge1$,

$$
\frac{1}{H}\sum_{n\in J}Y_n^2=\mu_2+O(B^{-1/3}).
$$

At $H=\lfloor\sqrt T\rfloor$ the error is $O(((\log\log T)^2/\log T)^{1/3})$. More generally convergence holds whenever $H\log T/(\sqrt T(\log\log T)^2)\to\infty$.

[Proof](gauss-windows.pdf) · [Source](main.tex)
