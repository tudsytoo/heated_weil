# Correlation Ladders

## Two manuscripts

1. [Five outcomes at one lag](research/five-outcomes.md) develops the pentagon bound, minimality and finite-temperature extension.
2. [Shared observations](research/shared-observations.md) develops the two-time compatibility problem, three signs, arity and the trine experiment.

## Individual calculations and background

[Program guide](../PROGRAM.md) · [Finite-temperature KMS pentagon](research/kms-pentagon.md) · [Single-point potential recovery](../review/XV-fluctuations.md)

**One delay.** [Five outcomes](research/pentagon.md) test continuous-time classical detailed balance. The [thermal version](research/kms-pentagon.md) distinguishes KMS and GNS symmetry.

**Several delays.** [Commuting observations](research/commuting.md) and [binary tables](research/arity.md) ask when one common semigroup fits all the data. [Three signs](research/three-sign.md) gives an exact slice.

[One pair determines a flat torus](research/flat-tori.md) · [Five-outcome minimum and pilot](research/pentagon.md) · [Three signs](research/three-sign.md) · [Prime trace laws](research/prime-arity.md)

[Continuous-time separation](research/trine.md) · [Arity as a research question](research/arity-theme.md) · [Reproducible test](checks/trine.py) · [Output](results/trine.txt)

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

- **X.A (Primary)** — Commuting probe algebras ($\mathcal{CP}$ vs. $\mathcal{CPSD}$ vs. $\mathcal{DNN}$), multi-lag defect bounds, and local-generator obstructions.
- **X.B (Archived baseline)** — Synthetic thermal inspection check under calibration drift (null result for the generic leakage heuristic).
- **Standalone pure-math tracks (in parent repository)** — Papers VII–VIII (inverse spectral geometry / Milnor heat moments) and Paper IX (increment identifiability), decoupled from Program X's matrix-moment machinery.

The program grew out of [Heated Weil forms, Papers VII–IX](https://github.com/tudsytoo/heated_weil/tree/25115c053b2b0e1590490f0829db167c79533283). The mathematical proposals await independent review. The examples are simulations.

## First results

- [X.A — Commuting probes](research/commuting.md) characterizes commuting-sign correlations, exact $\mathcal{CP}_8^{\mathrm{ds}} \subsetneq \mathcal{CPSD}_8^{\mathrm{ds}} \subsetneq \mathcal{DNN}_8^{\mathrm{ds}}$ separations, exact rational half-lag ($\epsilon < 0.01041$) and quarter-lag Hausdorff ($0.06288$, 33.9×) two-lag certificates with corrected mixture upper bound ($0.101147$), and the universal $L^2(\tau)$ local-rate chain locality bound ($c = 1$). [Output](results/commuting.txt) · [Extensions output](results/xa-extensions.txt)
- [X.B — Thermal inspection](research/thermal.md) compares 33,320 pattern and sensor configurations and records the drift/leakage baseline. [Output](results/thermal.txt)

Run from this directory after installing the requirements.

```sh
python checks/commuting.py
python checks/xa-extensions.py
OPENBLAS_NUM_THREADS=1 python checks/thermal.py
```

The temperature model uses dimensionless units and synthetic data. The thermal design is exploratory. No instrument or physical specimen was used.

## Further work

- [X.A — Simultaneous probes](research/arity.md) gives a sharp rank-one theorem with nonzero leakage and a hierarchy for every number of signs from three onward. [Check](checks/arity.py) · [Results](results/arity.txt)
- [Archived 3D inspection experiment](research/plate3d.md) compares patterned illumination against flash and simple half fields at new defect locations. This is separate from the X.A core. [Check](checks/plate3d.py) · [Results](results/plate3d.txt)
