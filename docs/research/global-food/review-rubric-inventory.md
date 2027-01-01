# Review notation inventory and repair workflow

This contributor tool checks score notation in the review files currently named by `targets.csv`. It supports the [global almanac research objective](README.md), including the requirement to apply the actual [research rubric](../../../.agents/skills/build-crop-knowledge/references/RUBRIC.md). It is not a source-fidelity audit, a crop score, a new knowledge schema or a substitute for reading the review.

Run from the repository root:

```sh
python scripts/review_rubric_inventory.py --write
python scripts/review_rubric_inventory.py
python -m unittest discover -s scripts -p test_review_rubric_inventory.py
```

`--write` regenerates the [queue](review-rubric-queue.md) and [JSON inventory](review-rubric-inventory.json). The default command checks that both exactly match the current inputs. A successful command means the inventory is current, not that findings are resolved. Review the output diff when a review or registry link changes; do not regenerate it as evidence that a crop passed.

## Scope and limits

The input join is target ID → `route_review`. A shared review is scanned once, preserving all linked target IDs. Blank review links remain visible. The report hashes the registry, current rubric and every scanned review. It does not hash or assess the concepts linked from those reviews. Superseded, unlinked and newly added specialist reviews outside this join remain unassessed. A linked review can contain several historical assessments; the tool cannot determine which passage supersedes another.

The parser recognizes ten slash-separated numeric/NR values. It excludes fenced examples, blockquotes and exact weight vectors next to a weight declaration. It records raw-range, partial-raw and alternative notation separately. It flags explicit `scale 0–5` declarations, above-four tuples, negative or out-of-bounds tuples, and non-half-point raw increments. Half-points still need a written justification, which the parser does not assess.

Numbers above four may be **weighted points**, not invalid raw ratings. Compatibility with the current ordered maxima does not establish that the author used the correct dimensions. Conversely, a vector outside those maxima may use a different order or scale; inspect it before concluding that the underlying horticultural content is wrong. Never mechanically divide a 0–5 assessment by five or weighted points by their maxima to manufacture a passing review.

For complete raw tuples with the literal code order declared in the document, the parser checks an immediately following `= total` against the current weights. It does not check Markdown table totals, compound sums, dimension-table scores, narrative order descriptions, passage evidence, deduction quality or release blockers. NR is never converted to zero. A review without a parsed tuple is routed to manual inspection, not declared absent or invalid. A file with no finding is not certified: dimension labels and unsupported claims can be wrong even when the numbers look ordinary.

## Repair sequence

1. Open the cited line, its table header, scale declaration and surrounding assessment scope. Establish whether it contains raw ratings, weighted points, a historical assessment or an explicitly incomplete review.
2. Compare the dimension meanings with the rubric, not just its letters. Preserve unknown or unreviewed dimensions as NR. A contribution need not invent FieldReports to earn usefulness or gap-readability credit.
3. Read the affected crop, tasks and evidence against original source passages. Repair misleading guidance before assigning replacement ratings. Structural checks cannot establish citation fidelity or task completeness.
4. Record a scoped new assessment and its evidence, limitations and checks. Preserve historical claims/reviews with clear correction or supersession history. Update the target's review link only when the new review is the appropriate navigation entry.
5. Regenerate this inventory, inspect changed joins and hashes, and continue unresolved crop, regional, climate and system research. Neither clearing this queue nor exhausting the current target list proves the global almanac complete.

## Initial inspection, 2027-01-01

Baseline: working tree after `8f991b5`. The preceding turn repaired the chestnut mushroom collection and replaced its nonstandard assessment with the current rubric. This pass creates a reproducible queue for the larger review set rather than assuming that other old scores are valid.

The settled scan covers 520 unique review files linked by 557 target rows. Sixty-two files, representing 81 target rows, have notation findings or require manual parsing. All target rows currently have a review link. These counts concern navigation and syntax, not distinct taxa, supported growing routes or reviewed concepts.

Manual examples inspected:

| Review | Finding and next action |
| --- | --- |
| [Culinary barleygrass](barleygrass-culinary-review.md) | Explicitly declares a 0–5 scale and uses different dimension meanings. Reinspect the crop/evidence and reassess; scaling its old mean cannot repair the rubric. |
| [Almond mushroom](almond-mushroom-review.md) | Values fit weighted maxima, but S means substrate and T means safety, whereas the current rubric uses source fitness and task completion. G penalizes absent field reports instead of assessing actionable gaps/readability. Review claims and tasks before replacing this assessment. |
| [Amaranth microgreens](amaranth-microgreens-review.md) | Weighted point table changes several dimension meanings. A high total and structural pass do not resolve that difference. |
| [Acerola](acerola-review.md) | Ten-number rows do not fit the current raw scale or ordered weighted maxima. Establish the intended order and reassess the actual entities; do not relabel the columns and keep the old total. |
| [Chard microgreens](chard-microgreens-review.md) | Deliberately withdraws the overall score and uses NR, linking separate task reviews. Its no-tuple finding is a parser limitation, not a discovered rubric violation. |
| [Anise myrtle](anise-myrtle-review.md) | Gives the dimension order in ordinary words. The parser does not require literal codes to regard a review as legitimate; automatic direct-total checks are simply unavailable without its recognized code declaration. |

The remainder of the queue has not received a semantic review in this pass. No crop claim, historical score or target status was changed. This work adds a small rubric reference explaining the mechanical check and its limits; it does not add an approval gate or change the scoring standard.

## Validation

All 13 focused unit tests passed, covering raw arithmetic, possible weighted points, NR, declarations, half-points, excluded examples, unparsed tables, shared reviews, missing links, changed snapshots, stale generated output and invalid registry paths/IDs. Regeneration followed by the default freshness check passed. Checked 149 local documentation links and the exact registry-to-review join, including exclusion of the superseded chestnut review. All 27 route-map records/snapshots and registry integrity checks passed unchanged. Diff whitespace passed. No bundle content changes are part of this increment, so canonical/copied-bundle checks are not evidence required for this administrative tool. Full OKF/PROV conformance, source truth, whole-collection rubric validity, field performance and global coverage remain untested.
