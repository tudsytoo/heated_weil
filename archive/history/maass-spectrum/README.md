# Arithmetic filtrations and the Maass spectrum

Research draft • 17 December 2026

Start with the PDF overview. The three source notes are ordered as follows.

1. JJSL-Maass-transfer.md states the explicit coefficient model and proves the transfer for two upper branches. The model uses selected terms from the earlier corank expansion. A separate audit of that unfolding remains appropriate.
2. JJSL-Maass-family.md derives a result for a varying family. The harmonic averages include both parities.
3. JJSL-rank-two-descent.md develops the filtered energy. In particular §§9–11 give the growth exponent, the conditional mean constant and localization to integer scales. Those sections are a priority for independent review.

The plan is included for context. The notes were expanded as new calculations suggested sharper questions. The report gives a criterion, a known-region benchmark, and numerical checks. It does not prove a new fixed zero-free strip or GRH.

## Rerunning the tests

Python 3 with NumPy, SciPy, mpmath and Matplotlib is sufficient. Run from the archive root. All numbers are floating-point diagnostics. None of the scripts assumes access to the original research repository or downloads any data.

~~~sh
export OPENBLAS_NUM_THREADS=1
python checks/support_check.py
python checks/rank_one.py > checks/rank_one.csv
python checks/secondary.py
python checks/family.py 7
python checks/positive.py
python checks/shells.py
~~~

The support check enumerates signed primitive matrices. The first gamma-integral script represents the two-term coordinate approximation, with exponentially small arithmetic factors omitted. The family script checks coefficient constants and the limiting covariance. It does not sample a spectrum of forms. The positive kernel check uses independent quadratures. The shell script uses triangular representatives with four evaluation points per case and tests the Hecke subtraction, not the full cone integral.

For the two large Fourier runs use the following commands. For a quick check replace 23 and 22 by 14 and omit the figures command. The full runs use significant memory for real FFTs. The arrays are regenerated locally and are not included in the archive.

~~~sh
export OPENBLAS_NUM_THREADS=1
python checks/maass.py 23 odd.npy
python checks/even.py 22 even.npy
python checks/zeros.py odd.npy
python checks/figures.py odd.npy even.npy checks
~~~

The raw output of the odd zero script retains the axis pole at zero in its residual. The figure script additionally includes that term, the pole at minus one and the first pair of trivial zeros for the odd example. The even script includes those residue corrections directly. The two sign-change scans use quadrature and are not proofs of completeness. The most direct comparison underlying the plotted points is checks/curves.csv. Minor rounding differences are expected across platforms.

## Recreating the PDF

The source documents and plots are included. With Pandoc, Python 3 and a working pdfLaTeX distribution available, run the following.

~~~sh
python typeset.py
cd build
pdflatex -halt-on-error study.tex
pdflatex -halt-on-error study.tex
~~~

The page-one overview and Part IV live in typeset.py. The analytical notes are converted from Markdown. The earlier Library references supply background on the Eisenstein interpretation but are not required for compiling the report.
