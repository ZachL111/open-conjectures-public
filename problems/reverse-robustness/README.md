# Robust hitting and fragile covering

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Candidate solution · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:12:16Z · Original manuscript completed 2026-12-17T12:24:54Z

[Paper (PDF)](reverse-robustness.pdf) · [LaTeX](main.tex) · [Exact checks](verify.py) · [Transcript](verify.txt)

[Zuckerman’s Conjecture 1.17](https://doi.org/10.4230/LIPIcs.ITCS.2026.118) proposed that the tolerances of worst-case hitting and cover times to adaptive relative errors are comparable. Earlier work gives examples with much larger cover tolerance. The [Evidence Press release](https://evidencepress.org/releases/cover-time-robustness-separation/) explicitly asks the converse in its second open question. Can cover tolerance always be bounded below by a constant times hitting tolerance?

Theorem 1 proposes a negative answer. Attach a private sequence of $D$ layers of width $d=10^D$ to each vertex of a clique of order $N=2^{d^2}$, with complete bipartite connections between consecutive layers. Give just one clique vertex a leaf. For every fixed budget $C>1$ the claimed limits are

$$
\rho_{\rm hit}(C)\longrightarrow\min\{1-C^{-1/2},9/11\},\qquad
D\rho_{\rm cov}(C)\longrightarrow\tfrac12\log(2C-1).
$$

The one leaf is the hardest target for the ordinary walk. Covering all arms takes much longer. A small bias against traveling along an arm can make collecting the many distant vertices substantially slower while each is still much easier to reach than the leaf. The graph sizes are asymptotic and maximum degree is unbounded. The paper treats the standard adversary. It does not determine a sharp ratio at the single perturbation value $9/11$ or the largest possible separation over all graphs.

## Checks and review

Run from this directory using Python 3.10 or later with assertions enabled.

```sh
python3 -I verify.py | diff -u verify.txt -
```

The program uses rational arithmetic and solves the hitting equations for four small analogues where $N,d,D$ vary independently. It checks admissibility of both attacks, the leaf return calculation, the lower bound between final-layer targets and the trial-flow upper bounds including the first-layer case. These checks do not establish the limiting formulas. The proof is analytic. The key steps for review are stationary balance on the arm cuts for nonreversible policies and the uniform hitting estimates used in the random-order cover bound.

Compile twice with TeX Live and Latin Modern.

```sh
pdflatex -no-shell-escape -halt-on-error -jobname=reverse-robustness main.tex
pdflatex -no-shell-escape -halt-on-error -jobname=reverse-robustness main.tex
```

## Prior work and search record

- [Zuckerman, ITCS 2026](https://doi.org/10.4230/LIPIcs.ITCS.2026.118) defines the adversary and the two tolerances. Theorem 1.15 gives a comparison when ordinary cover time is of the order of worst hitting time times the logarithm of graph size. Here the ratio to that product is asymptotic to $2/d$, which tends to zero.
- [Evidence Press, 4 November 2026](https://doi.org/10.5281/zenodo.23934558) reports a candidate counterexample with a leaf at every clique vertex and one long path. It has cover tolerance bounded away from zero while hitting tolerance tends to zero. Our construction reverses this ordering and also uses a large clique. The simple leaf suppression factor has a counterpart in that paper's analysis of leaf collection.
- [EDGE manuscript and supplement, 26–27 November 2026](https://github.com/LUOLINGc325/EDGE-Public/tree/4f75565f8866404e125c7fa130d5987599e8f70e/papers/bounded-degree-cover-hitting-separation) include bounded-degree, tree and regular versions of the earlier direction. The final discussion of the main manuscript leaves the general reverse direction unresolved.
- Web and arXiv text searches on 17 December 2026 used Zuckerman, Conjecture 1.17, hitting-time robustness, cover-time robustness, reverse direction, converse, separation and standard adversary. GitHub code, commit and issue searches included “Conjecture 1.17” with “Zuckerman” and “cover”, “cover time robustness” with “hitting time robustness”, and “hitting-time robustness” with “vanishes” and “cover-time”. The EDGE manuscripts and Evidence Press material were checked directly.

No prior resolution of this converse or direct corollary was located in the material reviewed. Search coverage is incomplete. OpenAI Codex developed the proof and code. Independent expert review and confirmation of priority remain outstanding.

Run [verify.sh](verify.sh) to reproduce and compare the [saved transcript](verify.txt).
