# Weak quadratic tails and peak sizes for thin additive bases

[Preprint](erdos1192-tail.pdf) · [LaTeX source](main.tex) · [Finite checks](check.py) · [Expected output](check.txt)

This unrefereed paper continues the [earlier preprint](../erdos1192) on [Erdős Problem 1192](https://www.erdosproblems.com/1192). For a fixed order $r\ge3$ let $f(n)$ count ordered representations as a sum of $r$ elements, with repetitions allowed. Write $E(x)=\sum_{n\le x}f(n)^2$ and $M(x)=\max_{n\le x} f(n)$.

Theorem 1 gives thin bases with a uniform weak quadratic tail $\#\{n\le x:f(n)\ge u\}\ll_r x/u^2$ for every $u\ge1$. Two choices give the following simultaneous estimates, with one basis in each row.

| Choice | $E(x)/x$ | $\log M(x)$ |
|---|---|---|
| Smallest peak in this construction under the tail bound | $\asymp_r\sqrt{\log x}$ | $\asymp_r\sqrt{\log x}$ |
| Smallest mean square in this construction | $\asymp_r\log\log x$ | $\asymp_r(\log x)/\log\log x$ |

Intermediate choices are possible. The bases contain $O_r(x^{1/r})$ elements through $x$ and represent all sufficiently large integers by distinct elements. Proposition 5 gives matching restrictions for the iterated affine line construction. The question of linear energy for arbitrary bases of order $r\ge3$ remains open here.

## Prior work and scope

The [December Conjectures.io contribution](https://github.com/conjectures-io/conjectures-contribution/blob/5776e5243a4805741ecf07cd24d1a9d158c3aa6d/contributions/erdos-1192/da0f753c24cd3050928a0f61f595be5afc0a841ddcdcc5b2c66a3f57c95da24e/sources.md) proves the weak quadratic tail and gives a Fourier projection bound. See also [Cardi](https://github.com/devvv1337/mathematical-results/blob/main/erdos-1192/thin-bases/proof.pdf) and [MacKenzie](https://github.com/xyzzyy/erdos-1192). The earlier paper in this repository achieves the second row's upper bounds without the uniform tail conclusion.

The additional result here is the tradeoff with a uniform tail. A random assignment of balanced labels controls pairs of deficient tuples. Splitting the increments according to the number of labels gives a third moment on one part and a summable variance on the other. This permits closely spaced lifting primes and smaller peaks. Priority remains uncertain.

## Reproduction

Use Python 3.10 or newer and pdfLaTeX.

~~~sh
python3 -IB check.py > actual.txt
diff -u check.txt actual.txt
pdflatex -no-shell-escape -halt-on-error -jobname=erdos1192-tail main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos1192-tail main.tex
~~~

The program checks the repeated-index contribution at the first lift, the exact joint indicator moments in two small quotient models, the deficiency split for a repeated prime and the projection inequality in all three colors. The finite tests do not certify the asymptotic proof. OpenAI Codex assisted with development and checking. Independent human review and formal verification remain outstanding.
