---
type: Crop
title: 'Basil Microgreens (Ocimum basilicum — Microgreen Stage)'
description: 'Indoor and greenhouse production hub for sweet and purple basil microgreens grown from mucilaginous Ocimum basilicum seed without pre-soaking, harvested at first true leaf, and stored above chilling-injury thresholds.'
status: draft
sources:
  - id: grin_ocimum_basilicum
    title: 'GRIN-Global Taxonomy: Ocimum basilicum L.'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25478'
  - id: vt_basil_mucilage
    title: 'The Production and Function of Mucilage by Sweet Basil (Ocimum basilicum L.) Seed — VTechWorks'
    resource: 'https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361'
  - id: usu_microgreens
    title: 'Grow Your Own Microgreens — Utah State University Extension'
    resource: 'https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf'
  - id: johnny_yield_trial
    title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf'
  - id: johnny_genovese_basil
    title: 'Basil, Genovese — Microgreen Seed (3303M)'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-genovese-microgreen-seed-3303M.html'
  - id: johnny_dark_opal_basil
    title: 'Basil, Dark Opal — Microgreen Seed (902M)'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-dark-opal-microgreen-seed-902M.html'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens — Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: cornell_downy_mildew
    title: 'Managing Basil Downy Mildew in the Greenhouse — Cornell Vegetables'
    resource: 'https://www.vegetables.cornell.edu/pest-management/disease-factsheets/basil-downy-mildew/managing-basil-downy-mildew-in-the-greenhouse/'
  - id: ncsu_fusarium_basil
    title: 'Fusarium Wilt of Basil — NC State Extension Growing Small Farms'
    resource: 'https://growingsmallfarms.ces.ncsu.edu/growingsmallfarms-fusariumbasil/'
  - id: egro_chilling_e306
    title: 'Preventing Chilling Injury on Sweet Basil — e-GRO Edible Alert Vol. 3 No. 6'
    resource: 'https://e-gro.org/pdf/E306.pdf'
  - id: rutgers_fs1283
    title: 'Ultra-Niche Crops Series: Basil Postharvest Handling and Food Safety — Rutgers Cooperative Extension (FS1283)'
    resource: 'https://extension.rutgers.edu/fs1283'
  - id: psu_food_safety
    title: 'Ensuring Food Safety in Microgreens Production — Penn State Extension'
    resource: 'https://extension.psu.edu/ensuring-food-safety-in-microgreens-production'
  - id: pmc9864543_review
    title: 'Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  identity:
    preferred_common_name: Basil Microgreens
    scientific_name: 'Ocimum basilicum L.'
    cultivar_group: Sweet, Genovese & Purple Microgreen Basil (Lamiaceae, microgreen stage)
  claims:
    - id: taxonomy-and-culinary-stage
      kind: descriptive
      statement: 'Basil microgreens are tender seedlings of Ocimum basilicum L. (Lamiaceae) grown on clean lighted media and clipped cleanly above the root zone at the first true-leaf pair (~12–19 days for green types; ~25.5 days for purple cultivars), separating this delicate raw garnish stage from dark-grown sprouts and from multi-cut mature herb bushes.'
      evidence:
        - source_id: grin_ocimum_basilicum
          relation: supports
          locator: 'GRIN-Global taxon detail for Ocimum basilicum L.'
        - source_id: johnny_yield_trial
          relation: supports
          locator: 'First true leaf harvest timing for 944M green (19 d) vs 924MG/902M purple (25.5 d) basils'
        - source_id: psu_food_safety
          relation: supports
          locator: 'Media-grown microgreen food-safety boundary vs dark sprouts'
    - id: mucilage-dry-sow-requirement
      kind: recommendation
      statement: 'Never pre-soak Ocimum basilicum seeds in water before sowing: within minutes of hydration, unfolding pericarp columns exude a sticky polysaccharide mucilage holding ~4x seed water weight that turns loose seed into an unspreadable clump and interferes with hot-water disinfection. Sow dry directly onto pre-moistened media and mist lightly to anchor the gel.'
      evidence:
        - source_id: vt_basil_mucilage
          relation: supports
          locator: 'Abstract (columnar pericarp mucilage, 4x water uptake, soil anchoring, germination requirement)'
        - source_id: usu_microgreens
          relation: supports
          locator: 'Table 1 Basil row: Presoak = no'
        - source_id: cornell_downy_mildew
          relation: supports
          locator: 'Notes gelatinous exudate prevents standard hot-water seed treatment'
    - id: warm-root-zone-and-disease-susceptibility
      kind: recommendation
      statement: 'Keep Ocimum basilicum microgreen media consistently warm (~70–75 °F+; USU recommends 74 °F germination and 72/68 °F day/night air), limit misting to seed-anchoring before shifting cleanly to sub-irrigation and strong airflow, and source tested or steam-treated seed because cool wet conditions trigger damping-off while contaminated lots introduce Fusarium wilt and Peronospora belbahrii downy mildew.'
      quantity:
        property: germination_temperature_target
        unit: degF
        value: 74
        basis: 'USU Table 1 optimal germination media temperature for basil (general min 70–75 °F+)'
      evidence:
        - source_id: usu_microgreens
          relation: supports
          locator: 'Table 1 Basil row (74 °F germination, 72 °F lights-on, 68 °F lights-off, constant airflow)'
        - source_id: ncsu_fusarium_basil
          relation: supports
          locator: 'Seed-borne Fusarium oxysporum f. sp. basilici risk and soak injury warning'
        - source_id: cornell_downy_mildew
          relation: supports
          locator: 'Seed-borne Peronospora belbahrii, steam-treated seed, fan drying, <85% RH'
    - id: divergent-seeding-rates-and-purple-lag
      kind: descriptive
      statement: 'Recommended basil microgreen seeding weights diverge fivefold across production systems: Johnny''s specifies 5–6.5 g/1020 flat (~279,500–358,700 seeds/lb) yielding 5.5–7.5 oz at first true leaf (~19 d green, ~25.5 d purple), Penn State used 10–15 g/flat averaging 164.5 g (0.36 lb) in 2 weeks, and USU Extension lists 28 g/1020 tray finishing in 12–16 days.'
      quantity:
        property: seeding_rate_per_1020_tray
        unit: g/tray
        min: 5
        max: 28
        basis: 'Johnny''s Dark Opal/Genovese (5–6.5 g) vs PSU (10–15 g) vs USU dense flat (28 g)'
      evidence:
        - source_id: johnny_yield_trial
          relation: qualifies
          locator: '944M (6.5 g, 19 d, 7.5 oz), 924MG (6 g, 25.5 d, 5.5 oz), 902M (5 g, 25.5 d, 6 oz)'
        - source_id: psu_growing_microgreens
          relation: qualifies
          locator: 'Estimated Yield table: Basil 164.5 g/tray (0.36 lb) at 10–15 g/tray'
        - source_id: usu_microgreens
          relation: supports
          locator: 'Table 1 Basil row: 28 g/1020 tray, 4–7 d cover, 12–16 d harvest'
    - id: chilling-injury-threshold
      kind: recommendation
      statement: 'Do NOT store cut basil microgreens in standard 41 °F brassica coolers: Ocimum basilicum develops severe chilling injury (blackened interveinal lesions, stem browning, wilt, and aroma loss) below 50–54 °F (10–12 °C). Hold dry unwashed packs at 54–55 °F (12–13 °C) and 90–95% RH away from ice packs, or sell live in trays.'
      quantity:
        property: optimal_postharvest_storage_temperature
        unit: degF
        min: 54
        max: 55
        basis: '12–13 °C minimum chilling-safe sweet basil postharvest holding range'
      evidence:
        - source_id: egro_chilling_e306
          relation: supports
          locator: 'Chilling injury <50–54 °F (<10–12 °C); afternoon 4 PM harvest advantage'
        - source_id: rutgers_fs1283
          relation: supports
          locator: '54–55 °F at 90–95% RH optimal basil storage and Botrytis vs cold injury balance'
        - source_id: psu_growing_microgreens
          relation: qualifies
          locator: 'Live tray marketing option; general 41 °F microgreen cooling applies only to chill-tolerant crops'
        - source_id: pmc9864543_review
          relation: supports
          locator: 'Sec. 5.2 (Xiao et al. 2015 Opal basil phylloquinone vitamin K content)'
