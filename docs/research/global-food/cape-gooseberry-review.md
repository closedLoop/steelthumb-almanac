# Cape Gooseberry (`Physalis peruviana`) — Global Food Knowledge Review

- **Target slug:** `cape-gooseberry` (`fruit-and-nut`)
- **Collection files:**
  - `skills/steelthumb-almanac/references/crops/cape-gooseberry.md` (`Crop`)
  - `skills/steelthumb-almanac/references/procedures/establish-cape-gooseberry.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/procedures/care-for-cape-gooseberry.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/procedures/harvest-cape-gooseberry.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/sources/cape-gooseberry-research.md` (`Source`)
- **Rubric Rating:** `10/9/12/4/9/14/9/5/10/9` (**91 / 100**)

## Rubric Scorecard

| Code | Dimension | Score | Max | Basis in Collection |
| --- | --- | --- | --- | --- |
| I | Identity, Taxonomy & Scope | 10 | 10 | *Physalis peruviana* L. (Solanaceae, syn. *P. edulis*); explicitly cross-linked and separated from low annual *P. pruinosa*/*P. grisea* (`crops/ground-cherry.md`) and unrelated woody *Ribes* (`crops/gooseberry.md`) |
| S | Site, Climate & Soil | 9 | 10 | Frost limits (`-0.75 C` / `30.5 F` South Africa kill vs Zone `8+` perennial / north summer annual), sandy/gravelly medium-to-poor drained loam rule against heavy nitrogen/alluvial wetness |
| F | Flowering, Pollination & Phenology | 12 | 15 | `70-80 d` warm temperate start vs slower cool northern ripening than `10-11` wk *P. pruinosa*, specialist bee pollination (*Colletes*, *Lasioglossum*), rank growth blossom/color suppression |
| C | Cultivars & Propagation | 4 | 5 | `5,000-8,000` seeds/oz (`150-300`/berry) vs `37.7%` hormone-treated `1`-yr stem cutting rooting for Long Ashton `'Golden Berry'`; more South American cultivar performance trials desirable |
| Q | Planting & Orchard Layout | 9 | 10 | Regional spacing divergence kept intact (`0.45 x 0.9 m` India vs `0.6-0.9 x 1.2-2.4 m` South Africa); rotation buffer from tomatoes/potatoes/ground cherries |
| T | Training, Care & Inputs | 14 | 15 | Intentional withholding of late nitrogen/heavy water, tall (`0.9-1.8 m`) stake/two-wire cane support above wet soil, `1-2` yr block turnover |
| D | Diagnostics, Pests & Diseases | 9 | 10 | Excess-N leafy sterility diagnostic, flat-clay wet-root rot, cutworms, red spider mites, flea beetles, whiteflies, powdery mildew, potato tuber moth near potatoes, multi-year viral carryover |
| G | Harvest, Storage & Culinary Prep | 5 | 5 | Dry straw-tan husk + golden-orange cue, strict dry-weather/dew-free pick (or sun-dry), months-long intact-husk ventilated storage, washing sticky **withanolide glycosides**, fresh/jam/salsa uses |
| O | Safety, Lookalikes & Food Chemistry | 10 | 10 | Explicit NC State **high-severity solanine/solanidine poison warning** across green unripe fruits, husks, stems & leaves; Australian cattle deaths; guinea-pig aqueous leaf extract `LD50 ~ 1,280 mg/kg` |
| N | Source Quality & Evidence Traceability | 9 | 10 | `8` verified HTTP-`200` primary institutional & toxicology sources (RHS x2, NParks, Penn State, UADA, Purdue Morton, NC State Poison Toolbox, Kasali `PMC3793154`) |

## Narrative Walk

Because `"Cape gooseberry"` and `"ground cherry"` are routinely conflated in seed catalogs and kitchen blogs, this collection anchors taxonomic boundaries up front: *Physalis peruviana* (`0.9–1.8 m` upright/spreading perennial bush, cross-linked to `crops/ground-cherry.md` inside the OKF bundle) behaves quite differently from both compact `10–11` week annual *P. pruinosa* and temperate prickly *Ribes* gooseberries (`crops/gooseberry.md`). Agronomically, *P. peruviana* upside-down-surprises tomato growers: fertile nitrogen-rich beds produce towering fruitless greenery, whereas lean well-drained sandy loam yields abundant straw-tan husks enclosing high-aroma golden berries. Most critically, multiple institutional poison registries and toxicology records back the non-negotiable culinary rule: discard all bitter husks and unripe green berries (solanine/solanidine risk) and rinse sticky withanolide glycosides off strictly golden-orange ripe fruit.

## Remaining Actionable Gaps

- **Empirical fertility thresholds:** Quantitative soil-N/K cutoffs separating productive sandy-loam fruiting from over-vegetative rank bushes need controlled field data.
- **Commercial cultivar benchmarks:** Direct institutional yield/brix comparisons across Andean (`'Dorada'`, regional Colombian ecotypes) vs `'Golden Berry'` clonal stock would strengthen cultivar selection (`C`).

## Validation Note

Validated via `audit_crop.py` across the assigned cluster (`0` errors on `cape-gooseberry` in `check_bundle.py`; unrelated files from parallel clusters in the shared repo fail global `check_bundle.py`). All `8` cited URLs returned HTTP `200` and were verified directly via `fetch_source.py` prior to authoring.
