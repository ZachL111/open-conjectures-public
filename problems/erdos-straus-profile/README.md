# Quasi-linear interval tests for unit fractions

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Algorithmic result for Type I and Type II tests · Unrefereed preprint · Version 1**  
Published 2026-12-17T17:29:56Z · Original manuscript completed 2026-12-17T17:11:29Z

[Paper (PDF)](erdos-straus-profile.pdf) · [Source](main.tex) · [Reference tests](verify.py) · [Transcript](verify.txt)

For each fixed $m\ge4$, the paper proposes deterministic $N(\log N)^{O_m(1)}$ bit time and space to mark Type I and Type II decompositions of $m/p$ for primes $N<p\le2N$. It does not show that every prime is marked when $m=4$. **The Erdős–Straus conjecture remains open.**

## What information the algorithm uses

For Type I, group primes through the candidate bound into pairs or triples. A dictionary key records tests for whether some prime in selected groups divides a number to at least a given power. All candidate pairs are determined from these coarse tests before checking individual divisibilities. A divisor found at the last stage is never used to generate further candidates.

The bit tests require one global split of the product of the input rows into its smooth and rough parts via a gcd. They require no individual gcd between a row and an auxiliary product. The dictionary also avoids constructing a prime factorization of each candidate. The final direct checks can of course succeed on prime candidates. The handling of “without integer factorization” in [Dahan's question, p. 45](https://arxiv.org/pdf/2608.24035v2#page=45) matters here. The procedure avoids full or partial prime decompositions as intermediate data. The paper leaves open any stronger reading forbidding grouped information or the aggregate split itself.

## Reproduction

Use Python 3.9 or later with assertions enabled, and pdfLaTeX with Latin Modern.

~~~sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-straus-profile main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=erdos-straus-profile main.tex
~~~

The script implements the aggregate gcd, common test products, balanced remainder trees, dictionary traversal, and Type I marks for sixteen small parameter choices. It omits duplicate and empty tests and stops adding moduli once a single one separates all current group prefixes. The script checks the resulting divisors by direct trial division and both types of marks by an independent search through ordered unit-fraction denominators. Its Type II pass is deliberately elementary. The comparison and checking code falls outside the cost bound. The logarithmic powers in the theoretical algorithm are large and the script is unsuitable for performance comparisons.

## Sources and priority

- [Dahan, arXiv:2608.24035v2](https://arxiv.org/abs/2608.24035v2) gives an interval algorithm and asks the complexity question in Section 7.
- [Pomerance and Weingartner](https://math.dartmouth.edu/~carlp/ESS-ExceptionsV8.pdf), Corollaries 2.2 and 2.4 and Lemma 7.4, give the underlying congruences and ranges.
- [Nano-AI interval paper](https://github.com/Nano-AI/erdos-straus/blob/52d6a9f45ddc15d69f196591eac1a9c38b583b56/article/interval-sieve.tex) and [scope note](https://github.com/Nano-AI/erdos-straus/blob/52d6a9f45ddc15d69f196591eac1a9c38b583b56/research/interval.md) give an earlier quasi-linear method via selective batch extraction of prime divisors. They enumerate and count solutions in their target classes. Here the goal is decision for fixed $m$ with the explicit restrictions on intermediate factor data in Theorem 1.
- Product and remainder trees are classical, as in [Bernstein's notes](https://swc-math.github.io/aws/2006/06BernsteinNotes.pdf). The separating residue tests follow the construction in [Eppstein, Goodrich and Hirschberg](https://ics.uci.edu/~goodrich/pubs/C-107.pdf). The proposed application combines grouped valuation tests with a dictionary traversed by containment and an elementary divisor-moment estimate.
- The web, arXiv and GitHub searches included Erdős–Straus and spelling variants, Dahan, Type I, quasi-linear, factorization-free, group testing, batch divisibility and interval sieve. Direct code searches found the Nano-AI draft. Some direct commit searches were rate-limited. No assertion of priority or optimality follows from the search.

The mathematical argument and the intended interpretation of Dahan's question should both be reviewed before the result is presented as a resolution.

OpenAI Codex assisted in developing the proof, writing the code and preparing the paper. Independent review and priority checks remain open.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