---

Basil microgreens are intensely aromatic shoots of *Ocimum basilicum* L. (including `'Genovese'`, `'Italian Large Leaf'`, crimson-purple `'Dark Opal'` and `'Red Rubin'`, `'Cinnamon'`, and `'Lemon'`), clipped cleanly at the first true-leaf pair (`~12–19 d` for green lines; `~25.5 d` for purple cultivars). While genetically identical to mature herb bushes profiled in [Basil](../crops/basil.md) and [Sweet Basil](../crops/sweet-basil.md), microgreen production reverses standard soaked-seed habits and standard cold-chain habits, operating within [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md) and [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md).

<a id="taxonomy-and-culinary-stage"></a>
## Botany and Stage Separation

A warm-season Lamiaceae herb natively adapted to tropical/subtropical regimes [^grin_ocimum_basilicum], *Ocimum basilicum* is grown at the microgreen stage on clean illuminated media rather than dark stagnant sprouters (`zero overlap with jar sprouts`). Unlike mature field basil topped repeatedly through summer for flowering stems and pesto bulk, microgreens deliver concentrated volatile oil flavor on delicate stems harvested once at `1–2 in` height when the first true leaves match or surpass the wide round cotyledons [^johnny_yield_trial].

<a id="mucilage-dry-sow-requirement"></a>
## Mucilaginous Seed Biology: Why You Must Sow Dry

