# Fixed differences via periodic corrections

2026-12-15. Working derivation. Put
$$
N_c(q)=[x^c]\prod_{j=1}^k(1-q^{2j-1}x^2)(1+q^j x),\qquad
D_k(q)=\prod_{j=2}^k(1-q^j).
$$
The first difference at $t$ equals $\sum_{c\le t/n}[q^{t-cn}]N_c/D_k$ when $n>0$. For each fixed $k$ use polynomial division and partial fractions at cyclotomic powers to obtain a lower bound
$$
[q^v]N_c/D_k\ge P_c(v)\qquad(v\ge0)
$$
with $\deg P_c\le k-2$. The polynomial part of the rational function after division is finite and can be bounded by its minimum coefficient or zero. For $d=1,\dots,k$ define $h_d=\lfloor k/d\rfloor$ except $h_1=k-1$, and use $\Phi_1=1-q$ for the sign. Write the proper fraction at $\Phi_d^{h_d}$ with denominator $(1-q^d)^{h_d}$ instead. For each residue mod $d$ the resulting coefficient is an exact polynomial in $v$ of degree at most $h_d-1$. To avoid the large period $\operatorname{lcm}(1,\dots,k)$, take the minimum coefficient separately for each power of $v$ among those $d$ polynomials, then sum the bounds over $d$. All terms through degrees above $\lfloor k/2\rfloor-1$ remain exact.

For $n\ge k^2$ split $0\le t\le3kn/2$ into shells $t=sn+r$ with $0\le r\le\delta n$, $s=1,\dots,\lceil 3k/2\rceil-1$, $\delta=\min(1,3k/2-s)$. The initial range $t<n$ has nonnegative coefficients directly. At a common endpoint use the later shell, except for the exact center of this range, where one may instead use the next test. Set $x=r/\delta$, $y=n-x$, and consider
$$
\sum_{c=0}^s P_c((s-c)(x+y)+\delta x)
=\sum_{j=0}^{k-2} H_j(x,y)
$$
in homogeneous components. For $d=k-2$ define $A_{j,i}=[x^iy^{d-i}](x+y)^{d-j}H_j(x,y)$. If at some $n_0\ge k^2$ the descending Horner evaluation of each polynomial $\sum_j A_{j,i}n^j$ has nonnegative partial values, the same holds for every $n\ge n_0$ by induction. Multiplying by $(x/n)^i(y/n)^{d-i}$ and summing proves positivity on the whole shell.

Finally for $3kn/2\le t\le D/2$ put $R=2t-3kn\in[0,k^2]$. Test the same Horner criterion on $\sum_{c=0}^{\lfloor 3k/2\rfloor}P_c(((3k-2c)n+R)/2)$ for every integral $R$. If $k$ is odd, $n=k^2$, and $R=k^2$ there can be an extra term with argument zero. Its numerator has zero constant term. These steps bound the required $n$ independently of the full period.

## Removing the quadratic threshold

The program now uses a stronger version than the one just described. It keeps $n>0$ arbitrary and accounts explicitly for the previously omitted terms $c>3k/2$ on the central range. For every such term $0\le t-cn\le\lfloor k^2/2\rfloor$ whenever it contributes. Replacing all minus signs in the numerator by plus signs and using cumulative coefficient sums gives a uniform total bound for the absolute error
$$
R_k=[q^{\lfloor k^2/2\rfloor}]\prod_{j=1}^k
\frac{(1+q^{2j-1})(1+q^j)}{1-q^j}.
$$
The missing denominator $1-q$ is inserted to give cumulative sums. Subtract this amount from the central polynomial's constant term before testing the Horner criterion. For $k$ odd the last short shell has $\delta=1/2$. This test works for all $n\ge57$ and $5\le k\le49$. Smaller $n$ pass an exact calculation with the three predicted exceptions.

### Details of the integer algorithm

The function `components` in `fixed.py` expands the product for $N_c$ through $c=\lfloor 3k/2\rfloor$ and forms $D_k$. For each $d$ put $b=\Phi_d^{h_d}$ and $E=D_k/b$. Inverting $E$ first modulo $\Phi_d$ uses the product of $E(q^j)$ over units $j\bmod d$ other than 1. Multiplication by $E$ makes this a constant modulo $\Phi_d$, the product over all primitive roots. At $d=1$ simply use the inverse of the constant $E(1)$. Lift the inverse by replacing $w$ with $w(2-Ew)$ modulo successively doubled powers of $\Phi_d$, stopping at exponent $h_d$. All rational coefficients use one denominator. The program explicitly verifies $Ew=1\bmod b$.

