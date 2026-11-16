# Pepino (`Solanum muricatum`) — Global Food Knowledge Review

- **Target slug:** `pepino` (`fruit-and-nut`)
- **Collection files:**
  - `skills/steelthumb-almanac/references/crops/pepino.md` (`Crop`)
  - `skills/steelthumb-almanac/references/procedures/establish-pepino.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/procedures/care-for-pepino.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/procedures/harvest-pepino.md` (`Procedure`)
  - `skills/steelthumb-almanac/references/sources/pepino-research.md` (`Source`)
- **Rubric Rating:** `10/9/13/4/9/13/10/4/8/9` (**89 / 100**)

## Rubric Scorecard

| Code | Dimension | Score | Max | Basis in Collection |
| --- | --- | --- | --- | --- |
| I | Identity, Taxonomy & Scope | 10 | 10 | *Solanum muricatum* Aiton (Solanaceae, syn. *S. variegatum*), Andean subshrub separated from *Cucumis* melons/cucumbers |
| S | Site, Climate & Soil | 9 | 10 | Cool frost-free band, `-3 C` foliage kill, `>30 C` (`86 F`) heat stress cutoff, `pH > 6.0` floor against Mn toxicity & Fe deficiency |
| F | Flowering, Pollination & Phenology | 13 | 15 | Solanaceae blossom-drop mechanics (tacky pollen in heat/cold/high-N), mild coastal night fruit set (`>=18.3 C`), `4-6 month` cut-to-ripe cycle |
| C | Cultivars & Propagation | 4 | 5 | Concrete `8-13 cm` (`3-5 in`) tip cutting protocol w/ `4-5` top leaves + rooting hormone in pasteurized media; specific cultivar comparison limited by scarce extension trials |
| Q | Planting & Orchard Layout | 9 | 10 | `0.6-1.2 m` spacing, Solanaceae crop-rotation separation, elevated bench sanitation, annual (UC ANR) vs biennial (NParks) renewal conflict preserved |
| T | Training, Care & Inputs | 13 | 15 | Staking heavy trusses off wet soil, low-N `5-10-10` fertilization, afternoon shade & steady drip in warm pockets, clean-to-suspect block hygiene |
| D | Diagnostics, Pests & Diseases | 10 | 10 | Full `PepMV` (`1974` Peruvian pepino origin) containment, `41` documented pests led by *Thrips tabaci*, *Tetranychus urticae*, *Bemisia tabaci*, plus *Meloidogyne*/*Aphelenchoides* nematode prevention |
| G | Harvest, Storage & Culinary Prep | 4 | 5 | Creamy-yellow + purple-striped slight-give pick cue, harvesting pre-dead-ripe, skin bitterness tasting/peeling step, `~35 mg` vitamin C/`100 g` |
| O | Safety, Lookalikes & Food Chemistry | 8 | 10 | Unripe green Solanaceae exclusion, `PepMV` cross-crop quarantine risk for tomato growers, cultivar-dependent disagreeable peel warning |
| N | Source Quality & Evidence Traceability | 9 | 10 | `11` verified HTTP-`200` institutional & peer-reviewed sources (GRIN, RHS, NParks, UC ANR, UC IPM, NC State, CDFA, *Molecular Plant Pathology*, *BDJ*, PFAF) |

## Narrative Walk

Pepino behaves almost inversely to common warm-season garden fruiting tomatoes: rather than demanding midsummer heat, *Solanum muricatum* flourishes in cool frost-free coastal or highland climates and sheds its purple-and-white blooms once heat rises past `~30 C` (`86 F`). Because commercial propagation relies almost entirely on rooted cuttings, the greatest biological hazard in mixed home or market gardens is silent carryover of *Pepino mosaic virus* (`PepMV`), first discovered in Peruvian pepino itself and transmitted effortlessly on hands, blades, and bumblebees into neighboring tomatoes. Pairing clean pasteurized tip cuttings (`8–13 cm`), `pH > 6.0` soil, thrips/mite/whitefly monitoring, and annual or biennial turnover turns pepino from a woody, bug-ridden curiosity into a reliable `4–6 month` melon-flavored fruit crop.

## Remaining Actionable Gaps

- **Cultivar-specific heat-set and flavor table:** Verified non-commercial cultivar extension comparison (`'El Camino'`, `'Miski'`, `'Toma'`, `'Golden Litestripe'`) detailing heat blossom-drop resilience and skin bitterness -> affects cultivar selection for USDA Zone `9b/10a` inland valleys -> consult Andean/New Zealand DSIR trial reports where openly accessible.
- **Controlled postharvest storage temperature threshold:** Direct UC Davis/institutional chilling-injury (`C` and storage week) limits for pepino fruit remained inaccessible (`postharvest.ucdavis.edu` returned HTTP `403`) -> affects cold-room holding advice -> acquire open postharvest PDF in future pass.

## Validation Note

Validated via `audit_crop.py` across the assigned cluster (`0` errors on `pepino` in `check_bundle.py`; unrelated files from parallel clusters in the shared repo fail global `check_bundle.py`). All `11` cited URLs returned HTTP `200` and were inspected directly via `fetch_source.py` prior to authoring.
