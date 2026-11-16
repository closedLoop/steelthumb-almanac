# Tamarillo (`Solanum betaceum`) — Global Food Knowledge Review

- **Target slug:** `tamarillo` (`fruit-and-nut`)
- **Collection files:**
  - `skills/steelthumb-almanac/references/crops/tamarillo.md` (`Crop`)
  - `skills/steelthumb-almanac/references/procedures/establish-tamarillo.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/procedures/care-for-tamarillo.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/procedures/harvest-tamarillo.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/sources/tamarillo-research.md` (`Source`)
- **Rubric Rating:** `10/10/13/4/9/14/10/5/9/9` (**93 / 100**)

## Rubric Scorecard

| Code | Dimension | Score | Max | Basis in Collection |
| --- | --- | --- | --- | --- |
| I | Identity, Taxonomy & Scope | 10 | 10 | *Solanum betaceum* Cav. (syn. *Cyphomandra betacea*, Solanaceae); growth stature, seed vs cutting habit differences |
| S | Site, Climate & Soil | 10 | 10 | Frost intolerance (`-2.2 C` / `28 F` kills young trees), cool `>10 C` / `1,000-2,000 m` zone, `"wet feet"` hypoxia sensitivity, mandatory pre-established windbreaks |
| F | Flowering, Pollination & Phenology | 13 | 15 | Fast `1.5-2 yr` bearing on new wood, peak years `3-4`, practical `5-6 yr` turnover (rarely `11-12 yr`), spring vs autumn pruning shifting harvest windows |
| C | Cultivars & Propagation | 4 | 5 | Seed (`~100,000/kg`, upright trunk) vs `45-75 cm` woody cuttings (bushy, wind-stable, high viral-carryover risk); named cultivar trials still thin |
| Q | Planting & Orchard Layout | 9 | 10 | Regional spacing divergence preserved cleanly (`1.2-1.5 m` India, `0.8 x 2.0 m` thinned, `1.5-1.8 x 2.5-3.0 m` windy, `2.5-3.0 m / 4.25 m` NZ paired rows, `5.0 m` rich); potato/tomato buffer distance |
| T | Training, Care & Inputs | 14 | 15 | Year 1 seedling heading (`0.9-1.2 m`), annual new-wood cutting back of fruited limbs, strict zero deep root cultivation rule + heavy organic mulch & summer drip |
| D | Diagnostics, Pests & Diseases | 10 | 10 | Deep molecular pathology from Jaramillo 2011 (`Potyvirus`, `CMV`, `PLRV`, `ToMV`, `ToRSV`, `TSWV`, potato `PVYNTN`/`PLRV` >96-97% match), `TaMV`/"bootlace", *Xiphinema* & *Meloidogyne* nematodes, wind-burn vs frost, `"wet feet"`, powdery mildew, *Colletotrichum* |
| G | Harvest, Storage & Culinary Prep | 5 | 5 | `20-30 kg/tree` benchmark, `~1.3 cm (1/2 in)` stem clip (noting Morton `12.5 cm` erratum), **4-minute boiling water scald** to strip bitter skin from stem end, seed straining & non-porous boards |
| O | Safety, Lookalikes & Food Chemistry | 9 | 10 | Tough bitter inedible skin warning, indelible wood-staining juice alert, bitter flat seeds, exclusion of unripe green *Solanum* stages |
| N | Source Quality & Evidence Traceability | 9 | 10 | `9` verified HTTP-`200` primary/institutional sources (USDA GRIN, RHS x2, Purdue Morton, RNZIH, ICRAF Uganda, *Trop. Plant Pathol.*, UC IPM x2) |

## Narrative Walk

Tamarillo combines tree stature with delicate Solanaceae physiology: shallow roots refuse deep hoeing and drown within days on compacted flat ground, brittle wood snaps without pre-planted windbreaks, and flowers fruit solely on new shoots formed after annual heading pruning. The sharpest clinical upgrade in this collection comes from pairing Morton/RNZIH horticultural notes with Jaramillo et al.'s Colombian viral epidemiology and UC IPM nematode vectors: nearly all declining Andean trees carry multi-virus stacks (`PVY`/`TaMV` + `CMV` + `PLRV` + `ToRSV`), with tamarillo isolates matching neighboring **potato** strains closely. In the kitchen, Morton's explicit `4-minute` boiling-water peel and indelible juice stain caution turn a notoriously astringent raw skin failure into reliable sweet-tart compotes, chutneys, and sauces.

## Remaining Actionable Gaps

- **Named cultivar cold/virus comparison:** Direct New Zealand cultivar performance metrics (`'Oratia Red'`, `'Bold Gold'`, `'Laird's Large'`) could not be confirmed (`treecrops.org.nz` redirected `302`) -> affects red-vs-gold skin bitterness and frost survival -> seek accessible NZ Plant & Food Research extension notes.
- **Age-specific orchard fertilizer table:** Quantitative annual N-P-K dosing calibrated for mulched shallow feeder zones remains general -> affects container and sandy-loam feeding programs.

## Validation Note

Validated via `audit_crop.py` across the assigned cluster (`0` errors on `tamarillo` in `check_bundle.py`; unrelated files from parallel clusters in the shared repo fail global `check_bundle.py`). All `9` cited URLs returned HTTP `200` and were read prior to authoring.
