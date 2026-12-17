# An interval test for unit fractions without gcds

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Algorithmic result for interval tests · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:41:42Z · Original manuscript completed 2026-12-17T17:32:12Z

[Paper (PDF)](erdos-straus-packets.pdf) · [Source](main.tex) · [Reference tests](verify.py) · [Transcript](verify.txt)

The proposed algorithm decides Type I and Type II separately for every prime $N<p\le 2N$ and fixed $m\ge4$ in deterministic $N(\log N)^{O_m(1)}$ bit time and space. It addresses the computational question on [page 45 of Dahan](https://arxiv.org/pdf/2608.24035v2#page=45). **The Erdős–Straus conjecture remains open.** Fast tests on finite intervals give no guarantee that every prime passes.

## What changes

- The earlier [preprint 126](https://github.com/ZachL111/open-conjectures-public/tree/main/problems/erdos-straus-profile) used a gcd of an aggregate product and probed individual rows. This algorithm uses no gcd and no split of any product into smooth and rough parts. It groups the rows in pairs or triples and assigns the same candidate list to each row in a group.
- A modular iteration computes the maximum valuation among two or three primes without branching on which prime occurs. A binary product tree routes each group to the leaves where this maximum is positive. A dictionary returns entries with keys bounded coordinatewise by the key of a row product.
- Two progressions test actual unit-fraction witnesses on primes. There is no separate test of whether an individual candidate divides the polynomial row. The proof charges every false positive to a fixed divisor moment.

This is a proposed answer under an explicit reading of “without integer factorization.” It allows a prime sieve and coarse information about groups of primes dividing products. Neither prime-factor lists nor a smooth part are extracted to generate candidates. The tests need not conceal which primes divide the inputs. In particular, a residue or a successful witness may identify a factor. A reading that forbids even grouped prime information is outside the theorem.

## Reproduction

Use Python 3.9 or later with assertions enabled, and pdfLaTeX with Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-straus-packets main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-straus-packets main.tex
~~~

The script compares 12,440 grouped valuation calculations with direct valuations. It exercises the product trees, dictionary and progression tests on 24 intervals, verifies that all necessary candidates occur and compares marks to a search over ordered denominators. The Python dictionary emulates the sorted dictionary in the proof. Individual trial division in the independent checks falls outside the algorithm. The program is unsuitable for speed estimates.

## Sources and limits

- [Dahan, arXiv:2608.24035v2](https://arxiv.org/abs/2608.24035v2) gives the question in Section 7. [Pomerance and Weingartner](https://math.dartmouth.edu/~carlp/ESS-ExceptionsV8.pdf) supply the congruences and parameter bounds in Corollaries 2.2 and 2.4 and Lemma 7.4.
- [Nano-AI, 14 December 2026](https://github.com/Nano-AI/erdos-straus/blob/52d6a9f45ddc15d69f196591eac1a9c38b583b56/article/interval-sieve.tex) already gives a quasi-linear enumeration for the classical numerator. Its Section 2 explicitly permits selective batch factorization. Product and remainder trees are classical, as in [Bernstein’s notes](https://swc-math.github.io/aws/2006/06BernsteinNotes.pdf).
- The search covered arXiv, web results and GitHub code using Dahan, quasi-linear, interval sieve, Erdős–Straus and factorization-free search terms. I found no matching prior calculation of the grouped maxima in an interval algorithm. No priority claim follows from this search. The mathematical proof and the interpretation of the restriction need independent review.

OpenAI Codex assisted in developing the proof, writing the code and preparing the paper. Independent review and priority checks remain open.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
