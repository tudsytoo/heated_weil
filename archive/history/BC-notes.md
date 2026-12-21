# Papers IV.B and IV.C — second revision

These two papers replace the corresponding drafts in Maass-revisions.zip. Papers III, IV.A and IV.D are unchanged. Run pdflatex twice on each source. Run python checks.py, python pencil.py and python localcheck.py with NumPy and SciPy. Small floating point changes are expected.

- IV.B section 4 uses one real symmetric matrix, the oscillator scale and a specified number of retained pairs. The algorithm receives no true locations or orders. The test creates the input from synthetic data. Its output includes deliberate failures as the separation decreases. The finite bound needs an independent noise and tail estimate and certified suprema. The experiment reports actual errors and does not validate those suprema.
- IV.C equation (14) concerns the maximum over a whole band of unit log intervals. A peak somewhere in every band does not imply a peak in every unit interval. The final section trades reciprocal coefficients for Liouville-twisted Hecke coefficients. The local check tests algebra and quadrature on artificial inputs only. It does not address asymptotic cancellation.
- Independent review should prioritize the uniform tail estimate in (15), the multiplication-pencil residue error, and the absolute noise scale. No claim of priority or individual GRH proof is made.
