# Correlation Ladders

What can a few correlations reveal about hidden dynamics? This project studies when to add a sensor, wait for another time lag, or measure a higher correlation.

**[Read the research program](research/program.md)** · [Quantum example](checks/quantum-ladder.py) · [Reference output](results/quantum-ladder.txt)

## First problem

For orthonormal probes and a positive self-adjoint contraction, the matrix $D=C_2-C_1^2$ measures how much of the evolved signal leaves the observed subspace. Which predictions can we still certify? How do the answers change when the probes must commute or act only on neighboring qubits?

## Run the quantum example

Use Python 3 in a fresh virtual environment from the repository root.

```sh
python -m pip install -r requirements.txt
python checks/quantum-ladder.py
```

The script checks a two-qubit realization through six time lags and a one-qubit example that exceeds a bound for independent commuting sign probes. Assertions check the identities. Floating-point residuals can vary by platform.

## Research tracks

- **X.A** — Quantum realizations, observable algebras and locality.
- **X.B** — Predictive uncertainty and experimental design under noise.
- **X.C** — Anonymous heat measurements, relative motion and irregular pores.

The program grew out of [Heated Weil forms, Papers VII–IX](https://github.com/tudsytoo/heated_weil/tree/25115c053b2b0e1590490f0829db167c79533283). The mathematical proposals await independent review. The examples are simulations. The hardware studies are proposed experiments.

## First results

- [X.A — Commuting probes](research/commuting.md) gives the two-sign one-lag region, an exact closure test for any number of signs and a robust two-lag counterexample. [Output](results/commuting.txt)
- [X.B — Thermal inspection](research/thermal.md) compares 33,320 pattern and sensor configurations and tests calibration drift. [Output](results/thermal.txt)

Run from this directory after installing the requirements.

```sh
python checks/commuting.py
OPENBLAS_NUM_THREADS=1 python checks/thermal.py
```

The temperature model uses dimensionless units and synthetic data. The thermal design is exploratory. No instrument or physical specimen was used.
