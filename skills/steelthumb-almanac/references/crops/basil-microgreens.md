---
type: Crop
title: Basil Microgreens (Ocimum basilicum — Microgreen Stage)
description: Navigation hub for sweet and purple basil microgreens; crop-stage-specific storage evidence
  remains unresolved.
status: draft
sources:
- id: grin_ocimum_basilicum
  title: 'GRIN-Global Taxonomy: Ocimum basilicum L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25478
- id: vt_basil_mucilage
  title: The Production and Function of Mucilage by Sweet Basil (Ocimum basilicum L.) Seed — VTechWorks
  resource: https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361
- id: usu_microgreens
  title: Grow Your Own Microgreens — Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
- id: johnny_yield_trial
  title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
- id: johnny_genovese_basil
  title: Basil, Genovese — Microgreen Seed (3303M)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-genovese-microgreen-seed-3303M.html
- id: johnny_dark_opal_basil
  title: Basil, Dark Opal — Microgreen Seed (902M)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-dark-opal-microgreen-seed-902M.html
- id: psu_growing_microgreens
  title: Growing Microgreens — Penn State Extension
  resource: https://extension.psu.edu/growing-microgreens
- id: cornell_downy_mildew
  title: Managing Basil Downy Mildew in the Greenhouse — Cornell Vegetables
  resource: https://www.vegetables.cornell.edu/pest-management/disease-factsheets/basil-downy-mildew/managing-basil-downy-mildew-in-the-greenhouse/
- id: ncsu_fusarium_basil
  title: Fusarium Wilt of Basil — NC State Extension Growing Small Farms
  resource: https://growingsmallfarms.ces.ncsu.edu/growingsmallfarms-fusariumbasil/
- id: egro_chilling_e306
  title: Preventing Chilling Injury on Sweet Basil — e-GRO Edible Alert Vol. 3 No. 6
  resource: https://e-gro.org/pdf/E306.pdf
- id: rutgers_fs1283
  title: 'Ultra-Niche Crops Series: Basil Postharvest Handling and Food Safety — Rutgers Cooperative Extension
    (FS1283)'
  resource: https://extension.rutgers.edu/fs1283
