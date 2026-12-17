# Literature and priority record

**17 December 2026**

## Mathematical context

- [The Erdős–Moser equation](https://en.wikipedia.org/wiki/Erd%C5%91s%E2%80%93Moser_equation) has a dedicated Wikipedia article. The research references below provide the mathematical comparisons.
- [Moree, te Riele and Urbanowicz (1994)](https://ir.cwi.nl/pub/1498/1498D.pdf) prove divisibility conditions and discuss the unknown finiteness of nontrivial solutions. The present argument uses no small-prime restrictions on the exponent or base.
- [Gallot, Moree and Zudilin (2011)](https://arxiv.org/pdf/0907.1356), especially Theorem 1, the proof in Section 2 and Corollary 1, derive the initial real-root expansion and a continued-fraction condition. We give an all-orders recurrence to control the degrees of the coefficients and study them as functions of a variable in place of the logarithm. We claim no priority for the initial shift by $3/2$, exponential-tail expansion or the convergent criterion.
- [Moree's survey](https://arxiv.org/abs/1011.2940) treats the original congruences and variants. Recent work by Mehdi-Nezhad and Rahimi examines [progressions](https://arxiv.org/abs/2610.39315) and [a two-sided continued-fraction test](https://arxiv.org/abs/2611.28637). Their indexed abstracts and accessible excerpts concern estimates for a single solution or related inequalities. Neither paper is required in our proof.
- The formal tools are classical. The [Newton–Puiseux theorem](https://www.csd.uwo.ca/~mmorenom/Publications/Puiseux_Theorem_and_Consequences_CS9646.pdf) in characteristic zero is applied after formal Weierstrass preparation. The last section uses [effective quantifier elimination for real closed fields](https://www.sciencedirect.com/science/article/pii/S0168007217300325) with sign tests at a specified transcendental parameter.

## What was searched

Web and scholarly-index searches combined Erdős–Moser with consecutive solutions, number of solutions, gap principle, sparse, superpolynomial, log log X, Puiseux, determinant method, effective thresholds, normalized error, continued fractions, real roots and arithmetic progressions. Broader searches covered integral points on curves with prescribed asymptotic expansions and rational approximations with prescribed errors.

Direct GitHub code searches combined variants of Erdős–Moser with “O(log log”, “gap principle”, “consecutive solutions”, “sparse” and “number of solutions”. Commit searches also covered “gap”, “lacunary”, “count”, “denominator” and “divisibility”. Relevant adjacent projects include [a continued-fraction computation](https://github.com/twentyseventhllc-lgtm/erdos-moser-bound), [a partial reproduction](https://github.com/BrettKnox/open-problems-lab/blob/main/computations/erdos_moser/RESULTS.md) and [a formal statement](https://github.com/google-deepmind/formal-conjectures/blob/66962c3c0e6226649529d66fb62373c853e00f89/FormalConjectures/Wikipedia/ErdosMoser.lean). Searches also returned unreviewed claims of complete solutions, without independent validation located here.

We did not locate the proposed superpolynomial separation theorem, the extension to sufficiently accurate approximate solutions, or a broader theorem that clearly gives them. This is a search result with limited coverage. Analogous integral-point arguments could be indexed under other names. Priority and proof correctness require further review.
