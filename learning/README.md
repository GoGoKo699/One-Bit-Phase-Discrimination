# Learning guide · One classical bit for a distributed phase test

## Bridge from the literature

Read [Mark M. Wilde, *From Classical to Quantum Shannon Theory*](https://arxiv.org/pdf/1106.1445v8), arXiv:1106.1445v8, §§4.2–4.3, 6.1, 9.1 and 9.6.

Read the binary decision rule on a block-diagonal state with a visible outcome label. Here the two components have their physical probabilities built into their traces. The Hilbert–Schmidt norm controls the objective only after its dimension factors are kept. The matching on nested subsets shows why a norm bound on a general contraction can be approached by an actual one-bit measurement.

## Map of the argument

Nine steps connect the shared state to an exact decision problem. The remaining steps compare norm bounds with the geometry of a constructive measurement. The prerequisite column gives the preceding step in a cumulative route. The linked questions point to the relevant scientific account. The closing steps combine the separate estimates into the physical conclusion.

### Background and preliminaries

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M01 | [What is the phase-bearing coherence?](../science/model.md) | Read the lower off-diagonal entry of a pair. | Source bridge |
| M02 | [What information is local?](../science/model.md) | Trace out either laboratory to obtain the identity state. | M01 |
| M03 | [How does independence enter?](../science/model.md) | Multiply the damping factors for differing coordinates. | M02 |
| M04 | [Which generator counts phase?](../science/model.md) | Add the occupied bits to form w. | M03 |
| M05 | [What does the bit represent?](../science/model.md) | Replace Alice’s instrument by one binary effect. | M04 |
| M06 | [Why transpose an effect?](../science/model.md) | Trace it against maximally entangled matrix units. | M05 |
| M07 | [How do the branches compare?](../science/model.md) | Use unitality to get opposite signed differences. | M06 |
| M08 | [Which final measurement wins?](../science/model.md) | Apply the sign test to each received block. | M07 |
| M09 | [What is the exact optimization?](../science/model.md) | Keep both branch probabilities in the trace norm. | M08 |

### Narrative and innovation

| ID | Question | Understanding target and connection | Builds on |
|---|---|---|---|
| M10 | [Which entries change with θ?](../science/proof.md) | Eliminate equal-weight pairs. | M09 |
| M11 | [Why does distance matter?](../science/proof.md) | Bound the damping by the weight gap. | M10 |
| M12 | [What is the frequency envelope?](../science/proof.md) | Maximize damped sine over integer gaps. | M11 |
| M13 | [Where does dimension cancel?](../science/proof.md) | Combine the two Schatten inequalities. | M12 |
| M14 | [What controls the small-angle limit?](../science/proof.md) | Multiply by the gap via a commutator. | M13 |
| M15 | [Why center W?](../science/proof.md) | Replace spectral radius by the uniform root variance. | M14 |
| M16 | [Which bound dominates?](../science/proof.md) | Compare the noise scale with the number variance. | M15 |
| M17 | [How can distance equal weight gap?](../science/proof.md) | Require nested occupied subsets. | M16 |
| M18 | [What makes a chain symmetric?](../science/proof.md) | Relate the sizes of its endpoint sets. | M17 |
| M19 | [How can another bit be added?](../science/proof.md) | Split the two copies into complementary chains. | M18 |
| M20 | [Why count the middle layer?](../science/proof.md) | Identify exactly one element from every chain. | M19 |
| M21 | [How are the pairs chosen?](../science/proof.md) | Match corresponding locations in adjacent blocks. | M20 |
| M22 | [Where is mass lost?](../science/proof.md) | Count fewer than twice the gap per chain. | M21 |
| M23 | [How is the binary effect realized?](../science/proof.md) | Check the exchange eigenvalues and the zero block. | M22 |
| M24 | [What can Bob infer locally?](../science/proof.md) | Resolve the common invariant two-dimensional blocks. | M23 |
| M25 | [Why does the trace norm saturate?](../science/proof.md) | Compute the two equal singular values. | M24 |
| M26 | [How is the smallest gap handled?](../science/proof.md) | Flip a fixed coordinate to avoid all omissions. | M25 |
| M27 | [Which gap balances the resources?](../science/proof.md) | Limit it by phase, coherence and coverage. | M26 |
| M28 | [Why does the signal stay visible?](../science/proof.md) | Bound the sine and damping simultaneously. | M27 |
| M29 | [When is the prefactor optimal?](../science/proof.md) | Control the missing fraction for small maximizing gaps. | M28 |
| M30 | [What does one bit buy?](../science/proof.md) | Recover the uniform discrimination scale and the exact π case. | M29 |

[Overview](../README.md) · [Bibliography](../references/RELATED_WORK.md) · [Worked check](../verification/check.py)

## Which pairs set the phase resolution?

Give 64 of 4096 pairs perfect coherence and the rest coherence one half. Calculate the best prefix, then replace every coherence by the mean. Locate the inequality that forbids the second calculation as a converse.

[Work through the argument](../science/unequal-coherence.md) · [Check a finite case](../verification/check_unequal_coherence.py)

## The exact crossover from charge matching

Take four distributed pairs. Why can a label carried by a single pair realize the exchange symmetry of a transport plan? Compare an unrestricted assignment with a nested one.

[Starting result](../science/model.md) · [Solution](../science/critical-transport.md) · [Finite example](../verification/check_critical_transport.py)