The contribution at this cyclotomic factor is
$$
\frac{N_c w\bmod b}{b}
=\frac{\sum_{a=0}^{dh_d-1}z_a q^a}{(1-q^d)^{h_d}}.
$$
Indeed subtraction cancels the pole at all roots of this $b$ without changing the principal parts at other roots. After subtracting every such proper fraction and the polynomial quotient, the remaining polynomial tends to zero at infinity. For a given $v\bmod d$, only $a\equiv v\bmod d$ contribute. Their individual contribution is
$$
z_a\frac{\prod_{j=1}^{h_d-1}(v-a+jd)}{d^{h_d-1}(h_d-1)!},
$$
including when $v<a$ since one factor is then zero. This yields the scaled integer lower polynomials described above.

For the shell computation the coefficient $A_{j,i}$ can be evaluated by expanding in powers of $\delta x$ first. If $p_{cj}=[v^j]P_c(v)$, use
$$
A_{j,i}=\sum_{e=0}^{\min(i,j)}
\binom{d-e}{i-e}\binom je\delta^e
\sum_{c=0}^s p_{cj}(s-c)^{j-e},\qquad d=k-2 .
$$
Multiplication by $2^d$ and the common denominator suffices. The corresponding central calculation expands the same powers binomially in $n$ and $R$, subtracting the scaled $R_k$ only at degree zero. A polynomial that is identically zero passes every threshold. Otherwise a positive leading coefficient is required, and doubling followed by bisection finds the least positive integer for the Horner test. The program prints the largest threshold per $k$ and a shell and index attaining it, using $-1$ for the central check.

### Small differences

For $k=0$ the answer is 1. For $k=1$ the polynomial $[2n+1](1+q^{n+1})$ is unimodal by overlapping the two intervals. For $2\le k\le4$ we use exact residues. Set $T=16$, $L=\operatorname{lcm}(1,\dots,k)$. The script `small.py` also checks the degree condition
$$
\max_{c\le3k/2}\deg N_c-\deg D_k+\epsilon<T
$$
where $\epsilon$ is 1 for the test after multiplication by $1+q$ and 0 otherwise. Thus the polynomial quotient for $N_c(1+q)^\epsilon/D_k$ vanishes at indices at least $T$. The argument above shows that its full coefficient on each residue modulo $L$ after that cutoff is polynomial in the index of degree at most $k-2$.

Take $n\ge T$. For a shell use $x=r$, $y=n-r/\delta$. Both are nonnegative integers. Split each coordinate into singletons below $T$ and progressions $b+Li$ with $T\le b<T+L$, $i\ge0$. Ignore rectangles lying entirely below $n=T$. On each rectangle every argument $t-cn=(s-c)n+x$ in the sum through $c=s$ either is constant or is at least $T$ with fixed residue. The endpoint $t=(s+1)n$ has only a possible additional zero contribution since $N_{s+1}(0)=0$. Consequently the whole coefficient is polynomial in the two progression indices of total degree at most $k-2$. The program checks its mixed forward differences at the origin for every total order at most $k-2$. Their nonnegativity suffices since they are the coefficients in the basis $\binom{i}{a}\binom{j}{b}$ by the finite Newton expansion, obtained from the binomial difference rule.

On the central interval use $n=b+2Li$ with $T\le b<T+2L$ and all $R$ of the required parity between 0 and $k^2$. Here $T\ge k^2$ excludes omitted terms as in the first derivation. The arguments with positive slope are at least $T$ except possibly at odd $k$ and $c=\lfloor3k/2\rfloor$, where the minimum is $T/2$. For $k=3$ the latter minimum 8 exceeds $\deg N_4-\deg D_3$, since $\deg N_4\le12$ and $\deg D_3=5$. The same finite-difference criterion in one variable applies. For $k=2$ and even $n$ test the original coefficients. For all $n$ at $k=2$ also test the coefficients after multiplying by $1+q$. The degree $D$ is then even before multiplication, so the cutoff stays $\lfloor D/2\rfloor$. For odd $n\ge16$ the unmodified first difference at $3n+2$ is $-1$ by the same central computation, which has degree zero in the progression index. The direct computation handles $0\le n<16$.

The function `row` obtains the exact first differences by multiplying in the numerator factors in descending coefficient order and dividing by each $1-q^j$, $j\ge2$, in ascending order. The optional multiplication by $1+q$ is done last. The same routine checks the $45\cdot57$ pairs in the required finite range for $5\le k\le49$, including the effect of $1+q$ at all three failures.

Run `python3 -B small.py` and `python3 -B fixed.py 5 49` with Python 3.9 or newer. These programs were derived here using elementary partial fractions and finite differences.
