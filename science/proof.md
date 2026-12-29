# Two upper bounds and a matching of nested sets

## Coherence and charge

Write ‖·‖₂ for Hilbert–Schmidt norm. Each entry of Δ(Aᵀ) differs from the corresponding entry of Aᵀ by a multiplicative coefficient of magnitude

    2 η^H(x,y) |sin((w(x)−w(y))θ/2)|.

For weight gap k positive, H(x,y) ≥ k. Equal-weight entries contribute zero. Put S=max over 1 ≤ k ≤ n of η^k |sin(kθ/2)|. Since ‖A‖₂ ≤ √d and ‖B‖₁ ≤ √d ‖B‖₂, the [exact formula](model.md) gives advantage at most S/2. For η below one use kη^k ≤ 1/(1−η) by summing the first k geometric terms.

Separately let W be diagonal with entries w(x). Bounding the sine by its argument gives

    ‖Δ(Aᵀ)‖₂ ≤ θ ‖[W,Aᵀ]‖₂
                ≤ 2θ ‖W−nI/2‖₂ = θ√(nd).

The middle inequality uses the operator norm of A. The last equality uses variance n/4 under uniform strings. Hence the advantage is also at most θ√n/4. Using the full range n instead of the variance would lose the one-bit restriction.

## An exchange measurement

Identify a string with its set of occupied coordinates. Partition all subsets into symmetric saturated chains. Each chain increases size by one at each step and ends at size n−r if it starts at r. A short induction builds the partition. Start with the empty set. When adjoining a coordinate to the ground set, extend each old chain by its top set with the new coordinate added. The unused copies with that coordinate form a second chain from the old bottom through the previous penultimate set, omitting an empty chain. The new endpoint sizes sum to the new ground set size. Each chain crosses the middle layer exactly once, so there are binom(n,⌊n/2⌋) chains.

Split each chain into consecutive groups of 2k, pairing the first k elements in each group with the next k in order. Omit the final incomplete group. Within every pair Hamming distance and weight gap both equal k. The fraction f of strings covered is at least

    1 − 2k binom(n,⌊n/2⌋)/2^n.

Take A to interchange the two basis vectors of every pair, vanishing on omitted vectors. Alice measures (I±A)/2. On Bob’s side the two-dimensional blocks have off-diagonal entries of magnitude 2η^k |sin(kθ/2)| in the difference map. Both singular values equal that magnitude. Bob can measure the block, then diagonalize its two-by-two Hermitian difference and use Alice's reported sign. The advantage equals f η^k |sin(kθ/2)|/2. For k=1 a perfect matching by flipping a fixed bit gives f=1 directly.

## Choosing the gap

At θ=0 the states coincide. Otherwise put L=min{√n,1/(1−η),1/θ}, treating the middle quantity as infinite at η=1. Choose k=max{1,⌊L/8⌋}. The central binomial fraction is at most 1/√n by the elementary Wallis bound, so f ≥ 3/4 for k≥2. In this regime k ≥ L/16, kθ ≤ 1/8 and η^k ≥ exp[−2k(1−η)] ≥ exp(−1/4). The sine is at least kθ/π. If k=1 then L < 16, η ≥ 1/2 and sin(θ/2) ≥ θ/π. Both cases give advantage at least an absolute constant times θL.

Whenever a maximizing k for S is o(√n), the coverage tends to one and the bound S/2 is asymptotically attained in relative terms for positive S. For example at θ=π, k=1 gives exact success (1+η)/2 at every n. The scale result imposes no efficiency claim on the collective basis changes.

[Model](model.md) · [Finite check](../verification/check.py) · [Learning guide](../learning/README.md) · [References](../references/RELATED_WORK.md)
