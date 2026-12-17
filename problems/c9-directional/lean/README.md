# Directional intersections for the nine-cycle

The excess threshold, pattern counting, closed walk persistence, partner colors and projection arithmetic. The slice enumeration, labels and numerical certificate are checked separately.

[Directional](Directional.lean) · [Recorded output](checked.txt) · [Paper](../c9-directional.pdf)

Run the following from this directory using Lean 4.33.1. Only the Lean distribution is required.

~~~sh
sh verify.sh > actual.txt
diff -u checked.txt actual.txt
~~~

The files print the axiom dependencies of the main statements. OpenAI Codex developed the formalization.
