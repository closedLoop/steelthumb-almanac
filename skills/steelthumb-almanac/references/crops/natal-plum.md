---
type: Crop
title: Natal Plum (Carissa macrocarpa)
description: 'Frost-tender, coastal salt- and wind-hardy Apocynaceae shrub armed with Y-shaped spines and milky white stem latex, producing edible deep-crimson soft berries at full ripeness.'
status: draft
sources:
- id: grin_np
  title: 'Carissa macrocarpa (Eckl.) A. DC. - USDA-ARS GRIN-Global Taxonomy'
  resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=9163'
- id: sanbi_np
  title: 'Carissa macrocarpa (PlantZAfrica - SANBI)'
  resource: 'https://pza.sanbi.org/carissa-macrocarpa'
- id: ncsu_np
  title: 'Carissa macrocarpa - North Carolina State Extension Plant Toolbox'
  resource: 'https://plants.ces.ncsu.edu/plants/carissa-macrocarpa/'
- id: nparks_np
  title: 'Carissa macrocarpa - NParks Flora & Fauna Web'
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3661'
- id: morton_np
  title: 'Carissa (Carissa macrocarpa / C. grandiflora) - Julia Morton, Fruits of Warm Climates'
  resource: 'https://www.growables.org/information/TropicalFruit/CarissaJuliaMorton.htm'
- id: uf_assess_np
  title: 'Carissa macrocarpa Assessment - UF/IFAS Assessment of Non-Native Plants'
  resource: 'https://assessment.ifas.ufl.edu/assessments/carissa-macrocarpa/'
- id: uf_sarasota_np
  title: 'Low-Maintenance Landscaping Shrubs: Natal Plum - UF/IFAS Extension Sarasota County'
  resource: 'https://blogs.ifas.ufl.edu/sarasotaco/2024/04/30/low-maintenance-landscaping-shrubs/'
- id: uf_4h_np
  title: 'Carissa macrocarpa Ornamental Identification - Florida 4-H Horticulture ID'
  resource: 'https://florida4h.ifas.ufl.edu/media/florida4hifasufledu/docs/event-files/scienceanimal-science-/horticulture-id/Study%2D%2D%2DOrnamentals.pdf'
- id: pmc_np_gen
  title: 'The Genus Carissa: Ethnopharmacological, Phytochemical and Pharmacological Review (PMC5397391)'
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5397391/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  taxon: Carissa macrocarpa
  crop_category: fruit-and-nut
  claims:
  - id: natal-plum-latex-edibility-rule
    kind: recommendation
    statement: 'Harvest and consume only fully ripe, deep-crimson, slightly soft Carissa macrocarpa berries left calyx-free on the bush; discard unripe green latex-filled berries, leaves, stems, bark, and seeds from consumption because milky Apocynaceae stem/foliage latex can cause vomiting, diarrhea, or skin/eye irritation.'
    applicability:
      conditions: 'Fresh foraging, culinary cooking, and family/pet landscape siting'
    quantity:
      property: ripe_fruit_length
      unit: cm
      min: 1.5
      max: 5.0
    evidence:
    - source_id: ncsu_np
      relation: supports
      locator: 'Low-severity ingestion poison (latex/possibly glycoside); ripe fruits edible'
    - source_id: nparks_np
      relation: supports
      locator: 'Green latex-rich unripe fruit -> dark crimson 1.5-5 cm ripe berry; ingestion hazard'
    - source_id: morton_np
      relation: supports
      locator: 'Pick fully ripe dark-red slightly soft leaving calyx; cook-pot latex caution'
    - source_id: uf_sarasota_np
      relation: supports
      locator: 'Milky sap may irritate skin; edible fruit'
    - source_id: sanbi_np
      relation: contradicts
      locator: 'Describes milky latex as non-toxic (disputed by extension poison guidance)'
  - id: natal-plum-coastal-frost-limit
    kind: descriptive
    statement: 'Natal plum excels along saline, windswept coastlines in well-drained soil (pH 6.0-8.0) and avoids waterlogging, yet stays frost-tender (Zones 9a-10b / 8A-11 mild pockets): shelter young shrubs below 29 F (-1.7 C) and avoid unheated outdoor exposure below 25 F (-3.9 C).'
    applicability:
      conditions: 'Coastal gardens, limestone ridges, and frost-marginal subtropical zones'
    quantity:
      property: mature_freeze_threshold
      unit: degF
      value: 25
    evidence:
    - source_id: morton_np
      relation: supports
      locator: 'Mature survival 25 F (-3.89 C), young protection 29 F (-1.67 C), salt tolerance, no waterlogging'
    - source_id: ncsu_np
      relation: supports
      locator: 'USDA Zones 9a-10b (indoors elsewhere)'
    - source_id: uf_sarasota_np
      relation: supports
      locator: 'pH 6.0-8.0, Zone 8A-11, salt tolerance'
    - source_id: sanbi_np
      relation: supports
      locator: 'Coastal bush habitats and light-frost shelter requirement'
  - id: natal-plum-floral-dimorphism-pollination
    kind: descriptive
    statement: 'Although often planted as a single ornamental shrub, Carissa macrocarpa exhibits functional floral dimorphism and self-incompatibility across clones (wide pollen-bearing male-acting blooms vs. smaller pollen-sterile female-acting blooms) and frequently sets poor crops without night insect pollinators or cross-pollination from compatible cultivars such as Torrey Pines or Frank.'
    applicability:
      conditions: 'Lone specimen bushes or single-clone hedges failing to fruit despite heavy bloom'
    evidence:
    - source_id: morton_np
      relation: supports
      locator: 'Functional dioecy, hawkmoth night pollination, Torrey Pines/Frank pollenizers'
    - source_id: sanbi_np
      relation: qualifies
      locator: 'General landscape cultivation and glossy fruiting selections'
