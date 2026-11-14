# Candidate identity decisions

Author review: Codex, 2026-09-28. Scope: three overlapping pairs flagged in the original global registry. These decisions organize future research; they do not certify cultivation, identify an unknown plant, or establish globally interchangeable vernacular names. The registry remains a list of names and purposes, not a distinct-species count.

## Inspected evidence and decisions

| Registry IDs | Inspected identity evidence | Research ownership decision | Distinctions retained / next work |
| --- | --- | --- | --- |
| `chinese-chives`, `garlic-chives` | RHS, **Choosing What To Grow**, identifies both common names with *Allium tuberosum*. The same passage identifies ordinary chives as *A. schoenoprasum*. [RHS chives guide](https://www.rhs.org.uk/herbs/chives/grow-your-own). | Use `garlic-chives` as the administrative lead; plan one crop hub, with both names discoverable. | Keep the `chives` target separate. Leaf, flowering-stem and blanched production require their own evidence; species identity alone does not supply those routes. Inspect Chinese/Japanese/Korean cultivar and production sources before writing regional directions. |
| `lulo`, `naranjilla` | MNHN's **Lulo** heading and opening identify lulo/naranjilla as *Solanum quitoense* Lam. [MNHN botanical profile](https://www.mnhn.fr/en/lulo). | Use `naranjilla` as administrative lead; plan one crop hub with both names. | This administrative choice does not privilege one region's name. Verify actual cultivars, related species and marketed hybrids before assigning their growing or fruit-use claims. Seek Colombian and Ecuadorian production sources. |
| `ube`, `yam-dioscorea-alata` | Philippine DOST-FNRI Food ID **B020**, identity fields, names purple yam *Dioscorea alata* and gives Ubi/Ube. [PhilFCT report](https://i.fnri.dost.gov.ph/fct/library/report/3187). ATI Regional Training Center 7's **How to Grow UBI**, PDF page 5, identifies ubi as *D. alata* and describes several selections with differing tuber-color attributes. [ATI brochure](https://ati2.da.gov.ph/ati-7/content/sites/default/files/users/user16/ATI7%20UBI%20brochure_SERIES%201%20%281%29.pdf). | Use `yam-dioscorea-alata` as the species-level administrative lead; retain `ube` as a Philippine name/purpose entry feeding the same future hub. | Do not erase Philippine cultivar, provenance, color and culinary-purpose distinctions. Other yam species and sweet potato remain separate. Identify actual planting material and source-specific preparation before authoring edibility or harvest claims. |

Each cited passage was opened and inspected, not inferred from search snippets. The ATI brochure is Volume 1, Series 1; its bibliography includes a 2017 access date, which is not a confirmed publication date. Its planting text is a future cultivation lead, not a completed route review. The linked FNRI report's identity fields support the name mapping; its nutrient values and edible-portion estimate were not imported.

The original BPI-library UBE PDF returned 404; a PCAARRD crop page also failed in the reader. Neither is claimed as inspected evidence. The accessible ATI and FNRI artifacts support the yam decision. Kew's general *D. alata* page was opened but does not carry the local-name decision above.

## Registry application

All six original rows remain, with their existing IDs, categories, discovery basis, `queued` status and `unassessed` global coverage. Their `next_action` fields now name the shared research owner and this decision record. No nonexistent crop profile or route review is linked. Once an actual hub is authored, link both relevant rows to it and retain purpose-specific unfinished work.

This preserves source/discovery history and user-facing names without implying that six rows represent six different crops. It does not merge every taxon or local usage behind a common name. The existing roselle rows already share a real hub and were not changed.

## Review and validation

Identity/source-fitness gate: **pass for these three scoped mappings**, based on the exact inspected passages. Cultivation/task rubric: **not assessed**—no new crop route was created by this administrative pass. No rating or completion status is inferred from the mapping.

Remaining identity work includes other vernacular groups, cultivar groups, seed/leaf purposes and microgreen-stage targets. Full global coverage requires continued reconciliation against regional inventories; these three decisions do not establish an exhaustive taxonomy.

- Registry renderer/checker: **PASS — 440 candidate records, 52 linked profiles, 22 system queues**.
- Focused row-state check: **PASS — all six affected rows remain queued/unassessed, with no invented profile or route-review links**.
- `git diff --check`: **PASS**.
- No installed OKF concepts or schema changed; bundle validation was not repeated for this contributor-only change.

The global goal remains active. Nothing was committed or published.

### Subsequent garlic-chives authoring

The [garlic-chives review](garlic-chives-review.md) now supports a real shared hub for Chinese/garlic chives. Those two rows have advanced to scoped-draft; the queued-state check above records their earlier identity-only state. Lulo/naranjilla and ube/Dioscorea alata remain queued.

## Whitecurrant and redcurrant, 2026-09-28

The inspected RHS whitecurrant guide identifies whitecurrants as forms of redcurrant, Ribes rubrum. The registry keeps separate practical crop entries for pale-fruit selection and harvest decisions; this is not a distinct-species count. [Whitecurrant](../../../skills/steelthumb-almanac/references/crops/whitecurrant.md) reuses source-supported RHS pruning and sawfly owners without extending Ontario redcurrant branches by inference. Named Blanka is a cultivar linked to the whitecurrant practical crop entry. Global botanical synonym normalization remains a separate inventory task.


### Subsequent greater-yam / ube authoring, 2026-09-28

The [greater-yam review](greater-yam-review.md) now accompanies one real Dioscorea alata hub. Both `yam-dioscorea-alata` and `ube` link to it with `researching` status and `unassessed` global coverage. The earlier queued-state checks above are historical. Philippine cultivar, color and food-purpose work remains open; the shared link does not make these distinct species.
