# Second checks of the shared contour estimates

December 15, 2026. Run **./verify.sh** here with Python 3 (assertions enabled) and a C++17 compiler supporting signed 128-bit integers and -ftrapv. This verifies the supplied logs. The check programs are original additions to this directory. They import the repository implementations named in the two run scripts to retrieve the particular table entries under test. The mathematical definitions, parameters, cutoffs and scope come from the corresponding local, compact and far-angle sections in the research drafts for WZ B, Dixon, G₂, sporadics, partitions, F₄ and Chen–Wang. The first three use the compact profile implementation from super-Narayana C2.

I found no additional failure in these checks. They supplement [the phase check](../README.md). They do not certify the papers, every traversal of the angle and parameter boxes, or any specialized finite verification.

## Local integration

The 18 rows at the foot of local_integral.py were transcribed from the local estimates, retaining only distinct rows. For each row with parameters $E_0,s_0,c,C,D$ the check assumes the Gaussian and phase estimates and the bounds for the two prefactors from the papers. The common bracket has lower bound
$$
 .999-D^2t^6/(2E_0)-1.01Dt^4/E_0.
$$
A second lower bound is $-1-1.01Dt^4/E_0$ for the designated small-tilt rows and $-1-1.01\cdot .51t^2/E_0$ elsewhere. Both decrease. Use the right endpoint of each interval of length $.005$. When positive, include only intervals through $2$, since $E_0s_0^2\ge4$, and use the lower exponential at the right endpoint with constant $C$. When negative, allow the entire interval, using the upper exponential at the left endpoint with constant $c$.

For $e^{-v}$ use consecutive Taylor sums of degrees 9 and 10 at $v/1024\le1/4$ and ten directed squarings at scale $10^{25}$. For the remaining tail beyond $12$ integrate the upper cost $(1+t^4)\exp(-.18(144+24(t-12)))$, valid by the parameter inequalities checked in the script. The smallest lower bound exceeds $.55684$.

## Compact profiles

profile.cpp tests all the following entries, with the production guard of 2,000 units at scale $10^{10}$ where applicable.

* Circular sinc through 3 and its product with the argument through 1.571.
* Hyperbolic sinc through 8 and both bounds on its reciprocal square.
* Half-logarithms $\frac12\log(1+(j/L)^2)$ through each table's final index, $L=10^5$.

For the first two, enclose each Taylor term by a directed integer recurrence at scale $10^{14}$ through term 40, starting with term zero. The remainder is at most $2\cdot8^{82}/83!$ since the subsequent term ratios are below one half. Cross-multiply the reciprocal-square comparisons. For the midpoint reduction the rounding of $\pi$ to 3.14159 costs less than $10^{-5}$ per multiple by the Lipschitz estimate on sine. The clipping uses $|\sin(wy/2)|/\sinh(y/2)\le w$.

For the logarithms, sum successive increments $\operatorname{atanh}(x)$ with
$$
 x=(2j-1)/(2L^2+j^2+(j-1)^2)<10^{-5}.
$$
At scale $10^{18}$ a lower bound uses the rounded-down $x$ and its rounded-down cubic contribution. Adding four units gives an upper bound. Each of the linear rounding, the induced change to $x^3/3$, the cubic rounding and the omitted series costs less than one unit. This avoids using the production binary reduction.

## Far-angle tables

harmonics.cpp tests all 24,001 exponential and $J$ table indices in each of seven implementations and all arc bounds for every row in run-harmonics.sh. The unused production entry points are renamed, hence the warning suppression for falling through a function originally named main. Scalar endpoints come from constants.py via the alternating Taylor series and Machin's identity for $\pi$.

Enclose $e^{-v}$ for $v=i/1000$ by iterated directed products at scale $10^{18}$. For $0<v\le24$ compare
$$
 J(v)=\pi^2/6-\sum_{h\ge1}e^{-hv}/h^2
$$
by summing through $n=\lfloor40/v\rfloor$. The missing sum is at most $e^{-40}/n$ by integral comparison. At and beyond the clipping endpoint use monotonicity, the checked zero lower exponential and the checked upper bound for $\pi^2/6$.

For an arc $t=\theta/(2\pi)\in[i/B,(i+1)/B]$ with $B=12000$, $M\ge M_0$ and $Mt\ge W/6.284$, the target upper bound is for $1/(2Mh|\sin(\pi ht)|)$. The inequality
$$
 2\sin(\pi u)\ge P(u)=u(6.283-10.34u^2),\qquad 0\le u\le1/2
$$
follows from the cubic Taylor bound. If $h(i+1)/B\le1/2$ use $Mt$ directly in the linear factor. Otherwise, or if this estimate is insufficient, first ensure that the arc avoids integer multiples after scaling by $h$. Bound the distance to the nearest integer from below by the smaller endpoint distance. Concavity of $P$ permits taking the smaller of its values there and at $1/2$. Use either $M_0$ or $WB/(6.284(i+1))$ as a lower bound on $M$. Values at least 10 in the production table act only as markers for taking the trivial cap. In these seven uses the geometric numerator bound is at least 1 and the competing cap is at most $4/h^2$ plus one rounding unit.
