"""Enumerate prefixes and phase differences at mixed calibrations."""

from itertools import combinations_with_replacement
from math import inf, prod, sqrt


def threshold(eta):
    return max(min(sqrt(j), 1 / (1 - v) if v < 1 else inf)
               for j, v in enumerate(eta, start=1))


count = 0
for eta in combinations_with_replacement((1.0, 0.95, 0.8, 0.6, 0.5), 7):
    gain = threshold(eta)
    m = min(len(eta), int(gain**2 + 1e-10))
    suffix = eta[m:]
    if suffix:
        # A fixed Hamming difference set has maximum charge gap at
        # an all-zero to all-one transition on just that set.
        largest = max(mask.bit_count() * prod(v for j, v in enumerate(suffix)
                                              if mask & (1 << j))
                      for mask in range(1 << len(suffix)))
        assert largest <= 1 / (1 - suffix[0]) <= gain + 1e-10
        assert sqrt(m) + largest <= 2 * gain + 1e-10
    count += 1

mixed = [1] * 64 + [0.5] * 4032
mean = sum(mixed) / len(mixed)
assert threshold(mixed) == 8 and threshold([mean] * len(mixed)) < 2.1
print(f"{count} calibrations, mixed gain 8, average-based gain {1/(1-mean):.6f}. OK")
