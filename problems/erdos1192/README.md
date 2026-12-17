# Thin additive bases with two representation bounds

[Preprint](erdos1192.pdf) · [LaTeX source](main.tex) · [Finite checks](check.py) · [Expected output](check.txt)

This unrefereed preprint addresses [Erdős Problem 1192](https://www.erdosproblems.com/1192). Let $f(n)$ count ordered representations of $n$ by $r$ elements of a set of positive integers, with repetitions allowed. Write $E(x)=\sum_{n\le x}f(n)^2$ and $M(x)=\max_{n\le x}f(n)$.

For each fixed $r\ge3$ the proposed theorem gives two constructions. Each row concerns a single basis and asserts simultaneous bounds. Constants may depend on $r$.

| Basis | Bound on $E(x)$ | Bound on $M(x)$ |
|---|---|---|
| First | $O(x\log\log x)$ | $\exp(O(\log x/\log\log x))$ |
| Second | $O(x\log x/\log\log x)$ | $O((\log x)^{4r})$ |

Each basis contains $O(x^{1/r})$ elements up to $x$ and represents all sufficiently large integers using distinct elements. For the first basis, uniformly for $1\le q<2$, the sum of $f(n)^q$ through $x$ is $O(x(1+\log(1/(2-q))))$. The question of a linear bound for $E(x)$ at higher orders remains open here.

## Prior work

[Erdős's original question](https://users.renyi.hu/~p_erdos/1980-03.pdf#page=11) appears on page 99. [Ruzsa](https://doi.org/10.1007/BF01302934) established the linear bound at order two. See also [MacKenzie](https://github.com/xyzzyy/erdos-1192) and [Davis's comparison](https://itsdavis.com/solved-conjectures/results/erdos-1192-quadratic-energy/review/) for related constructions and obstructions.

The double logarithm and subquadratic estimates already appear in [Cardi's December preprint](https://github.com/devvv1337/mathematical-results/blob/main/erdos-1192/thin-bases/proof.pdf) and the December [Conjectures.io contribution on weak quadratic tails](https://github.com/conjectures-io/conjectures-contribution/blob/5776e5243a4805741ecf07cd24d1a9d158c3aa6d/contributions/erdos-1192/da0f753c24cd3050928a0f61f595be5afc0a841ddcdcc5b2c66a3f57c95da24e/sources.md). We draw on its Vandermonde method and multiplier averaging. The earlier construction has polynomial peaks from a single line at its final lift. The additional result here is control of the maximum together with the moment bounds. The proof separates directions by color, reuses labels, adds independent translations and estimates moments on arbitrary finite test sets. The test sets allow sums involving several scales. A full priority check remains outstanding.

## Reproduction and scope

Run the following commands from this directory using Python 3.10 or newer and pdfLaTeX.

~~~sh
python3 -IB check.py > actual.txt
diff -u check.txt actual.txt
pdflatex -no-shell-escape -halt-on-error -jobname=erdos1192 main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos1192 main.tex
~~~

The program checks the seed energy calculation for all 729 pairs of parent triples, coverage and the squared increment identity under a repeated prime, 208 small test-function moment inequalities and the transfer at all 112 multipliers of a prime modulus. It does not certify the asymptotic proof. OpenAI Codex assisted in development and checking. Independent peer review and formal verification remain outstanding.
