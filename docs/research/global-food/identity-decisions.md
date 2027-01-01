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

## Global food-and-drink build-out disambiguations, 2026-11-14

The 159-crop expansion keeps ambiguous trade and common names separated into distinct taxon/purpose hubs and reviews:

| Registry IDs | Disambiguation & separation | Linked crop & review hubs |
| --- | --- | --- |
| `safou`, `african-plum` | Keeps Burseraceae butterfruit/bush pear (*Dacryodes edulis*, roasted/boiled oily mesocarp) separate from Lamiaceae African black plum (*Vitex doniana*, sweet black drupes and coppiced leafy shoots) and excludes toxic Afromontane *Prunus africana* red stinkwood. | [Safou](../../../skills/steelthumb-almanac/references/crops/safou.md) ([review](safou-review.md)); [African plum](../../../skills/steelthumb-almanac/references/crops/african-plum.md) ([review](african-plum-review.md)) |
| `agretti`, `land-seaweed-salsola` | Separates Mediterranean barba di frate (*Soda inermis*, syn. *Salsola soda*, notoriously short-lived seed) from Japanese okahijiki (*Salsola komarovii*). | [Agretti](../../../skills/steelthumb-almanac/references/crops/agretti.md) ([review](agretti-review.md)); [Land seaweed Salsola](../../../skills/steelthumb-almanac/references/crops/land-seaweed-salsola.md) ([review](land-seaweed-salsola-review.md)) |
| `chestnut-mushroom-cultivated-pholiota`, `chestnut`, `button-cremini-portobello` | Keeps primary wood-decomposer *Pholiota adiposa* fungi fruiting bodies distinct from *Castanea* tree nuts and brown *Agaricus bisporus* cremini mushrooms. | [Chestnut mushroom Pholiota](../../../skills/steelthumb-almanac/references/crops/chestnut-mushroom-cultivated-pholiota.md) ([review](chestnut-mushroom-cultivated-pholiota-review.md)); [Chestnut](../../../skills/steelthumb-almanac/references/crops/chestnut.md) ([review](chestnut-review.md)); [Button/cremini/portobello](../../../skills/steelthumb-almanac/references/crops/button-cremini-portobello.md) ([review](button-cremini-portobello-review.md)) |
| `chicory-root`, `chicory-forcing` | Separates field-grown roasted beverage root chicory (*Cichorium intybus* var. *sativum*) from cellar/dark-room forced chicon witloof routes. | [Root chicory](../../../skills/steelthumb-almanac/references/crops/chicory-root.md) ([review](chicory-root-review.md)); [Forced chicory](../../../skills/steelthumb-almanac/references/crops/chicory-forcing.md) ([review](chicory-forcing-review.md)) |
| `cape-gooseberry`, `ground-cherry` | Separates taller Andean perennial goldenberry (*Physalis peruviana*, with unripe green fruit solanine caution) from low annual husk ground cherries (*Physalis pruinosa* / *P. grisea*) and *Ribes* gooseberries. | [Cape gooseberry](../../../skills/steelthumb-almanac/references/crops/cape-gooseberry.md) ([review](cape-gooseberry-review.md)); [Ground cherry](../../../skills/steelthumb-almanac/references/crops/ground-cherry.md) ([review](ground-cherry-review.md)) |
| `kapoor-temperate-tulsi`, `vana-tulsi`, `holy-basil` | Keeps temperate fast-seeding *Ocimum × africanum* (`kapoor-temperate-tulsi`) and perennial shrubby clove/eugenol *Ocimum gratissimum* (`vana-tulsi`) distinct from sacred Rama/Krishna *Ocimum tenuiflorum*. | [Kapoor/Temperate tulsi](../../../skills/steelthumb-almanac/references/crops/kapoor-temperate-tulsi.md) ([review](kapoor-temperate-tulsi-review.md)); [Vana tulsi](../../../skills/steelthumb-almanac/references/crops/vana-tulsi.md) ([review](vana-tulsi-review.md)); [Holy basil](../../../skills/steelthumb-almanac/references/crops/holy-basil.md) ([review](holy-basil-review.md)) |
| `currant`, `blackcurrant`, `redcurrant`, `whitecurrant` | Retains `currant` intentionally unlinked (`queued`) as the umbrella discovery row while linking specific fruit crops `blackcurrant` (*Ribes nigrum*) and *Ribes rubrum* forms `redcurrant` and `whitecurrant`. | [Blackcurrant](../../../skills/steelthumb-almanac/references/crops/blackcurrant.md) ([review](blackcurrant-review.md)); [Redcurrant](../../../skills/steelthumb-almanac/references/crops/redcurrant.md) ([review](redcurrant-review.md)); [Whitecurrant](../../../skills/steelthumb-almanac/references/crops/whitecurrant.md) ([review](whitecurrant-review.md)) |

## Western golden currant discovery, 2026-12-31

Added [western golden currant](../../../skills/steelthumb-almanac/references/crops/golden-currant.md) as `golden-currant`, status `researching`, with [partial-route review](golden-currant-review.md). The inspected landscape source uses Ribes aureum var. aureum; OSU flags confusion with Ribes odoratum nursery names. This does not settle modern taxonomic synonymy or identify all named clove-currant cultivars. The `currant` umbrella remains queued and unlinked. No distinct-species count or completed fruit route follows from this new candidate.

### Golden currant Kew mapping follow-up, 2026-12-31

Original POWO records now inspected: var. aureum is accepted; Ribes odoratum is a synonym of accepted var. villosum in Kew/WCVP 2026. The [dated claim](../../../skills/steelthumb-almanac/references/crops/golden-currant.md#kew-taxonomy) owns this mapping. This resolves the named-authority lookup from the prior entry, not nursery-stock identity or interchangeability of growing methods. No additional species is counted and the currant umbrella remains open.

## Clove-currant target, 2026-12-31

Added `clove-currant` for the documented var. villosum food purpose, separate from the western `golden-currant` hub. The original Kew accepted-name/synonym record and NRCS heading support this scoped distinction; actual stock identity still requires confirmation. See the [review](clove-currant-review.md) and [crop](../../../skills/steelthumb-almanac/references/crops/clove-currant.md). This is a variety/purpose split, not an additional species assertion. The generic currant umbrella remains queued, and global coverage remains unassessed.
