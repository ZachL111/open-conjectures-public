# Mixed products of the nine-cycle with complements of cycles

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Exact mixed independence numbers · Unrefereed preprint · Version 1**  
Published 2026-12-17T19:07:04Z · Original manuscript completed 2026-12-17T19:06:55Z

[Paper (PDF)](c9-mixed.pdf) · [Source](main.tex) · [Driver](verify.py) · [Exhaustive search](verify.cpp)

The independence numbers of the strong square of the nine-cycle times a cycle complement are 54, 40 and 38 at lengths 3, 5 and 7 respectively, and 36 at every other length. For the nine-cycle complement the third and fourth powers give 162 and 729. The resulting comparison is optimal over every finite auxiliary graph. The Shannon capacity of the nine-cycle is still open.

Use Python 3.11 or later and g++ with C++17. The driver checks the displayed codes, builds the search in a temporary directory and exhausts both upper-bound cases. The C++ program exits with an error if it finds a counterexample. The search allows two labels at one projected point.

OpenAI Codex assisted in developing the proof, writing the code and preparing the paper. Independent review and priority checks remain open.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
