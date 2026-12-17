# A factorization-free batch test for the Erdős–Straus equation

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Batch algorithms for the Erdős–Straus equation · Unrefereed preprint · Version 1**  
Published 2026-12-17T16:55:56Z · Original manuscript completed 2026-12-17T16:10:59Z

[Paper (PDF)](erdos-straus-forms.pdf) · [Source](main.tex) · [Batch checks](verify.py) · [Output](verify.txt) · [Bilinear checks](bilinear.py) · [Output](bilinear.txt)

For fixed $m\ge4$ the proposed algorithms determine which primes $N<p\le2N$ admit a decomposition of $m/p$ into three positive unit fractions. They generate congruence witnesses without a prime factorization of the polynomial values or the auxiliary moduli. The two exponents in the paper are bounds on total work for an interval. **The Erdős–Straus conjecture remains open.**

| Result | Method | Status |
|---|---|---|
| Theorem 1, $O_m(N^{5/4})$ arithmetic operations when extended gcd and integer square root cost one | Reduced forms generate quadratic roots at all needed moduli | Analytic proof with a small reference implementation |
| Theorem 4, $O_m(N^{6/5}(\log N)^{O(1)})$ elementary arithmetic operations | Fix two vectors first and report integral form coefficients satisfying a linear equation | Analytic proof with checks of the bilinear reduction and floor sums |

## Reproduction

Use Python 3.9 or newer, without optimization flags. Build the PDF twice using TeX Live with Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
python3 -I bilinear.py | diff -u bilinear.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-straus-forms main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-straus-forms main.tex
~~~

The first script compares each set of admissible triples with direct trial division, then checks both marks separately against an ordered denominator search. It covers 25 pairs of numerator and interval size. The diagnostic routines use additional memory and trial division. They are outside the algorithms’ cost bounds. The second script checks 95,220 signed floor sums and compares the bilinear conditions with every admissible middle-range triple in 12 small cases. It loops over reduced forms directly for these comparisons. The fast polygon reporting step in Lemma 5 is given as a mathematical algorithm only.

## Attempt at a universal argument

The original objective was to force at least one successful mark at *each* prime. The two congruence criteria also show where a finite covering argument stops. Here is the obstruction in their parameters, a form of the classical square-class obstruction.

Fix $B\ge1$ and put $L=4\operatorname{lcm}(1,\ldots,B)$. Take a prime $p\equiv1\pmod L$. Dirichlet's theorem gives infinitely many such primes. For $m=4$ a Type II witness with $uv\le B$ would need $e\equiv-1\pmod{4uv}$, impossible since $1\le e\le u+v\le 2uv$. A Type I witness with $ud\le B$ would require $f\equiv-1\pmod{4ud}$ and $f\mid4u^2d+1$. Hence $f>1$ is odd, coprime to $d$, and $(2ud)^2\equiv-d\pmod f$. But the Jacobi symbol of $-d$ modulo $f$ is $-1$. Indeed $f\equiv3\pmod4$, each odd prime $r\mid d$ has $(r/f)=1$ by reciprocity and $f\equiv-1\pmod r$, and if $2\mid d$ then $f\equiv-1\pmod8$. This contradiction applies to either choice of divisor of $4u^2d+1$.

Consequently the products controlling both searches must grow on these prime progressions. The reduced-form argument enumerates the remaining region efficiently but supplies no pointwise lower bound for the number of successful marks. The other open gap is reducing the interval cost to quasi-linear time. In the second method, the competing costs near $d=N^{2/5}$ are the number of quadratic roots searched and the number of vector pairs. Improving only one side leaves the other at the same exponent.

## Priority review

- [Nano-AI’s interval sieve](https://github.com/Nano-AI/erdos-straus/blob/52d6a9f45ddc15d69f196591eac1a9c38b583b56/article/interval-sieve.tex) obtains a quasi-linear bound by selective batch factorization. Here the algorithms avoid that operation.

- [Dahan, arXiv:2608.24035v2](https://arxiv.org/pdf/2608.24035v2), Algorithm 3, Theorems 3.20–3.21 and p. 45, gives the Type II pass, the fixed-$u$ Type I scan, a hybrid cost $O(N^2\log^2 N\exp(-c(\log N)^{2/3}))$ for $m=4$, and the question of a quasi-linear Type I pass. This draft improves the exponent in that analysis. It does not establish a fastest-known implementation.
- [Pomerance and Weingartner](https://math.dartmouth.edu/~carlp/ESS-ExceptionsV8.pdf), Corollaries 2.2 and 2.4 and Lemma 7.4, supply the congruence criteria and range used throughout. Their numbering puts Type I in Corollary 2.2.
- The relation between roots of a quadratic congruence and positive binary quadratic forms, reduction by a shortest vector, and Euclidean floor sums are classical. The proposed contribution concerns the enumeration order and its amortized cost for this family of congruences.

The search covered papers and GitHub code combining Erdős–Straus, Dahan, factorization-free, Type I, interval or batch algorithms, quasi-linear time, unit fractions, and binary quadratic forms. I did not locate these two bounds in the results inspected. Different terminology or recent unindexed work could conceal overlap. The result awaits independent mathematical and priority review.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
