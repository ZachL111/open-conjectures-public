# Forbidden ratios of consecutive power sums and prime-power coefficients

Zachary J. Lewis · Independent researcher · [zachthinksmedia@gmail.com](mailto:zachthinksmedia@gmail.com)

**Computer-assisted partial result · Unrefereed preprint · Version 1**  
Published 2026-12-17T15:49:16Z · Original manuscript completed 2026-12-17T15:27:46Z

[Paper (PDF)](forbidden-ratios.pdf) · [LaTeX](main.tex) · [Certificate](trees.txt) · [Verifier](verify.cpp) · [Expected output](verify.txt) · [Prior work](sources.md)

For $S_k(m)=\sum_{j=1}^{m-1}j^k$ and $T_k(m)=\sum_{j=1}^{m}(2j-1)^k$, the proposed theorem excludes **every integer from 3 through 100,001** as either of the following ratios, uniformly for every positive exponent $k$.

- $S_k(m+1)/S_k(m)$ for $m\ge4$.
- $T_k(m+1)/T_k(m)$ for $m\ge2$.

A second theorem excludes **every ratio $p^s+1$ for prime $p\le200$ and positive $s$**, with no upper bound on $s$. The [prime-power verifier](powers.cpp) checks the [survivor counts](powers.txt) by tracking both exponent residues. This includes all powers of 37, where the earlier paper identified five classes of $s$ modulo 12.

The prior range located in both problems extended through 1,501. The coefficient $a$ in the corresponding equation is one less than the ratio. The result excludes $2\le a\le100000$ and **leaves the ratio 2 open**, including the ordinary Erdős–Moser conjecture.

A small independent [Python check](example.py) and its [output](example.txt) concern the ratio 6,780 discussed by Baoulina and Moree. Their exponent conditions force a single congruence class modulo 203,340. A direct scan of the 203,340 nonzero residues modulo 203,341 excludes this class.

## Reproduction

The full checker needs C++17, 64-bit integer arithmetic and assertions enabled. OpenMP is optional. Build the PDF twice with TeX Live and Latin Modern. The independent example uses Python 3.10 or later.

~~~sh
g++ -std=c++17 -O3 -fopenmp verify.cpp -o verify
OMP_NUM_THREADS=5 ./verify > actual.txt
diff -u verify.txt actual.txt
g++ -std=c++17 -O3 powers.cpp -o powers
./powers | diff -u powers.txt -
python3 -I example.py | diff -u example.txt -
pdflatex -no-shell-escape -halt-on-error -jobname=forbidden-ratios main.tex
~~~

The checked run with GCC 14 and five threads took about a minute. The verifier independently enumerates all irregular pairs for primes through 100,000 and all remaining candidate coefficients. For each initial exponent class it reads an exhaustive tree of congruences from the certificate. Positive tokens are prime witnesses, negative tokens are branch counts. The checker verifies the complete set of branches and every residue at every witness. No heuristic search decisions enter the proof.

The proof imports the irregular-pair restrictions of Baoulina and Moree and uses Baoulina’s transfer of helpful pairs to odd bases. The calculation is unformalized. Independent mathematical and priority review of this AI-assisted preprint remains pending.

Run [verify.sh](verify.sh) to reproduce the computational checks and compare the [saved transcript](verify.txt).
