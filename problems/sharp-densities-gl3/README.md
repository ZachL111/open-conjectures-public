# Sharp densities in strong multiplicity one for GL(3)

Zachary J. Lewis · Open Conjectures · Unrefereed preprint · Version 1

Published `2026-12-29T23:20:40Z` (`2026-12-29T15:20:40-08:00`). The original manuscript was completed at `2026-12-29T23:06:07Z`.

[Paper](sharp-densities-gl3.pdf) · [LaTeX](main.tex) · [Finite checks](verify.py) · [Output](verify.txt) · [Literature and priority review](SEARCH.md) · [Proof audit](AUDIT.md)

## Claims

For an inequivalent pair of unitary cuspidal automorphic representations of GL(3) over the same number field, compare the local data at their common unramified finite places. Theorem 1 proposes the following best possible lower natural densities.

| Comparison | Disagreement at least | Agreement at most | Example |
|---|---:|---:|---|
| Hecke trace | 1/18 | 17/18 | Serre's construction with a quadratic twist |
| Local Euler polynomial | 2/27 | 25/27 | The two conjugate Schrödinger representations of the group of order 27 |

The agreement column uses upper natural density. The theorem allows all number fields. Its proof uses [Gan, Shin and Takanashi, Corollary 3.11](https://arxiv.org/pdf/2612.41383#page=37) and [Gan, Theorems 8.2 and 8.4](https://arxiv.org/pdf/2512.08307#page=34). The first is a very recent preprint. The proof uses its stated result as an input without independently reproducing its trace formula argument.

* **Theorem 1** also gives a bound of 0.0917517… for trace disagreement when either member is nonmonomial.
* **Proposition 7** characterizes equality for both lower natural and lower Dirichlet density. The relevant natural density exists at either endpoint.
* **Theorem 8** gives 2/7 for two nonmonomial forms assuming the compact joint distribution and lifting hypothesis J. Section 7 traces J to [constantterm/gln](https://github.com/constantterm/gln/tree/9924a353b78b2920c20fdf585ae0e302d6206451). The finite example uses an additional strong Artin input.
* **Proposition 10** treats tempered pairs in every rank and adds a full-factor improvement in odd rank. The all-rank trace implication from Ramanujan was known. The manuscript leaves the unrestricted higher-rank problem open independently of the proposed repository results.

## What equality requires

Both representations must be induced from characters of cubic extensions. In their joint compact Weil image, the subgroup where both matrices are scalar must have index nine. For the trace endpoint the ratio of these scalars must have order two. For the full-factor endpoint the two determinant characters must agree on the whole group. Section 5 gives equivalent descriptions by twists and duality and a counterexample to weakening the determinant condition.

The [priority review](SEARCH.md) separates the universal bound and the equality argument from known ingredients, including Serre's extremal construction, Walji's twist formula and Takanashi's adjoint fiber theorem. The existence of an example with 25/27 agreement follows from earlier work. Priority for the full results is provisional.

## Reproduce

Use Python 3.10 or newer with the standard library. From this directory run

```sh
sh verify.sh
tectonic main.tex
```

Two passes of pdfLaTeX are an alternative. The source has an embedded bibliography. TeX writes main.pdf. The supplied paper is named sharp-densities-gl3.pdf. Its bytes may change upon recompilation because the PDF creation time is set by the compiler.

The verifier checks the finite calculations only. OpenAI Codex and parallel agents developed the argument, wrote the manuscript and conducted internal adversarial checks. There is no Lean formalization of this proof. Independent human peer review remains open.

