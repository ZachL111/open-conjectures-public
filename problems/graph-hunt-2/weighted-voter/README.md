# Error bounds in the weighted voter model

[Paper (PDF)](weighted-voter.pdf) · [LaTeX](main.tex) · [Exact checks](check.py) · [Second implementation](second.py) · [Lean](lean/)

**Disproof of a conjecture, with the exact range on complete graphs.** The triangle counterexample is checked by two separate exact programs and in Lean. The general theorem is proved in the paper. The review record is in [audit.md](audit.md).

## Question

[Ganesh, Hauert and Valla, Swarm Intelligence 19 (2025)](https://doi.org/10.1007/s11721-025-00248-z), Section 2.1, Conjecture 1. On a connected regular graph of degree at least two with N vertices, a vertex holding option a updates at rate λ_a and copies a uniform neighbor. The rates satisfy 1 = λ_1 < λ_2 = r < λ_3 < ..., and option k starts with N_k > 0 vertices. The conjecture bounds the probability of consensus on any option other than the first by H(N N_1/(N_1 + N_2)), where H(x) = (r^(N - x) - 1)/(r^N - 1).

## Answer

* On the triangle with one vertex of each rate 1, 4 and 5 the error probability is 47/217. The proposed bound is 1/9.
* On every complete graph with at least three options initially present the inequality holds strictly in the opposite direction. With the initial counts and r fixed, the possible error probabilities form exactly an open interval. Its upper endpoint is H(N_1). Its lower endpoint is the expectation of H at the final first count of a Pólya urn started from N_1 and N_2 and run until it holds N balls.
* On other regular graphs either direction can occur. A five-cycle and the complete graph with the same counts and rates fall on opposite sides of the proposed bound.

## Reproduction

~~~sh
./verify.sh
~~~

This needs Python 3.8 or later and takes about two minutes. See [lean/README.md](lean/README.md) for the formal check and its scope.
