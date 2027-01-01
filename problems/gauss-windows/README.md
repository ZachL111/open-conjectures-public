# The Gauss circle second moment in short intervals of integer radii

Zachary J. Lewis · Independent researcher · Unrefereed preprint

[Paper](gauss-windows.pdf) · [LaTeX](main.tex) · [Theorem](Statement.md) · [Prior work](PRIOR-WORK.md) · [Proof audit](audit.md) · [Finite checks](window.txt)

Take the number of lattice points in the closed disk of integer radius $n$, subtract $\pi n^2$, and divide by $\sqrt n$. The mean square of this quantity tends to the same constant, about **12.15465**, on every interval of $\lfloor\sqrt T\rfloor$ consecutive integers in $[T,2T]$. The convergence is uniform in the starting integer. The theorem also allows some shorter intervals.

Integer sampling makes all perfect-square frequencies constant. Their combined contribution to the second moment is the square of their sum. In the remaining estimates the key difficulty is the range where the squared frequency is near $T$. The proof keeps the phase from the starting radius, extracts a prime divisor and uses two translations to estimate a correlation of square roots.

The theorem concerns a moving average. It leaves the pointwise Gauss circle problem open.

## Reproduction

From this directory run `sh verify.sh` with a C++17 compiler and standard special functions. The [program](window.cpp) compares the lattice counts with direct enumeration for the first 100 radii and checks each rolling sum in 23,512 windows by direct summation. It estimates the limiting constant using Euler products. Last digits may vary with the math library. The convergence theorem has an analytic proof.

To rebuild, run `pdflatex -no-shell-escape -halt-on-error main.tex` three times or use Tectonic.

OpenAI Codex developed the proof, wrote the program, screened prior work, checked the arguments and prepared the manuscript. Independent human peer review and a complete priority check remain outstanding.
