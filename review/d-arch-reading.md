# Reading Proposition 6 on the close-d-arch branch

27 December 2026 · [Reviewed revision 316fb27](https://github.com/tudsytoo/heated_weil/blob/316fb27d83d5208b8e9d6cc4a8ad28805190b3e4/papers/VI-Hybrid-reductions.tex) · [Corresponding test](https://github.com/tudsytoo/heated_weil/blob/316fb27d83d5208b8e9d6cc4a8ad28805190b3e4/checks/d-arch-check.py)

**Status.** The branch supplies an explicit proof in place of the D-Arch hypothesis in [966d27f](https://github.com/tudsytoo/heated_weil/blob/966d27f94063599c39d33daeed1f5a0aa02d3f2a/papers/VI-Hybrid-reductions.tex). The integrated draft implements the edits below, adds a polynomial spectral mass argument and specifies the reflected dual-square test. This is a focused review, not certification of all dependencies of Theorems 12–15.

## What I checked

The gamma recurrence shifts each numerator argument by 11, leaving real part at least 3/4 on the stated tube. The reciprocal denominator is entire. The polynomial compensation approximates the inverse regularizer rather than Taylor expanding the oscillating factor. This is the key distinction from the earlier matched-ratio argument.

For the leading phase, tangent vectors have coordinate sum zero. Differentiating the sum of $r_j\log |r_j|$ gives precisely the log ratios against T after removing the common constant. At regular centers these are bounded. The extra phase therefore costs a bounded term on the directions giving logarithmic gains. It cannot simply be put into a slowly varying amplitude on the original ball.

On the asymmetric contour $(-2C+1/2,-C-1/2)$ the two separate tail exponents are $-3C+1/2$ and $-5/2$. The first-residue exponent at its last pole is $2(-C-1/2)+(2C-1)-1=-3$. These inequalities are compatible with the distributional contour argument in IV.D §2, including reflection at an integral sum in mixed signs. The two-variable cancellation in case 4C(i) uses that the derivative in the second Mellin variable has coefficient one half. The terms involving the other two spectral coordinates then disappear.

## Edits applied in the integrated draft

1. Reduce to $0<\delta\le1$ by monotonicity before defining the bump and separation scales. The displayed general parameter range alone need not imply $T^{1-\delta/4}\gg T^{\delta/10}$. If shrinking δ changes a truncation exponent, choose the larger common polynomial range first.
2. In case 4B retain the powers of $M_i=\max(T,|t_i|)$ for integration, not just pointwise decay. In the unbounded tail with small sum the two scales are comparable. On a dyadic shell $M\gg_\Omega T$ the six numerator factors contribute $M^{3(\sigma_1+\sigma_2)-3}$, and the small-sum strip has area $O(M\Lambda)$. This is summable. In 4D replace the literal bound $2^{-C_0}$ for the bracketed ratio with $O_{C_0}(1)$, which suffices because the contour is fixed.
3. The first dual moment paragraph quotes individual arguments of order $T^{2+\varepsilon}$. That alone does not yield the long-element cutoff. Write the product calculation explicitly. With $Q=pT^3$, $n\le Q^{1/2+\eta}$, $Y\le\sqrt{pT}$ and the single extra factor p from the root number, $m_1m_2r_1r_2\le pnY$. Since both long moduli are multiples of p, $|y_1y_2|\le nY/p\le T^2Q^\eta$. The smaller weighted monomial is at most $|y_1 y_2|^{1/4}\le T^{1/2}Q^{\eta/4}$, leaving a power margin for small η depending on β. Include the index allocation in the proof.
4. The numerical test passes. Its reported leading coefficients are asymptotic, with additive bounded errors before division by $\delta\log T$. The finite samples do not attain every printed threshold. Label the leading coefficients separately from the weaker finite test assertions. The numerical integral is a diagnostic, not a verification of uniform estimates on every residue and contour.

I found no decisive obstruction to the phase mechanism in this reading. A final referee check should still trace the full weighted spectral replacement error through the oldform and continuous spectra, and each remaining ramified short-cell application against the precise indexing convention.