- id: psu_food_safety
  title: Ensuring Food Safety in Microgreens Production — Penn State Extension
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: pmc9864543_review
  title: Microgreens—A Comprehensive Review of Bioactive Molecules and Health Benefits
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864543/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  identity:
    preferred_common_name: Basil Microgreens
    scientific_name: Ocimum basilicum L.
    cultivar_group: Sweet, Genovese & Purple Microgreen Basil (Lamiaceae, microgreen stage)
  claims:
  - id: taxonomy-and-culinary-stage
    kind: descriptive
    statement: Basil microgreens are young shoots of Ocimum basilicum L., separate in growing purpose
      from mature basil herb harvest.
    evidence:
    - source_id: grin_ocimum_basilicum
      relation: supports
      locator: GRIN-Global taxon detail for Ocimum basilicum L.
    - source_id: usu_microgreens
      relation: supports
      locator: Crop list (basil); Harvest (microgreen stage)
    applicability:
      conditions: This profile concerns the microgreen use of sweet basil; harvest readiness is maintained
        in the linked harvest task.
  - id: mucilage-dry-sow-requirement
    kind: descriptive
    statement: Sweet basil seeds develop mucilage after hydration; the inspected abstract reports seed
      anchoring and germination effects, not a fixed irrigation requirement.
    evidence:
    - source_id: vt_basil_mucilage
      relation: supports
      locator: 'Repository abstract: hydrated seeds and comparison after chemical mucilage removal'
    applicability:
      conditions: Repository abstract inspected; no microgreen irrigation or contamination-diagnosis trial
        established.
  - id: warm-root-zone-and-disease-susceptibility
    kind: recommendation
    statement: Keep Ocimum basilicum microgreen media consistently warm (~70–75 °F+; USU recommends 74
      °F germination and 72/68 °F day/night air), limit misting to seed-anchoring before shifting cleanly
      to sub-irrigation and strong airflow.
    quantity:
      property: germination_temperature_target
      unit: degF
      value: 74
      basis: USU Table 1 optimal germination media temperature for basil (general min 70–75 °F+)
    evidence:
    - source_id: usu_microgreens
      relation: supports
      locator: Table 1 Basil row (74 °F germination, 72 °F lights-on, 68 °F lights-off, constant airflow)
    - source_id: cornell_downy_mildew
      relation: supports
      locator: Seed-borne Peronospora belbahrii, steam-treated seed, fan drying, <85% RH
  - id: divergent-seeding-rates-and-purple-lag
    kind: descriptive
    statement: 'Recommended basil microgreen seeding weights diverge fivefold across production systems:
      Johnny''s specifies 5–6.5 g/1020 flat (~279,500–358,700 seeds/lb) yielding 5.5–7.5 oz at first true
      leaf (~19 d green, ~25.5 d purple), Penn State used 10–15 g/flat averaging 164.5 g (0.36 lb) in
      2 weeks, and USU Extension lists 28 g/1020 tray finishing in 12–16 days.'
    quantity:
      property: seeding_rate_per_1020_tray
      unit: g/tray
      min: 5
      max: 28
      basis: Johnny's Dark Opal/Genovese (5–6.5 g) vs PSU (10–15 g) vs USU dense flat (28 g)
    evidence:
    - source_id: johnny_yield_trial
      relation: qualifies
      locator: 944M (6.5 g, 19 d, 7.5 oz), 924MG (6 g, 25.5 d, 5.5 oz), 902M (5 g, 25.5 d, 6 oz)
    - source_id: psu_growing_microgreens
      relation: qualifies
      locator: 'Estimated Yield table: Basil 164.5 g/tray (0.36 lb) at 10–15 g/tray'
    - source_id: usu_microgreens
      relation: supports
      locator: 'Table 1 Basil row: 28 g/1020 tray, 4–7 d cover, 12–16 d harvest'
---
This profile covers basil grown for young-shoot harvest. Use the linked establishment and harvest tasks alongside [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md) and [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md). Mature-herb production has separate hubs: [Basil](basil.md) and [Sweet Basil](sweet-basil.md).

<a id="taxonomy-and-culinary-stage"></a>
## Botany and Stage Separation

