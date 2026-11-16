# Bael (`Aegle marmelos`) — Global Food Knowledge Review

- **Target slug:** `bael` (`fruit-and-nut`)
- **Collection files:**
  - `skills/steelthumb-almanac/references/crops/bael.md` (`Crop`)
  - `skills/steelthumb-almanac/references/procedures/establish-bael.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/procedures/harvest-bael.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/sources/bael-research.md` (`Source`)
- **Rubric Rating:** `9/9/14/5/9/14/9/4/9/9` (**91 / 100**)

## Rubric Scorecard

| Code | Dimension | Score | Max | Basis in Collection |
| --- | --- | --- | --- | --- |
| I | Identity, Taxonomy & Scope | 9 | 10 | *Aegle marmelos* (L.) Corr., Rutaceae; explicitly separated from *Limonia acidissima* ("wood apple"); named clonal selections distinguished from variable thorny seedlings |
| S | Site, Climate & Soil | 9 | 10 | Dry-season induction prerequisite, `-6.7 to 48.9 C` mature range, `pH 5.0-8.0`, limestone/rocky/alkaline drought tolerance |
| F | Flowering, Pollination & Phenology | 14 | 15 | April-May bloom after deciduous leaf flush; `10-11` month fruit fill to next dry season (Feb early cultivars, Mar-Jun main) |
| C | Cultivars & Propagation | 5 | 5 | Quantitative ICAR April 15 softwood grafting trial (`56.67%` success, `15.71 d` sprout), patch budding, own-rooted vs rootstock root-sucker rule, `NB-5`/`NB-9`/`Goma Yashi`/`Thar Divya` table |
| Q | Planting & Orchard Layout | 9 | 10 | `1 x 1 x 1 m` pit with `25 kg` FYM; explicit divergence preserved between `6.0 x 6.0 m` modern clonal spacing and `7.6-9.1 m` historic spacing |
| T | Training, Care & Inputs | 14 | 15 | `4-6` primary scaffold training, staking, low shoot suppression, young NP input notes, cracking susceptibility note (`Pant Sujata`) |
| D | Diagnostics, Pests & Diseases | 9 | 10 | *Alternaria alternata* monsoon leaf-spot epidemiology (`27.6-35.8 C`, `58-90%` RH) and cultivar resistance rankings; *Papilio demoleus* / *P. polytes* caterpillars; fruit splitting & rot |
| G | Harvest, Storage & Culinary Prep | 4 | 5 | Yellowish-green maturity pick, `8`-day postharvest cure, impact-free stem-on picking, saw/hammer shell cracking, strained sherbet drinks & unripe/semi-ripe *murabba* preserves |
| O | Safety, Lookalikes & Food Chemistry | 9 | 10 | Axillary spines, furocoumarins (`marmelosin`, `psoralen`), `9%` wild pulp / `20%` rind tannins, livestock abortifacient/antifertility leaf warnings |
| N | Source Quality & Evidence Traceability | 9 | 10 | Six HTTP-200 institutional/peer-reviewed sources (Purdue NewCROP, ICRAF, NParks, TNAU/AgroScience Today, 2 ICAR IJAH papers); all claims anchored cleanly |

## Narrative Walk

The bael collection separates two frequent confusion points in non-South Asian gardening notes: first, **taxonomic confusion** with *Limonia acidissima* (also called wood apple); second, **climatic failure in wet tropics**, because *A. marmelos* needs a dry winter-spring break to trigger flowering and carry fruit to sweetening (`10–11 months` post-bloom). Propagation guidance incorporates 2025 ICAR grafting data alongside practical warnings on root suckers: vigorous thorny root suckers are valuable clonal propagules only from superior own-rooted trees and must be pruned off when arising beneath budded/grafted scions. Harvest and food-use guidance ties pick maturity directly to culinary target (`murabba` from firm green/semi-ripe slices vs. fresh sherbet/drinks from cured yellowing shells held `~8 days`), paired with furocoumarin, tannin, and livestock/leaf toxicity cautions.

## Remaining Actionable Gaps

- **Non-South-Asian chill tolerance on young grafted cultivars:** Missing field survival data for `'NB-5'`, `'NB-9'`, and `'Goma Yashi'` below `0 C` in USDA Zone 9b/10a trial plots -> affects nursery winter-protection advice outside northern India -> seek US/Mediterranean subtropical station frost evaluations.
- **Moisture regulation to prevent fruit splitting:** Missing soil-moisture depletion thresholds during autumn-winter swell in thin-rind crack-prone cultivars such as `'Pant Sujata'` -> affects dry-season drip scheduling -> consult ICAR-CIAH Godhra irrigation trials.

## Validation Note

Validated via `audit_crop.py` across the assigned cluster (`0` errors on `bael` in `check_bundle.py`; unrelated files from parallel clusters in the shared repo fail global `check_bundle.py`). All 6 cited URLs returned HTTP `200` and were read in full prior to authoring.
