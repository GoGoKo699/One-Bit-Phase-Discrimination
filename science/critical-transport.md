# The exact crossover from charge matching

[Overview](../README.md) · [Starting result](model.md) · [Finite check](../verification/check_critical_transport.py)

Use the [binary hypothesis model](model.md) and equal priors. For fixed a,b ≥ 0 the optimal success tends to

    1/2 + (1/2) max E[exp(−b |X−Y|) |sin(a(X−Y)/2)|],

where the maximum ranges over all couplings of two normal variables of mean zero and variance 1/4. Independence is not required. At a = 0 this is exactly random guessing. At b = 0 it still keeps the full periodic cost. Optimizing just a single charge gap discards the limited supply of strings near the tails.

## Finite transport bounds

Fix θ and η for the whole experiment. Let C(k) be the maximum expected value of

    c(i,j) = η^|i−j| |sin(θ(i−j)/2)|

over couplings of two fair binomial counts with k trials each. Then the advantage lies between η (C(n−1) − θ/2)/2 and C(n)/2.

Indeed the [one-bit trace norm formula](model.md) pairs the difference map on a Hermitian contraction A with a second Hermitian contraction B by duality, with coefficient 1/(4·2ⁿ). The absolute entry coefficient of the difference map is at most twice the cost of the two weights. The matrix of products |Aᵢⱼ| |Bⱼᵢ| on strings has row and column sums at most one by Cauchy–Schwarz. Complete it to a doubly stochastic matrix by filling the deficits proportionally when nonzero. Grouping uniform strings by weight gives the upper bound.

For the lower bound use k = n−1. Lift an optimal weight coupling to strings by choosing sets of the given two sizes uniformly among nested pairs. Permutation symmetry gives uniform marginals on each layer, and nesting makes Hamming distance equal to weight distance. After scaling by 2ᵏ this is doubly stochastic. Its support contains a perfect matching by Hall's theorem. Repeatedly subtract the smallest matched entry along such a matching and renormalize the remainder. This decomposes the coupling into permutations, so one permutation π attains at least its average cost.

Pair (0,x) with (1,π(x)). These exchanges are disjoint even when π has odd cycles. The actual Hamming distance is one larger than the nested gap, but the charge difference also changes by one. Consequently a direct use of this matching guarantees only

    advantage ≥ η (C(n−1) − θ/2)/2.

The sine change is bounded by θ/2. To avoid the charge change altogether one may use two marker bits and the equal-weight labels 01 and 10, but they cover only half the strings. The single marker already suffices for the limit. Bob reads the exchanged block and uses Alice's exchange sign as in the [matching proof](proof.md).

## Passage to the limit

Center each binomial marginal at half its own trial count and divide by √n. Both converge to the stated normal in first Wasserstein distance by the central limit theorem and bounded second moments. Couple each marginal to its normal by matching quantiles. These couplings can transport any joint law in either direction by sampling the two conditional kernels independently. The cost is Lipschitz in the difference with constant at most b+a/2, so the optimum changes by at most this constant times the sum of marginal transport errors. Tightness and continuity give attainment. The extra bit's phase error and visibility loss vanish. This proof prices messages, not synthesis of an exponentially large permutation.
