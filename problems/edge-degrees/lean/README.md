# Three consecutive degrees in edge reconstruction

Path reductions and iteration of attachment removal from the local move rules. Derivation from the edge deck and the component arguments remain on paper.

[EdgePaths](EdgePaths.lean) · [Recorded output](checked.txt) · [Paper](../edge-degrees.pdf)

Run the following from this directory using Lean 4.33.1. Only the Lean distribution is required.

~~~sh
sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
