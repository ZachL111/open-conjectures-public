# Wallisch’s equality question for odd primitive nondeficient integers

[Paper (PDF)](wallisch.pdf) · [Complete proof](proof.md) · [Source and referee audit](audit.md) · [Verification](verification.txt) · [Second enumeration](replay.txt)

**Verdict — Proved in the manuscript.** Checked internally on 15 December 2026. The open-status search on that date found no earlier answer to the equality question. Independent expert review is pending.

## Question

Pascal Wallisch, [Products of Geometric Sums and Prime Exponents in Odd Primitive Nondeficient Numbers](https://arxiv.org/abs/2612.17714), version 1, 8 December 2026. The question on [page 13, §7](https://arxiv.org/pdf/2612.17714v1#page=13) reads

> Must every odd primitive nondeficient integer attaining equality be semiperfect?

Here $\sigma(n)$ is the sum of the positive divisors and $\tau(n)$ their number. An integer $N$ is primitive nondeficient if $\sigma(N)\ge2N$ and every proper divisor $d$ satisfies $\sigma(d)<2d$. It is semiperfect if a set of distinct positive proper divisors sums to $N$.

For $p$ prime, write $N=p^aM$ with $a\ge1$ and $p\nmid M$. [Theorem B, p. 2](https://arxiv.org/pdf/2612.17714v1#page=2) gives $a+1\le\tau(M)$ for odd primitive nondeficient $N$. Equality means that the prime power and its cofactor have the same number of divisors.

## Answer

**Yes.** The three examples Wallisch listed through $10^8$ are the entire equality case. In each row, omitting the two indicated divisors leaves a sum of $N$ because the proper divisors total $N+\sigma(N)-2N$.

| $N$ | Factorization | $a+1=\tau(M)$ | Divisors summing to $\sigma(N)-2N$ |
|---:|---|---:|---:|
| 945 | $3^3\cdot5\cdot7$ | 4 | $3+27$ |
| 78,975 | $3^5\cdot5^2\cdot13$ | 6 | $1+25$ |
| 6,375,105 | $3^7\cdot5\cdot11\cdot53$ | 8 | $45+2385$ |

The paper classifies the larger range $3(a+1)\ge2\tau(M)$ without an upper bound on the integer, its prime factors or their exponents. Exactly fifteen pairs $(N,p)$ qualify. All have $p=3$, all are abundant, and all are semiperfect. The largest integer on the list is $5402867452610143734405$.

Consequently any least odd weird number, and also any odd perfect number, would satisfy

$$
3(a+1)^2<2\tau(N)
$$

at every exact prime power $p^a$ dividing it. This leaves [Erdős 470(i)](https://www.erdosproblems.com/470) open. For example, the inequality allows every squarefree factorization with at least three distinct primes.

## Why the classification requires a further argument

Wallisch’s first-crossing theorem controls products of geometric sums. His argument bounds how large one exponent can be. To classify integers near the bound, we apply a reduced-numerator inequality after each successive prime power and deduce a lower bound for the prime at each remaining position. From the third position onward the bounds more than double at each step. This limits the total contribution of arbitrarily many further primes. Another estimate treats whole ranges of bases and all exponents above a given value at once. These bounds make an exhaustive calculation possible. The [audit](audit.md) describes what is inherited from earlier work and what the calculation proves.

## Reproduction

Run in this directory with Python 3.9 or later. Both programs use the standard library. The finite exhaustion is part of the proof.

~~~sh
python3 -I verify.py > actual.txt
diff -u verification.txt actual.txt
python3 -I replay.py > second.txt
diff -u replay.txt second.txt
~~~

[verify.py](verify.py) checks the classification and supplies explicit sums. [replay.py](replay.py) performs another enumeration and compares the final tuples with the recorded results. In the second output the ordering of tied counters can depend on the Python version.

Build the paper from [main.tex](main.tex) and [proof.tex](proof.tex) by running the following command twice.

~~~sh
pdflatex -interaction=nonstopmode -halt-on-error -jobname=wallisch main.tex
~~~
