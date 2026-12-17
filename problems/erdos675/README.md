# A quantitative sieve for squarefree returns

[Preprint](erdos675.pdf) · [Source](main.tex) · [Finite checks](checks.py)

**17 December 2026 · Candidate quantitative result for [Erdős 675(iii)](https://www.erdosproblems.com/675) and [1102](https://www.erdosproblems.com/1102).** Let $T_r(N)$ be the first positive shift that repeats exactly the first $N$ membership indicators of the integers free of prime $r$th powers. For each fixed integer $r\ge2$, we obtain

$$\limsup_{N\to\infty}\frac{\log T_r(N)}{N^{1/r}}\le\frac{r^2}{r-1}\left(\frac{2}{\zeta(r)}\right)^{1/r}.$$

At $r=2$ the constant is $8\sqrt3/\pi$. The square-root upper scale was already known. The paper gives an explicit constant and counts shifts in a specified arithmetic progression, including shorter intervals. A corollary gives the sufficient condition $\limsup_j (\log a_j)/\sqrt{j}>4\sqrt2$ for property $Q$ of an admissible sequence.

The paper identifies earlier arguments by Ho, van Doorn and Tao, Philip How, Roy van Rijn and Letian Cheng. The sharp first-return asymptotic remains open.

Run `python3 -IB checks.py | diff -u checks.txt -` with Python 3.10 or later. The checks test both polynomial inequalities and their averages on finite probability spaces. The asymptotic bounds rely on the written proof. No formal verification or independent human review is claimed.