The species scope is *Ocimum basilicum* L.[^grin_ocimum_basilicum] USU includes basil among microgreen crops; the [harvest task](../procedures/harvest-basil-microgreens.md#harvest-at-first-true-leaf) applies its general visible leaf-stage cue.[^usu_microgreens] Cultivar-specific schedules and older-leaf storage studies must retain their own growing and harvest conditions. They do not establish one harvest date or storage regime for every basil microgreen.

<a id="mucilage-dry-sow-requirement"></a>
## Seed mucilage and the sowing route

Hydrated sweet basil seeds develop mucilage; the Virginia Tech repository abstract describes anchoring and compares germination after mucilage removal.[^vt_basil_mucilage] It does not establish a fixed water-holding mass ratio for tray irrigation or identify harmless growth by appearance. Use the [dry-sowing instruction](../procedures/establish-basil-microgreens.md#never-presoak-dry-sow-on-premoistened-media) and [source limitations](../sources/basil-microgreens-research.md#mucilage-scope).

<a id="warm-root-zone-and-disease-susceptibility"></a>
<a id="divergent-seeding-rates-and-purple-lag"></a>
## Quick Reference

| Attribute | Microgreen Guidance |
| :--- | :--- |
| **Material** | Use the [seed selection and treatment checks](../procedures/establish-basil-microgreens.md#steam-treated-and-clean-seed-selection). Record the seed lot and supplier information; organic status alone does not establish seed health. |
| **Site / Substrate / pH** | Warm bench (`~70–75 °F+`; `USU` target `74 °F` root zone, `72 °F` day / `68 °F` night air). Use fresh buffered coir or peat-lite (`1–1.5 in`), never cold wet stagnant soil. Transition promptly to `16–18 h/day` light (`<20 mol/m²/day` DLI) and continuous horizontal fan airflow (`<85% RH` canopy target) [^usu_microgreens][^psu_growing_microgreens][^cornell_downy_mildew]. |
| **Planting / Spacing / Propagules** | **Do NOT pre-soak.** Spread **dry** onto pre-moistened surface (`10–12 seeds/sq in` baseline). Note three valid primary rates: Johnny's **`5–6.5 g/1020 flat`** for high-aroma true-leaf cuts (`6.5 g` Genovese/Italian; `5–6 g` purple); Penn State **`10–15 g/flat`** (`164.5 g` 2-wk harvest); USU dense tray **`28 g/flat`** (`12–16 d` finish) [^johnny_yield_trial][^psu_growing_microgreens][^usu_microgreens]. Surface-sow under inverted dome/tray (or at most ultra-thin `~1–2 mm` vermiculite dust per UF/IFAS `"light cover"`) ; use the [dry-sowing instruction](../procedures/establish-basil-microgreens.md#never-presoak-dry-sow-on-premoistened-media). |
| **Care / Sanitation** | Irrigation and feeding settings still need audit; mucilage behavior alone does not establish them. Shift strictly to bottom/ebb-and-flow watering once rooted; keep canopy dry and dehumidified at night [^cornell_downy_mildew][^psu_growing_microgreens]. Supplement coir with `50–100 ppm N` (`20-10-20`) sub-irrigation only if pale chlorosis appears [^psu_growing_microgreens]. |
| **Diagnostics / Investigate** | For suspect growth, use the [seedling-failure guide](../guides/microgreen-seedling-failure.md) and [suspect-crop response](../guides/microgreen-water-and-handling.md#mold-disposition). A pale halo is not a contamination test. For stored discoloration, see the [storage-scope note](../sources/basil-microgreens-research.md#storage-scope). |
| **Harvest & Postharvest / Preparation** | Use the [visible leaf-stage cue, clean cutting and immediate-use handling](../procedures/harvest-basil-microgreens.md). Extended storage and cultivar-specific timing/yield comparisons remain unresolved. |
| **Safety / Nutrition / Lookalikes** | Low-oxalate herb rich in aromatic volatile oils and vitamin K / phylloquinone (`Dark Opal` surveyed in Xiao et al. 2015 / `PMC9864543`) [^pmc9864543_review]. Rinse home/consumer raw basil lightly under cool water **right before eating** (never pre-wet stored leaves, which triggers blackening and *Botrytis*). Note mature-crop phenylpropanoid chemotype caution (`estragole`/`methyleugenol` variation by cultivar; see [Sweet Basil](../crops/sweet-basil.md)) applies mainly to concentrated chronic essential oil extracts rather than small fresh microgreen garnishes. |
| **Sources / Gaps** | See [Basil Microgreens Research Sources](../sources/basil-microgreens-research.md). Storage scope reviewed separately; remaining claims require passage-level audit; standardized comparative microgreen trials comparing steam-treated vs untreated commercial microgreen lots and exact purple vs green co-sowing offsets remain key gaps. |

<a id="chilling-injury-threshold"></a>
## Workflow Navigation

- **Establishment & Mucilage Dry-Sowing Protocol:** [Establish Basil Microgreens](../procedures/establish-basil-microgreens.md)
- **Diagnostics, True-Leaf Harvest & Storage Limits:** [Harvest Basil Microgreens](../procedures/harvest-basil-microgreens.md)
- **Related Bundle Standards:** [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md), [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md), and mature-herb hubs [Basil](../crops/basil.md) and [Sweet Basil](../crops/sweet-basil.md)

[^grin_ocimum_basilicum]: [GRIN-Global: Ocimum basilicum L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25478)
[^vt_basil_mucilage]: [Virginia Tech VTechWorks: Production and Function of Mucilage by Sweet Basil Seed](https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens)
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
