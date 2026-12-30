# Uniqueness of the optimal nodes in the interpolation problem of Erdős

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[PDF](interpolation.pdf) · [Manuscript](main.tex) · [Lean proof](lean/) · [Main statements](lean/Erdos1131.lean) · [Prior work](PRIOR-WORK.md) · [Certified values](minima.txt)

Suppose you sample a polynomial of degree below $n$ once at each of $n$ points in $[-1,1]$. If the measurement errors are independent with mean zero and variance one, the expected integrated squared error of interpolation is

$$
I(x)=\int_{-1}^1\sum_{i=1}^n L_i(t)^2\,dt,
$$

where the $L_i$ are the Lagrange basis polynomials. Which sampling points minimize this error?

For every $n\ge2$, **exactly one set of nodes minimizes the integral**. It contains both endpoints and is reflection symmetric. In increasing order with fixed endpoints it is the only stationary point. The Hessian is positive definite in the free variables. The proof expresses the second variation as a Laplacian on the interlacing zeros of the derivative of the nodal polynomial.

The paper treats the finite question in [Erdős problem 1131](https://www.erdosproblems.com/1131). [Howe, Huffman, Kohlmeyer and Kruer](https://hexagonmath.org/2611.00757v1) already gave an exact algebraic procedure. Here one can evaluate a rational expression at the unique ordered solution of the balance equations. An alternative signature formula gives the minimum using matrices of order at most

$$
\left[s^m\right]\,(1+s)^{n-2}(1+2s)^m,\qquad m=\lfloor(n-2)/2\rfloor .
$$

This also bounds the algebraic degree for $n\ge4$. The sharp first-order asymptotic is prior work. See the [scope and literature discussion](PRIOR-WORK.md).

## Reproduction

Compile `main.tex` three times with pdfLaTeX. The [Lean guide](lean/README.md) describes the full proof of the uniqueness theorem and the value rule by rational equations. The proof starts from the integral over embeddings in the Formal Conjectures statement. The degree, matrix signatures and numerical examples are outside Lean.

Run `sh verify.sh` with Python 3.9 or later. Only the standard library is needed. [scalar.py](scalar.py) checks the small rational comparisons and polynomial table. [values.py](values.py) and [audit.py](audit.py) independently certify every example, using different formulas for the objective and gradient. Both use exact integers in the checks.

* [nodes.txt](nodes.txt) gives the number of nodes, followed by the positive interior trial coordinates as numerators over $10^{84}$. Add their negatives, the endpoints and, for odd $n$, zero. The true ordered nodes are at Euclidean distance less than $10^{-36}$ from this tuple. The centers were found by a floating-point search followed by gradient corrections using high-precision integers and an approximate inverse Hessian. The proofs use only the supplied integers.
* [minima.txt](minima.txt) gives the minimum truncated after 90 decimal places for each $4\le n\le100$. The outputs specify half-open intervals of length $10^{-90}$.
* [small.py](small.py) separately computes the minimal polynomials for four through seven nodes with SymPy 1.14. Reproduce [small.txt](small.txt) using `python3 -B small.py | diff -u small.txt -`. Each block starts with $n$, the degree and the prime used to check irreducibility. The other two lines give polynomials for the auxiliary coordinate and for the minimum.

Zachary J. Lewis directed the project. OpenAI Codex and parallel agents developed the proofs, prepared the manuscript and software, and conducted the literature search and internal checks. Independent human review of correctness and priority is outstanding.
