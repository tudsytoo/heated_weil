# Preparing the reading edition for deposit

These are research drafts. No deposit is implied by inclusion here. Check [Hexagon’s submission guidance](https://hexagonmath.org/about) and the version of each cited paper at release.

## Local workflow

1. From the repository root run `make -B all`, then `make verify`. The second command checks build logs, generated reading copies, vector illustrations and local manuscript links in the guides.
2. Run `make packages`. Each active TeX manuscript gets an individual source ZIP under `build/packages/` with a root main.tex and any needed vector graphics. Compiling with pdfLaTeX in a fresh directory requires multiple passes for references and contents. The five index pages and the two Markdown research manuscripts are excluded.
3. Read each final PDF alongside its [proof dependencies](review/lineage.md). Recheck named inputs, prior work and any exact certificates. Treat numerical examples separately. Include permanent identifiers for companion papers once available.

## Suggested sequence

Begin with **How many sites are needed for stable recovery from heat measurements?** and the short Milnor paper. For geometry, review the compact single-factor fluctuation calculation before the product argument. Release XII before relying on its synchronization lemma in XV. Link the two arithmetic volumes in both directions. The individual result and conditional tests have different hypotheses.

## Contributor record for each deposit

The edition follows the Andrew R. Sinton byline used on the earlier papers. Confirm names, consent, ORCID, author order and license for the specific work before submission. Retain the research-draft designation until the contributor has reviewed the proofs.

This edition used OpenAI ChatGPT and Codex in mathematical revision, editorial organization, figure generation, LaTeX builds and consistency checks. The repository records additional work in earlier drafts and reviews. The contributor should review that history and report the actual tools, the origin of the arguments, the parts personally understood and checked, and any remaining uncertainty for each submission. Automated checks and internal model reviews do not constitute independent peer review.