Unlike woody *Beta vulgaris* glomerules (`beet`/`chard` microgreens) or clean bare *Brassica* seeds, tiny *Ocimum basilicum* nutlets (`~279,500–358,700 seeds/lb`) are **myxospermous (mucilage-forming)** [^johnny_genovese_basil][^johnny_dark_opal_basil]. Within minutes of contacting liquid water, specialized pericarp columns unfold and release a thick pectin-polysaccharide gel envelope holding roughly `4×` seed water weight near `0 MPa` water potential [^vt_basil_mucilage]. This adaptive hydro-anchor enforces three unbreakable grower rules:
1. **Never pre-soak basil seed** in a cup or jar — soaking turns seeds into an unspreadable concrete gel clump [^usu_microgreens] and disables standard hot-water disinfection [^cornell_downy_mildew][^ncsu_fusarium_basil].
2. **Sow dry directly onto already-moist substrate**, then mist delicately once to hydrate the gel capsule so seeds cement flat to coir or peat-lite [^vt_basil_mucilage].
3. **Expect the cloudy white gel halo** around damp seeds during days `1–3` — that translucent/milky gel envelope is healthy hydrated mucilage, **not** cobwebby damping-off mold.

<a id="warm-root-zone-and-disease-susceptibility"></a>
<a id="divergent-seeding-rates-and-purple-lag"></a>
## Quick Reference

| Attribute | Microgreen Guidance |
| :--- | :--- |
| **Material** | Untreated, organic, and preferably **steam-treated / *Peronospora*-tested** dry seed (`'Genovese'` `3303M`, `'Italian Large Leaf'` `944MG`, purple `'Dark Opal'` `902M`, `'Red Rubin'`). Reject hot-water-clumped lots and untreated field-save seed carrying *Fusarium* or downy mildew [^cornell_downy_mildew][^ncsu_fusarium_basil][^johnny_genovese_basil][^johnny_dark_opal_basil]. |
| **Site / Substrate / pH** | Warm bench (`~70–75 °F+`; `USU` target `74 °F` root zone, `72 °F` day / `68 °F` night air). Use fresh buffered coir or peat-lite (`1–1.5 in`), never cold wet stagnant soil. Transition promptly to `16–18 h/day` light (`<20 mol/m²/day` DLI) and continuous horizontal fan airflow (`<85% RH` canopy target) [^usu_microgreens][^psu_growing_microgreens][^cornell_downy_mildew]. |
| **Planting / Spacing / Propagules** | **Do NOT pre-soak.** Spread **dry** onto pre-moistened surface (`10–12 seeds/sq in` baseline). Note three valid primary rates: Johnny's **`5–6.5 g/1020 flat`** for high-aroma true-leaf cuts (`6.5 g` Genovese/Italian; `5–6 g` purple); Penn State **`10–15 g/flat`** (`164.5 g` 2-wk harvest); USU dense tray **`28 g/flat`** (`12–16 d` finish) [^johnny_yield_trial][^psu_growing_microgreens][^usu_microgreens]. Surface-sow under inverted dome/tray (or at most ultra-thin `~1–2 mm` vermiculite dust per UF/IFAS `"light cover"`) and mist delicately just until gel anchors seeds [^vt_basil_mucilage][^usu_microgreens]. |
| **Care / Sanitation** | Do **not** over-mist hydrated mucilage (excess water suffocates embryos and sparks *Pythium* damping-off in cool rooms). Shift strictly to bottom/ebb-and-flow watering once rooted; keep canopy dry and dehumidified at night [^cornell_downy_mildew][^psu_growing_microgreens]. Supplement coir with `50–100 ppm N` (`20-10-20`) sub-irrigation only if pale chlorosis appears [^psu_growing_microgreens]. |
| **Diagnostics / Investigate** | **Healthy translucent halo vs mold:** smooth tight gel rings around single seeds on days `1–3` = normal mucilage [^vt_basil_mucilage]; cottony aerial hyphae bridging across seedlings or stems = mold -> **discard tray** [^psu_food_safety]. **Upper vein-bounded yellowing + gray-purple fuzzy underside:** *Peronospora belbahrii* downy mildew (often mistaken for N deficiency!) [^cornell_downy_mildew]. **Pinched cold-wet stem collapse:** damping-off from `<68–70 °F` soaked media. **Brown stem streaks / sudden wilt:** seed-borne *Fusarium* wilt [^ncsu_fusarium_basil]. **Blackened leaves in refrigerator:** **chilling injury** `<50–54 °F` (`<10–12 °C`), NOT fungal rot [^egro_chilling_e306]! |
| **Harvest & Postharvest / Preparation** | Cut **one-cut** cleanly above substrate with dry sanitized sharp scissors at the **first true-leaf pair** (`~12–19 d` green Genovese/Italian averaging `7.5 oz` at `6.5 g` seed; `~25.5 d` slower purple `'Dark Opal'`/`'Red Rubin'` yielding `5.5–6 oz`) [^johnny_yield_trial][^usu_microgreens]. Afternoon (`~4 PM`) harvest improves chilling resilience vs morning cuts [^egro_chilling_e306]. **NEVER chill at `41 °F`:** store dry unwashed packs at **`54–55 °F (12–13 °C)`, `90–95% RH`** away from ice (`Rutgers FS1283`, `e-GRO`), or sell live in flats [^egro_chilling_e306][^rutgers_fs1283][^psu_growing_microgreens]. |
| **Safety / Nutrition / Lookalikes** | Low-oxalate herb rich in aromatic volatile oils and vitamin K / phylloquinone (`Dark Opal` surveyed in Xiao et al. 2015 / `PMC9864543`) [^pmc9864543_review]. Rinse home/consumer raw basil lightly under cool water **right before eating** (never pre-wet stored leaves, which triggers blackening and *Botrytis*). Note mature-crop phenylpropanoid chemotype caution (`estragole`/`methyleugenol` variation by cultivar; see [Sweet Basil](../crops/sweet-basil.md)) applies mainly to concentrated chronic essential oil extracts rather than small fresh microgreen garnishes. |
| **Sources / Gaps** | See [Basil Microgreens Research Sources](../sources/basil-microgreens-research.md). Well grounded in mucilage physiology, seeding-rate trials, downy mildew/Fusarium IPM, and `54–55 °F` chilling limits; standardized comparative microgreen trials comparing steam-treated vs untreated commercial microgreen lots and exact purple vs green co-sowing offsets remain key gaps. |

