# One classical bit for a distributed phase test

**Can a single message exploit many noisy Bell pairs?** With n dephased Bell pairs of coherence η between ½ and one, the smallest phase separation for constant advantage is of order max{1/√n, 1−η}. Alice sends only one classical bit to Bob.

Alice pairs nested binary strings k steps apart and measures their exchange symmetry. Bob resolves the pair locally and uses her bit to select the sign of his decision measurement. This retains an order-one fraction of the available strings without transmitting their identities.

The test assumes equal priors, calibrated local phase axes, and collective operations within each laboratory. Its communication limit applies after phase encoding.

## Which pairs set the phase resolution?

With unequal known coherences, order the pairs from cleanest to noisiest. A sensitivity gain of order $`k`$ is available precisely up to constants when about $`k^2`$ pairs each have coherence loss at most order $`1/k`$. The best qualifying subset suffices with a single message bit. [Proof and example](science/unequal-coherence.md)

## Read the argument

- [The two hypotheses and an exact one-bit formula](science/model.md)
- [Two upper bounds and a matching of nested sets](science/proof.md)
- [Learning guide and 30 milestones](learning/README.md)
- [Related work and bibliography](references/RELATED_WORK.md)
- [Reading routes for language models](llms.txt)

## Reproduce the example

Use Python 3.10 or later with NumPy. From the repository root run

~~~sh
python3 verification/check.py
~~~

At phase π and coherence 0.8 both branches together give success 0.9 for each tested size. This checks the decision normalization. The uniform small-angle bounds are analytical.

## The exact crossover from charge matching

At phase separation a/√n and coherence exp(−b/√n), a Gaussian transport problem gives the exact limiting one-bit advantage. Reserving just one of the supplied pairs turns a general assignment into a physical exchange measurement.

[Proof and scope](science/critical-transport.md) · [Reproduce the calculation](verification/README.md#critical-transport)

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).
