# Which pairs set the phase resolution?

Keep the [binary phase test](model.md) with the same angle on every pair, independent specimens and one classical bit sent after encoding. Let the known coherences, in sorted order, be $`1\ge\eta_1\ge\cdots\ge\eta_n\ge1/2`$. Put $`u_i=1-\eta_i`$ and define

```math
L=\max_{1\le j\le n}\min\{\sqrt j,1/u_j\},
```

with infinite reciprocal at zero. The optimal advantage is $`\Theta(\min\{1,\theta L\})`$ with absolute constants. This criterion concerns a fixed positive advantage. It does not price an arbitrarily small error probability.

## Using a clean subset

Take a maximizing prefix of length $`j`$. Bob can independently apply phase flips to reduce each of its coherences to $`\eta_j`$, by flipping pair $`i`$ with probability $`(1-\eta_j/\eta_i)/2`$. He ignores the remaining pairs. The [nested-string exchange](proof.md) on that prefix achieves the stated order. Alice still sends only one sign bit. The prefix is selected from the supplied calibration before seeing any data.

## Why combining all noise scales cannot do better

The [one-bit formula](model.md) remains valid with off-diagonal damping $`\prod_{i:x_i\ne y_i}\eta_i`$. Its optimization is over a Hermitian contraction $`A`$, with $`d=2^n`$. Write $`B=A^{\mathsf T}`$. For a split after the first $`m`$ pairs let $`W_m`$ count the ones among those pairs. The change of a matrix entry is bounded by the sum of its changes when first rotating the prefix and then the remainder, keeping all the damping factors in each term.

For the prefix term the Hilbert–Schmidt norm is at most

```math
\theta\|[W_m,B]\|_2
\le 2\theta\|W_m-mI/2\|_2=\theta\sqrt{md}.
```

For the second term let $`k`$ count the differing suffix positions of each entry. Their charge difference has magnitude at most $`k`$ and their damping is at most $`\eta_{m+1}^k`$. Thus the multiplier is bounded by $`\theta/u_{m+1}`$, since $`k\eta^k\le 1/(1-\eta)`$. This gives Hilbert–Schmidt norm at most $`\theta\sqrt d/u_{m+1}`$. When $`m=n`$ take the second term to be zero throughout. Passing to trace norm costs at most $`\sqrt d`$. Including both outcomes of the message, the advantage is bounded by

```math
P-\tfrac12\le\frac{\theta}{4}
\left(\sqrt m+1/u_{m+1}\right).
```

Choose $`m=\lfloor L^2\rfloor`$. If $`m\lt n`$ then $`\sqrt{m+1}\gt L`$, forcing $`1/u_{m+1}\le L`$ by definition. Thus even a measurement coupling the clean and noisy pairs has the claimed upper bound. The split applies to each matrix element before taking any norm, so it requires no product restriction on Alice’s measurement.

## A diagnostic for calibration

Take $`\lfloor n^{2/3}\rfloor`$ perfect pairs and give all other pairs coherence $`1/2`$. Then $`L\sim n^{1/3}`$. Replacing every coherence by the arithmetic mean predicts only constant sensitivity, while treating the cleanest value as typical predicts $`\sqrt n`$. Neither replacement is valid for the one-bit question. If all coherences are equal, maximizing the prefix expression recovers the original law.

The [one-way steering framework](https://arxiv.org/abs/1406.0530) motivates the reduction to Bob's conditional operators. Here the bit cap, calibrated site losses and common phase impose the two different terms in the estimate. Unknown site labels and correlated dephasing require other tests.

## Reproduce the finite check

From the repository root use Python 3.10 or newer. Run the [standard-library calculation](../verification/check_unequal_coherence.py) with `python3 verification/check_unequal_coherence.py`. Its final line ends in `OK`. The script enumerates small calibrations and evaluates a larger example. The measurement bound for arbitrary contractions is analytic.

[Learning route](../learning/README.md) · [Project overview](../README.md)