---
# Natal Plum (*Carissa macrocarpa*)

Natal plum (*Carissa macrocarpa* (Eckl.) A. DC., syn. *C. grandiflora*; Apocynaceae) is a fast-growing evergreen shrub (`1–4 m`) native to coastal dunes and scrub from South Africa north to Kenya.[^grin_np][^sanbi_np] Prized as an unbreakable salt-wind barrier and low-maintenance coastal fruiting hedge (`not invasive` in Florida assessments), it combines fragrant star-white blooms, stout forked Y-spines (`up to 2.5–5 cm`), and tangy cranberry-flavored crimson berries alongside milky white Apocynaceae latex.[^sanbi_np][^uf_assess_np][^uf_4h_np]

## Seed-Packet Quick Reference

| Aspect | Summary Guidance | Reference |
| --- | --- | --- |
| **Material** | Evergreen branching-spine Apocynaceae shrub (`1–4 m`; compact cvs `'Boxwood Beauty'`, `'Green Carpet'`, `'Prostrata'`; large fruiting cvs `'Fancy'`, `'Tomlinson'`, pollenizer `'Torrey Pines'` / `'Frank'`). Tip-notched/layered clones fruit reliably. | [`#natal-plum-floral-dimorphism-pollination`](#natal-plum-floral-dimorphism-pollination), [Establish Natal Plum](../procedures/establish-natal-plum.md) |
| **Site, Soil & pH** | Full sun (`flowers/fruits poorly in heavy shade`) to bright coastal wind; well-drained sand, loam, or limestone **`pH 6.0–8.0`**; **coastal salt-spray hardy**; intolerance of waterlogged soil. **Frost-tender:** shelter young plants below **`29 °F` (`-1.7 °C`)**, mature limit **`~25 °F` (`-3.9 °C`)**. | [`#natal-plum-coastal-frost-limit`](#natal-plum-coastal-frost-limit) |
| **Planting & Spacing** | Dense barrier hedges: **`~1 m` (`3 ft`)** apart; specimen fruiting shrubs **`2–3 m`** apart. Mix at least two unrelated seedlings or a dedicated male-acting pollenizer (`'Torrey Pines'` / `'Frank'`) for dependable fruit set. | [Establish Natal Plum](../procedures/establish-natal-plum.md) |
| **Care, Training & Diagnostics** | **Cut back vigorous thorny vertical shoots on dwarf clones (`reversion`).** Fertilize lightly plus minor-element sprays (`Fe/Mn/Zn`) on alkaline limestone. **Investigate:** heavy bloom with zero fruit = missing night hawkmoth pollinators or sterile female-acting clone; sudden dieback/webbing = *Phytophthora*/*Pythium* root rot or wet-weather *Rhizoctonia* web/thread blight. | [Establish Natal Plum](../procedures/establish-natal-plum.md), [Harvest Natal Plum](../procedures/harvest-natal-plum.md) |
| **Harvest & Utilization** | Pick **`1.5–5 cm`** oval berries **only when fully dark crimson and slightly soft**, twisting cleanly off the green calyx (`less bleed`). Rich in vitamin C, Mg, P; eat fresh (`remove flat papery brown seeds`), slice into salads, or cook cranberry-like sauce/jam (`oil-greased non-aluminum pot cleans separated latex`). | [`#natal-plum-latex-edibility-rule`](#natal-plum-latex-edibility-rule), [Harvest Natal Plum](../procedures/harvest-natal-plum.md) |
| **Safety, Latex & Spines** | **CAUTION:** Stems, leaves, bark, and **unripe green berries** ooze milky white **latex sap**—NCSU & NParks warn ingestion causes vomiting/diarrhea (`unidentified possibly glycosidal compound`), and UF Sarasota notes **skin irritation** (wear long sleeves, gloves, and safety glasses around Y-spines). Keep away from chewing pets/children. | [`#natal-plum-latex-edibility-rule`](#natal-plum-latex-edibility-rule) |
| **Sources & Gaps** | 9 verified institutional/peer-reviewed sources (`GRIN-Global`, `SANBI`, `NCSU`, `NParks`, `Morton/Growables`, `UF/IFAS`, `PMC5397391`). Note direct source disagreement on latex toxicity (`SANBI` vs. `NCSU/NParks`). Gap: purified chemical isolation of *C. macrocarpa* sap irritant. | [Natal Plum Research](../sources/natal-plum-research.md) |

## Core Botanical, Pollination & Safety Evidence

- <a id="natal-plum-latex-edibility-rule"></a>**Milky sap & green-vs-ripe fruit line:** All broken stems, leaves, and **unripe green berries** bleed sticky white Apocynaceae latex.[^nparks_np][^uf_4h_np] While SANBI describes the sap as "non-toxic," NCSU Extension, NParks Singapore, and UF/IFAS Sarasota classify vegetative tissues and unripe green fruit as mild-to-moderate ingestion/contact hazards capable of provoking vomiting, diarrhea, or dermal irritation (genus *Carissa* relatives such as *C. spinarum* and *C. ovata* harbor cardiac glycosides in roots/unripe parts, whereas ripe *C. macrocarpa* fruit yields triterpenes and polyphenols safely consumed worldwide).[^sanbi_np][^ncsu_np][^nparks_np][^uf_sarasota_np][^pmc_np_gen] Harvest **strictly dark-crimson, yielding-soft fruits** left free of stem calyxes, wash hands/knives, and keep prunings clear of children and pets.[^morton_np][^ncsu_np]
- <a id="natal-plum-coastal-frost-limit"></a>**Coastal salt vs. hard freeze:** Few fruiting shrubs tolerate blowing sea salt, saline dune sand, and alkaline limestone (`pH 6.0–8.0`) as effortlessly as *C. macrocarpa*.[^morton_np][^uf_sarasota_np] Its absolute weakness is freezing weather and wet feet: protect young bushes below **`29 °F` (`-1.7 °C`)**, grow under overhang or indoors in pots north of USDA Zones 9a–10b, and accept **`25 °F` (`-3.9 °C`)** as the lethal freeze margin for exposed mature wood.[^morton_np][^ncsu_np]
- <a id="natal-plum-floral-dimorphism-pollination"></a>**Functional dimorphism & light dependence:** Poor fruit set commonly traces to shade or clonal sterility: *C. macrocarpa* bears larger functionally male flowers (`pollen-rich`) on some plants and functionally female blooms (`short sterile stamens`) on others, pollinated naturally at dusk/night by hawkmoths.[^morton_np] Interplanting genetically distinct seedlings or compatible pollinator cultivars (`'Torrey Pines'`, `'Frank'`) restores reliable yields.[^morton_np]

## Linked Procedures & Research

- [Establish Natal Plum](../procedures/establish-natal-plum.md) — tip-notched cutting propagation vs. air-layering, limestone chlorosis/root-rot drainage, dwarf reversion pruning, and cross-pollinator pairing.
- [Harvest & Cook Natal Plum](../procedures/harvest-natal-plum.md) — dark-crimson softness cues, calyx-bleed avoidance, pollination & blight triage, latex-safe cooking/non-aluminum pan prep, and skin/pet warnings.
- [Natal Plum Research Ledger](../sources/natal-plum-research.md) — verified source index, SANBI vs. NCSU/NParks latex safety disagreement, and unresolved toxin assays.

[^grin_np]: USDA-ARS GRIN-Global Taxonomy, *Carissa macrocarpa* Taxon `#9163` (`https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=9163`).
[^sanbi_np]: SANBI PlantZAfrica, *Carissa macrocarpa* (`https://pza.sanbi.org/carissa-macrocarpa`).
[^ncsu_np]: North Carolina State Extension Plant Toolbox, *Carissa macrocarpa* (`https://plants.ces.ncsu.edu/plants/carissa-macrocarpa/`).
[^nparks_np]: NParks Flora & Fauna Web, *Carissa macrocarpa* (`https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3661`).
[^morton_np]: Julia F. Morton, *Carissa (Carissa macrocarpa)*, *Fruits of Warm Climates* hosted at Growables (`https://www.growables.org/information/TropicalFruit/CarissaJuliaMorton.htm`).
[^uf_assess_np]: UF/IFAS Assessment of Non-Native Plants in Florida's Natural Areas, *Carissa macrocarpa* (`https://assessment.ifas.ufl.edu/assessments/carissa-macrocarpa/`).
[^uf_sarasota_np]: UF/IFAS Extension Sarasota County, *Low-Maintenance Landscaping Shrubs: Natal Plum* (`https://blogs.ifas.ufl.edu/sarasotaco/2024/04/30/low-maintenance-landscaping-shrubs/`).
[^uf_4h_np]: Florida 4-H Horticulture Identification Study Guide, *Carissa macrocarpa* (`https://florida4h.ifas.ufl.edu/media/florida4hifasufledu/docs/event-files/scienceanimal-science-/horticulture-id/Study---Ornamentals.pdf`).
[^pmc_np_gen]: J. S. Kaunda and Y.-J. Zhang, *The Genus Carissa: An Ethnopharmacological, Phytochemical and Pharmacological Review*, *Nat. Prod. Bioprospect.* / `PMC5397391` (2017) (`https://pmc.ncbi.nlm.nih.gov/articles/PMC5397391/`).
