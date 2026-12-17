# The sharp inverse-root correction in Tusnády’s binomial coupling

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate solution of the corrected statement · Unrefereed preprint · Version 1**  
Published 2026-12-17T11:35:22Z · Original manuscript completed 2026-12-17T11:09:12Z

[Paper](tusnady.pdf) · [LaTeX source](main.tex) · [Proof in Markdown](proof.md) · [Prior work and search record](sources.md)

The proposed sharp uniform error for the nonlinear Gaussian approximation of a Rademacher sum is between **1.1035972832220** and **1.1035972832222**. The worst upper-tail jump occurs uniquely at ten successes in ten trials. The argument also covers odd sample sizes and gives a uniform limit for the original authors’ discrepancy curves.

The [printed conjecture](https://arxiv.org/html/1110.3627v3#S1.E1) has a centering error. Section 1 explains why its literal form fails and derives the intended centering from the [authors’ program](https://arxiv.org/html/1110.3627v3#S4).

## Reproduce the finite part of the proof

The analytic proof covers all sample sizes from 100 onward. The [verifier](verify.py) uses only Python 3 integer arithmetic to certify all 2,450 smaller off-center upper-tail cases. Run these commands from this directory to compare its output with the [recorded result](verify.txt) and rebuild the paper.

```sh
python3 -I verify.py | diff -u verify.txt -
pdflatex -halt-on-error -jobname=tusnady main.tex
pdflatex -halt-on-error -jobname=tusnady main.tex
```

This AI-assisted draft awaits independent expert review. The search record describes the limits of the priority check.
