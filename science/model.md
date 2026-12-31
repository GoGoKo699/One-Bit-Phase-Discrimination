# The two hypotheses and an exact one-bit formula

Each pair is supported on 00 and 11. In that basis its diagonal is (½,½) and its lower off-diagonal entry is η exp(iφ)/2. The n pairs are independent. The common phase φ is either zero or θ with equal probabilities, where 0 ≤ θ ≤ π. Treat η and θ as known, with 1/2 ≤ η ≤ 1. There is no communication before the single post-encoding bit from Alice, no extra shared entanglement and no side channel. The phase convention is shared. Shared classical randomization only averages deterministic protocol performances.

Write P for optimal success. Uniformly in these parameters,

    P−½ = Θ(min{1, θ√n, θ/(1−η)}),

omitting the last term at η=1. The scale describes a constant positive advantage over random guessing, not arbitrarily high fidelity.

## Compress Alice’s whole instrument

Let d=2^n, w(x) be Hamming weight and H(x,y) Hamming distance. Define a map on matrices by

    L_φ(B)_(x,y) = B_(x,y) η^H(x,y) exp[iφ(w(x)−w(y))].

The shared state equals the result of applying L_φ on Bob’s half of the dimension-d maximally entangled state. If Alice uses effect M, Bob receives L_φ(Mᵀ)/d on that branch, without renormalization. This follows by tracing each |x⟩⟨y| term. Since only Bob subsequently acts, all Alice instruments with this effect are equivalent.

Set A=2M−I, an arbitrary Hermitian contraction, and Δ=L_θ−L_0. Bob's two branch differences are ±Δ(Aᵀ)/(2d) because Δ(I)=0. The optimal binary decision on a classical register and a quantum system is the sign test on each block. Adding the two trace norms gives exactly

    P−½ = max_A ‖Δ(Aᵀ)‖₁/(4d).

The bit chooses which sign of the same observable is favorable. Without the bit Bob's marginal is maximally mixed in both cases. Counting only one of the two blocks would lose half the advantage.

[Continue to the proof](proof.md) · [Related work](../references/RELATED_WORK.md) · [Overview](../README.md)

## The exact crossover from charge matching

At phase separation a/√n and coherence exp(−b/√n), a Gaussian transport problem gives the exact limiting one-bit advantage. Reserving just one of the supplied pairs turns a general assignment into a physical exchange measurement. See the [derivation and assumptions](critical-transport.md).
