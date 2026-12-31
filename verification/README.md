# Reproduce the finite checks

Use Python 3.11 or later from the repository root. Install numpy in the active Python environment.

~~~sh
python3 verification/check.py
~~~

The [executable checks](check.py) test finite cases. The [proof](../science/proof.md) supplies the general argument. See the [overview](../README.md) for the physical scope.

## critical-transport

[Proof](../science/critical-transport.md) · [Script](check_critical_transport.py)

n=4 distributed pairs, theta=0.5 and visibility 0.88. The first pair is used as an exchange marker. Exhaust all 8! permutations both unrestricted and with nesting. Contract Alice's two effects against the full correlated state and diagonalize both conditional differences. The trace-norm answer and charged exchange formula should agree within 1e-12, conservative for two well-scaled 16-by-16 Hermitian eigensystems.

Run with Python 3.11 or later and NumPy at the repository root, keeping assertions enabled.

```bash
python3 verification/check_critical_transport.py
```

Expected output follows.

```text
transport 0.294491311 physical advantage 0.125547967
```

Finite matching and readout only. Exponential synthesis and convergence to the continuum optimum are separate issues. The finite lower formula assumes nonnegative separation theta.
