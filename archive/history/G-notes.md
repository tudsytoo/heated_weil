# IV.G — independent review guide

Start with G-Edge-density.pdf. IV.F and IV.E are included for the earlier arguments and their assumptions. The constant in G supersedes the earlier two for a fixed level-one form at sufficiently large height. No starting height or record is claimed.

1. Check the disk derivative signs and the right semicircle in Section 2. The crucial improvement uses critical-line exponents 1/3 and 3/5 for the first two lifts. Verify the transfer at two shifts before letting the fixed small disk cutoff go to zero.
2. Check the order of limits in Section 4. The number of bad dyadic scales can depend on the desired accuracy. The strip thickness is fixed as a fraction of the radius. No uniform assertion for arbitrary shrinking thickness follows.
3. In Section 5 the prime intervals are fixed in scaled logarithmic coordinates as the heights tend to infinity. Only after taking that limit does the argument use recurrence at large integer indices. The use of a global log-free theorem controls the limiting divisor by horizontal depth, independently of the vertical cutoff.
4. The example in Section 6 only treats the continuum conditions described there. It provides no Euler product or evidence of actual off-line zeros. Its value is as a test of proof strategies.

Run python verify-density.py using standard Python 3 without disabling assertions. It certifies rational inequalities only. Run python check-model.py with NumPy and SciPy for a numerical test of the entire example. Reference outputs are included. Use pdflatex twice for each paper.
