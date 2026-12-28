# Two thresholds at the Maass edge

Fix a level-one Hecke–Maass cusp form as in the paper. Imagine marking a standard zero $\beta+i\gamma$ near the vertical line $\Re s=1$. Its horizontal distance is $1-\beta$. To compare different heights, magnify that distance by $\log|\gamma|$.

$$x=(1-\beta)\log|\gamma|.$$

![The lower limiting depth bound and the wider range in which conditional tests apply.](figures/depth.svg)

**What is excluded?** The working proof in [Section 20](pdf/H-Maass-ladders.pdf) gives $\liminf x>0.348$ as the height tends to infinity. This is an asymptotic statement for a fixed form.

**What if a zero survives?** Section 19 gives at most one positive-ordinate standard zero with depth at most 0.420 between $T$ and $T^2$ for sufficiently large $T$. The [companion](pdf/H2-Prime-tests.pdf) asks what such a zero would imply. The tests concern short prime sums, values near the ordinate and other nearby zeros. A zero of depth 0.39 would pass the first numerical threshold and still face these tests. Its existence is unknown.

## How to check the argument

1. In IV.H §2 set the channel and height. The local estimates called IV.G now appear at the end of the same volume.
2. Follow the phase estimates in §§7 and 13 to the support comparison in §18, the isolation argument in §19 and the single-zero test in §20.
3. In the companion, §§21–29 compare prime oscillations. Sections 30–35 track consequences at other scales and the limit of linear tests.

## A separate question about averages

[Centered density](pdf/D-Centered-density.pdf) and [hybrid reductions](pdf/VI-Hybrid-reductions.pdf) vary the form. Check the family weight, conductor and height range before applying an average. For tools see [moments](pdf/III-Schatten-ladder.pdf), [detectors](pdf/A-Frequency-and-detectors.pdf), [Hermite inversion](pdf/B-Hermite-inversion.pdf), [reciprocal variance](pdf/C-Reciprocal-variance.pdf) and [phase conventions](pdf/V-Prime-phases.pdf).

These restrictions leave the generalized Riemann hypothesis open. [Return to the other questions](README.md).
