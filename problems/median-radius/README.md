# Local descent for weighted centers of median graphs

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Proposed characterization and bounds · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:56:12Z · Original manuscript completed 2026-12-17T10:27:47Z

[Paper (PDF)](median-radius.pdf) · [LaTeX](main.tex) · [Sources and novelty search](sources.md) · [Verifier](verify.py) · [Expected output](verify.txt)

A center minimizes the largest weighted distance from a vertex to the sites of a graph. How far might a search have to go before finding a strictly better vertex? [Ducoffe’s Open Problem 2](https://ems.press/content/serial-article-files/53603#page=20) asks for a characterization of median graphs where a specified search radius always works. The [Evidence Press preprint](https://evidencepress.org/releases/median-radius-obstructions/) already showed that a radius proportional to the cube dimension can fail.

This preprint proposes an interval characterization and determines the worst possible distance $P(d)$ in cube dimension at most $d$ up to a subexponential factor. It permits nonnegative multiplicative weights of finite support, including on infinite median graphs. The same worst distance occurs for ordinary eccentricity on finite graphs.

| Result | Where to check |
|---|---|
| For fixed $p$, a finite list of forbidden interval types characterizes exactly when radius $p$ works. Only two ranks of each interval need testing. | Theorem 2, pp. 2–3 |
| A median graph has a finite uniform search radius over all finitely supported profiles exactly when its cube dimension is finite. | Cube argument, p. 3, and Theorem 4 |
| The maximum is exactly the value of an integer optimization over boxes. Realizing examples need only a grid and paths at its corners. | Theorem 3, pp. 3–4 |
| $\log_2 P(d)=\tfrac12d\log_2d-d+o(d)$, using the sign-cube circuit construction of Kuhlmann, Oertel and Wengiel. | Theorem 4, pp. 4–5 |
| $P(1),\ldots,P(5)$ are $1,2,4,8,16$ respectively. | Section 5, p. 6, and the verifier |

## What to check first

In Theorem 3 an interval of a median graph can have additional order constraints connecting its chains. A point chosen independently on each chain may violate them. Exchanging a chosen element with an unchosen predecessor preserves its distance from the origin and never increases its distance to any ideal. This gives the upper bound for arbitrary intervals. In the reverse direction, opposite sign rows preserve ties exactly. Using a different path length at each corner enforces every such tie for ordinary eccentricity.

The sharp linear term in the logarithm uses [a recent preprint, pp. 9–10](https://arxiv.org/pdf/2611.14140#page=10). Its probabilistic proof has not been independently verified here. The interval test, box formula, determinant upper bound and small-dimensional values do not depend on that probabilistic result.

## Reproduce

With Python 3.9 or newer and a POSIX shell with `diff`, run the following in this directory. Only the standard library is needed.

```sh
python3 verify.py | diff -u verify.txt -
```

The script tests 5,231 posets compatible with a specified linear order on up to six elements and all 320,866 corresponding subsets. It compares the sign test with grid distances at 3,885 points. It enumerates the bounded instances from Section 5 through dimension five and checks the maxima again through dimension four without sorting the candidate moves or grouping them by signs. Finally, it constructs one graph in each dimension and computes the first strict improvement by breadth-first search from every vertex. These finite checks rely on the mathematical reduction for completeness.

Rebuild the paper with a standard TeX Live installation including Latin Modern.

```sh
pdflatex -interaction=nonstopmode -halt-on-error -jobname=median-radius main.tex
pdflatex -interaction=nonstopmode -halt-on-error -jobname=median-radius main.tex
```

AI-assisted preprint prepared with Codex. No external review or formal verification. The search did not establish priority.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