<a id="chilling-injury-threshold"></a>
## Workflow Navigation

- **Establishment & Mucilage Dry-Sowing Protocol:** [Establish Basil Microgreens](../procedures/establish-basil-microgreens.md)
- **Diagnostics, True-Leaf Harvest & Chill-Safe Postharvest:** [Harvest Basil Microgreens](../procedures/harvest-basil-microgreens.md)
- **Related Bundle Standards:** [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md), [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md), and mature-herb hubs [Basil](../crops/basil.md) and [Sweet Basil](../crops/sweet-basil.md)

[^grin_ocimum_basilicum]: [GRIN-Global: Ocimum basilicum L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25478)
[^vt_basil_mucilage]: [Virginia Tech VTechWorks: Production and Function of Mucilage by Sweet Basil Seed](https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_genovese_basil]: [Johnny's Selected Seeds: Basil, Genovese Microgreen Seed (3303M)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-genovese-microgreen-seed-3303M.html)
[^johnny_dark_opal_basil]: [Johnny's Selected Seeds: Basil, Dark Opal Microgreen Seed (902M)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-dark-opal-microgreen-seed-902M.html)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^cornell_downy_mildew]: [Cornell Vegetables: Managing Basil Downy Mildew in the Greenhouse](https://www.vegetables.cornell.edu/pest-management/disease-factsheets/basil-downy-mildew/managing-basil-downy-mildew-in-the-greenhouse/)
[^ncsu_fusarium_basil]: [NC State Extension: Fusarium Wilt of Basil](https://growingsmallfarms.ces.ncsu.edu/growingsmallfarms-fusariumbasil/)
[^egro_chilling_e306]: [e-GRO Edible Alert E306: Preventing Chilling Injury on Sweet Basil](https://e-gro.org/pdf/E306.pdf)
[^rutgers_fs1283]: [Rutgers Cooperative Extension FS1283: Basil Postharvest Handling and Food Safety](https://extension.rutgers.edu/fs1283)
[^psu_food_safety]: [Penn State Extension: Ensuring Food Safety in Microgreens Production](https://extension.psu.edu/ensuring-food-safety-in-microgreens-production)
[^pmc9864543_review]: [Bhaswant et al. (2023): Microgreens Bioactive Molecules Review (PMC9864543)](https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/)
