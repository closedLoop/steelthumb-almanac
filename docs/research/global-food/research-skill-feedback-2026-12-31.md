# Research skill feedback — 2026-12-31

Previous goal turn was progress: carob spacing correction 72dbf5d is committed and pushed, with a clean starting worktree. Two inspected-source corrections revealed recurring authoring risks. This update applies the user's earlier request to reflect research feedback into the provided skill.

The [carob review](carob-review.md) records the original-source inspections, correction scope and checks. Storage correction 615675a separates an introductory processing percentage and laboratory setup from a validated household method. Spacing correction 72dbf5d exposes a density/layout mismatch already present in the source and removes a misleading one-dimensional quantity. Neither finding is a new field outcome.

Updated contributor guidance:

- [Research strategies](../../../.agents/skills/build-crop-knowledge/references/research.md#check-quantitative-transfers-before-authoring): distinguish the role of numbers, inspect storage applicability, check dimensional arithmetic, preserve source inconsistencies, and propagate corrections through all reader-facing locations.
- [Authoring checks](../../../.agents/skills/build-crop-knowledge/references/authoring.md): link quantity review to the new checks.
- [Rubric](../../../.agents/skills/build-crop-knowledge/references/RUBRIC.md): clarify two concrete examples of an existing misleading-quantity blocker without changing weights or introducing approval gates.

These instructions remain outside the installable OKF bundle. No new ontology field, validation framework or crop-specific horticultural rule was introduced. The grid formula is scoped to one plant per rectangular position; it is not a suitability recommendation. The changes supplement existing evidence inspection rather than replace it with numerical consistency alone.

Expected improvement: reviewers ask what a number establishes before turning it into an actionable setting, and check cards/source summaries when repairing a claim. Actual effect on future authoring is untested. Complete global crop, regional and system coverage remains the active objective.

Validation: PASS for 11 relative links across the four edited documents, the new section anchor, rectangular-grid arithmetic and `git diff --check`. No bundle files or metadata changed; bundle checks were not rerun for this contributor-documentation-only update. Skill effectiveness and prevention of future evidence-transfer errors remain untested.
