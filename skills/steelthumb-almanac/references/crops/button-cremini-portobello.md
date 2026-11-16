---
type: Crop
title: 'Button, cremini, and portobello mushroom (Agaricus bisporus)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  category: cultivated-fungi
  scientific_name: 'Agaricus bisporus (J.E. Lange) Imbach'
  aliases:
    - White button mushroom
    - Baby bella mushroom
    - Cremini mushroom
    - Crimini mushroom
    - Portobello mushroom
    - Portabella mushroom
    - Champignon de Paris
  taxon_note: 'Cultivated saprotrophic fungus fruiting bodies rather than true plants; type Contract follows Almanac crop navigation convention.'
  claims:
    - id: bcp-fungus-classification
      kind: descriptive
      statement: 'Button, cremini, and portobello mushrooms are cultivated basidiomycete fungi fruiting bodies of Agaricus bisporus rather than photosynthetic green plants, growing heterotrophically as secondary decomposers on composted lignocellulosic substrates.'
      evidence:
        - source_id: psu_basic_agaricus
          relation: supports
    - id: bcp-market-stages-strains
      kind: descriptive
      statement: 'White button mushrooms come mainly from Hybrid White or Hybrid Off-White strains harvested with closed veils, whereas brown strains supply cremini (immature closed-veil browns) and portobello or portabella (mature browns managed for lower pin density so caps expand wide and open their dark gills).'
      evidence:
        - source_id: psu_basic_agaricus
          relation: supports
        - source_id: psu_preserve
          relation: supports
    - id: bcp-phase1-phase2-substrate
      kind: recommendation
      statement: 'Selectivity for Agaricus bisporus requires a Phase I composting pile exceeding 155 degrees F (70 degrees C) followed by Phase II pasteurization at 140 degrees F (60 degrees C) for at least 2 hours and 4 or more days of aerobic conditioning at 120 to 128 degrees F until ammonia drops below 0.05 percent dry weight and substrate nitrogen reaches 2.0 to 2.5 percent.'
      quantity:
        property: phase_ii_conditioning_temperature
        min: 120
        max: 128
        unit: degF
      evidence:
        - source_id: psu_basic_agaricus
          relation: supports
        - source_id: psu_substrate
          relation: qualifies
        - source_id: psu_microbial
          relation: supports
    - id: bcp-spawn-run-environment
      kind: recommendation
      statement: 'Mix grain spawn uniformly into finished Phase II compost at 2 to 3 percent dry weight (about 1 unit or 1 liter per 6 to 8 square feet) and hold compost temperatures at 75 to 77 degrees F with at least 95 percent relative humidity for 14 to 21 days, cooling actively because substrate temperatures above 80 to 85 degrees F damage or kill mycelium.'
      quantity:
        property: spawn_run_substrate_temperature
        min: 75
        max: 77
        unit: degF
      evidence:
        - source_id: psu_basic_agaricus
          relation: supports
        - source_id: psu_seeding
          relation: supports
    - id: bcp-mandatory-casing-layer
      kind: recommendation
      statement: 'Apply a non-nutritious, high-moisture casing layer of sphagnum peat moss buffered with calcium carbonate, hydrated lime, or spent sugar beet lime to pH 7.5 over colonized compost to force the switch from vegetative hyphae to rhizomorphs and fruiting pins.'
      quantity:
        property: casing_layer_target_ph
        value: 7.5
        unit: pH
      evidence:
        - source_id: psu_basic_agaricus
          relation: supports
        - source_id: psu_peat_safety
          relation: qualifies
    - id: bcp-pinning-trigger
      kind: recommendation
      statement: 'Trigger primordia formation across the cased bed by dropping air temperature to 60 to 66 degrees F (15 to 17 degrees C per Penn State source conversion) and introducing fresh air to lower room carbon dioxide down to 1,000 to 2,500 ppm.'
      quantity:
        property: pinning_air_temperature
        min: 60
        max: 66
        unit: degF
      evidence:
        - source_id: psu_basic_agaricus
          relation: supports
    - id: bcp-flush-yield-benchmark
      kind: descriptive
      statement: 'First harvest begins 15 to 21 days after casing across 7 to 10 day flush cycles, with two-thirds or more of total crop coming in breaks 1 and 2 and commercial yields averaging 5.75 pounds per square foot (exceeding 8.0 pounds per square foot on top farms).'
      quantity:
        property: commercial_benchmark_yield
        value: 5.75
        unit: lb/sq_ft
      evidence:
        - source_id: psu_basic_agaricus
          relation: supports
    - id: bcp-diagnostic-disorders
      kind: descriptive
      statement: 'Distinct diagnostic checks separate four major production disorders: dry bubble (Lecanicillium/Verticillium) forms undifferentiated globes with few or no amber drops and split stipes; wet bubble (Mycogone) exudes numerous large amber droplets; bacterial blotch (Pseudomonas) produces superficial 2 to 3 mm sunken yellow-to-chocolate cap lesions when caps stay wet 4 to 6 hours; and Trichoderma Th4 forms green-sporulating patches with bare black casing zones and brown lysed pins.'
      evidence:
        - source_id: psu_dry_bubble
          relation: supports
        - source_id: psu_blotch
          relation: supports
        - source_id: psu_green_mold
          relation: supports
        - source_id: psu_ipm_organic
          relation: qualifies
    - id: bcp-postharvest-storage
      kind: recommendation
      statement: 'Keep harvested caps dry without pre-storage washing and refrigerate promptly near 4 degrees C (or store consumers in original perforated packaging or paper bags rather than sealed plastic bags), as uncoated high-moisture fruiting bodies last 5 to 7 days refrigerated versus only 1 to 3 days at 20 to 25 degrees C.'
      quantity:
        property: refrigerated_shelf_life
        min: 5
        max: 7
        unit: day
      evidence:
        - source_id: pmc_fresh_preservation
          relation: supports
        - source_id: psu_preserve
          relation: qualifies
    - id: bcp-agaritine-cooking-hygiene
      kind: recommendation
      statement: 'Cook Agaricus bisporus before regular consumption and avoid consuming raw mushrooms or un-discarded soaking/boiling broths, because fresh fruiting bodies contain 200 to 450 mg/kg phenylhydrazine agaritine (concentrated in cap skin and gills), while 5 minutes of oil frying or boiling leaches or degrades roughly 50 to 70 percent.'
      quantity:
        property: fresh_agaritine_typical_range
        min: 200
        max: 450
        unit: mg/kg_fw
      evidence:
        - source_id: vscht_agaritine_cooking
          relation: supports
sources:
  - id: psu_basic_agaricus
    title: 'Penn State Extension: Basic Procedures for Agaricus Mushroom Growing'
    resource: 'https://extension.psu.edu/basic-procedures-for-agaricus-mushroom-growing'
  - id: psu_substrate
    title: 'Penn State Extension: Substrate Preparation for White Button Mushrooms'
    resource: 'https://extension.psu.edu/substrate-preparation-for-white-button-mushrooms'
  - id: psu_seeding
    title: 'Penn State Extension: Seeding Substrate and Management of Growing Agaricus bisporus'
    resource: 'https://extension.psu.edu/seeding-substrate-and-management-of-growing-agaricus-bisporus'
  - id: psu_microbial
    title: 'Penn State Extension: Growing Mushrooms — Microbial Activity in Substrate'
    resource: 'https://extension.psu.edu/growing-mushrooms-microbial-activity-in-substrate'
  - id: psu_dry_bubble
    title: 'Penn State Extension: Verticillium Dry Bubble'
    resource: 'https://extension.psu.edu/verticillium-dry-bubble'
  - id: psu_green_mold
    title: 'Penn State Extension: Green Mold of Mushrooms'
    resource: 'https://extension.psu.edu/green-mold-of-mushrooms'
  - id: psu_blotch
    title: 'Penn State Extension: Bacterial Blotch Disease'
    resource: 'https://extension.psu.edu/bacterial-blotch-disease'
  - id: psu_ipm_organic
    title: 'Penn State Extension: Basic IPM Practices for Organic Mushroom Farms — Bacterial and Viral Diseases'
    resource: 'https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms'
  - id: psu_preserve
    title: 'Penn State Extension: Preparing and Preserving Mushrooms'
    resource: 'https://extension.psu.edu/preparing-and-preserving-mushrooms'
  - id: psu_peat_safety
    title: 'Penn State Extension: Dark and Light Mushroom Peat Casing Soils Suppress Populations of Listeria and Salmonella'
    resource: 'https://extension.psu.edu/dark-and-light-mushroom-peat-casing-soils-suppress-populations-of-listeria-and-salmonella'
  - id: pmc_fresh_preservation
    title: 'PMC8465629: Fresh Mushroom Preservation Techniques'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/'
  - id: vscht_agaritine_cooking
    title: 'Schulzova et al. (2002): Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom'
    resource: 'https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf'
---

**Note on organism kingdom:** This Almanac profile covers cultivated **fungi fruiting bodies rather than true plants** (`Agaricus bisporus`, Phylum Basidiomycota). Using `type: Crop` follows the repository navigation convention while substituting mycological substrate preparation, spawning, casing, and atmospheric pinning controls in place of soil seeding and botanical pruning.<a id="bcp-fungus-classification"></a>[^psu_basic_agaricus]

## Overview

White button, cremini (baby bella), and portobello (portabella) are market forms and color strains of a single secondary-decomposer species, *Agaricus bisporus*.[^psu_basic_agaricus] Unlike primary wood-decay mushrooms (such as shiitake or wood ear) that digest fresh logs or supplemented sawdust directly, *A. bisporus* requires partially decomposed, selectively pasteurized straw-manure or synthetic compost followed by a **non-nutritious buffered peat casing layer** to switch from vegetative mycelium into fruiting bodies.[^psu_basic_agaricus][^psu_microbial]

Two main strain families supply the three fresh-market grades:<a id="bcp-market-stages-strains"></a>
- **Hybrid White and Hybrid Off-White strains** produce smooth or faintly scaly white caps harvested tight with closed veils as **white button** mushrooms.[^psu_basic_agaricus]
- **Brown strains** produce chestnut-brown fruiting bodies harvested immature with closed caps as **cremini**, or spaced intentionally by reducing pin numbers so remaining pins expand into large, flat, open-gilled **portobello** caps with mature flavor.[^psu_basic_agaricus][^psu_preserve]

## Quick Reference Card

| Field | Guidance | Procedures & Notes |
| --- | --- | --- |
| **Material** | Cultivated basidiomycete fruiting bodies (*Agaricus bisporus*), not true plants; propagated via sterile rye/millet grain spawn rather than seed; Hybrid White/Off-White vs Brown strains | [Establish & Case](../procedures/establish-button-cremini-portobello.md), [Source Research](../sources/button-cremini-portobello-research.md) |
| **Substrate & Phase I/II** | Secondary decomposer requiring Phase I compost (>155 F / 70 C) and Phase II pasteurization (140 F / 60 C for >=2 h) + aerobic conditioning at 120–128 F to <0.05% NH3, 2.0–2.5% N, pH 6.5–8.2, 65–72% moisture | [Establish Procedure](../procedures/establish-button-cremini-portobello.md) |
| **Spawning & Run** | Mix grain spawn evenly at 2–3% dry wt (1 L per 6–8 sq ft); hold compost 75–77 F, >=95% RH, CO2 <=10,000 ppm for 14–21 days; active cooling prevents >80–85 F thermal dieback | [Establish Procedure](../procedures/establish-button-cremini-portobello.md) |
| **Mandatory Casing & Pinning** | Apply wet sphagnum peat buffered with calcium limestone/spent sugar beet lime to pH 7.5 to force rhizomorph formation; pin by dropping air temp to 60–66 F and ventilating CO2 to 1,000–2,500 ppm | [Establish Procedure](../procedures/establish-button-cremini-portobello.md), [Care & Diagnostics](../procedures/care-for-button-cremini-portobello.md) |
| **Care & Sanitation** | Water casing uniformly without pooling; dry caps promptly after watering; steam-off room + substrate >=150 F (12 h filled, 24 h empty) and weather high-salt spent compost >=6 months before garden crops | [Care & Diagnostics](../procedures/care-for-button-cremini-portobello.md) |
| **Diagnostics / Investigate** | Dry bubble (*Lecanicillium*): dry deformed globes, few/no amber drops, split stipes; Wet bubble (*Mycogone*): many amber drops; Bacterial blotch (*Pseudomonas*): 2–3 mm yellow-brown wet-cap spots; Green mold (*Trichoderma* Th4): dark green spores + bare black patches; LaFrance virus: drumsticks, premature open caps, quick stem browning | [Care & Diagnostics](../procedures/care-for-button-cremini-portobello.md) |
| **Harvest & Storage** | First flush 15–21 days after casing; pick 3–4 breaks on 7–10 day cycle by veil tightness; keep caps dry and refrigerate near 4 C (5–7 days shelf life vs 1–3 days at 20–25 C) in vented pack or paper bag | [Harvest & Postharvest](../procedures/harvest-button-cremini-portobello.md) |
| **Safety & Cooking** | Fresh fruiting bodies carry 200–450 mg/kg FW agaritine (concentrated in cap skin & gills); sautéing/frying, microwaving, or boiling (discarding cooking water) sharply reduces agaritine; guard casing ingredients against *Listeria*/*Salmonella* and pressure-can only (low-acid food) | [Harvest & Postharvest](../procedures/harvest-button-cremini-portobello.md) |
| **Sources & Key Gaps** | Anchored in 10 Penn State Extension mushroom guides plus peer-reviewed postharvest & agaritine stability studies; remaining gaps include small-scale non-tunnel home compost QA and strain-specific portobello pin-thinning thresholds | [Source Research](../sources/button-cremini-portobello-research.md) |

## Substrate Biology and Cultivation Phases

Unlike outdoor garden beds, productive *A. bisporus* cultivation hinges on microbial succession.<a id="bcp-phase1-phase2-substrate"></a> In **Phase I**, straw-bedded horse manure or synthetic hay/cobs supplemented with poultry manure and gypsum (`70–100 lbs/ton`) heats above `155 F (70 C)` to soften straw and bind colloids.[^psu_basic_agaricus][^psu_substrate] In **Phase II**, air and compost are raised to `140 F (60 C)` for at least `2 hours` (pasteurization without sterilizing helpful thermophiles), then cooled slowly at `<=5 F/24 h` through `120–128 F (47–49 C)` for `4 or more days` so thermophilic actinomycetes ("firefang") and fungi convert free ammonia into selective microbial protein for *Agaricus*.[^psu_basic_agaricus][^psu_substrate][^psu_microbial] Residual ammonia above `0.05%` restricts or kills spawn.[^psu_basic_agaricus][^psu_seeding]

During **spawn run** (`14–21 days`), mycelium colonizes the finished compost at `75–77 F` (`24–25 C`), high humidity (`>=95%`), and elevated CO2 (`up to 10,000 ppm`); compost exceeding `80–85 F` damages or kills mycelium.<a id="bcp-spawn-run-environment"></a>[^psu_basic_agaricus] Vegetative mycelium **will not fruit on rich compost alone**. Applying a moist, buffered sphagnum peat **casing layer (`pH 7.5`)** forces hyphae to fuse into rope-like rhizomorphs.<a id="bcp-mandatory-casing-layer"></a>[^psu_basic_agaricus] Growers must also keep peat and lime enclosed and separated from Phase I runoff and birds, because peat casing suppresses *Listeria* and *Salmonella* by `3–4 log units` over a crop cycle only when unsterilized beneficial casing flora remain intact and gross pathogen ingress is prevented.[^psu_peat_safety]

Once mycelium reaches the casing surface, growers **pin** the bed by dropping air temperature to `60–66 F` (`15–17 C` per Penn State source conversion; `60–66 F` equals `15.6–18.9 C` strictly) and ventilating fresh air to bring CO2 down to `1,000–2,500 ppm`.<a id="bcp-pinning-trigger"></a>[^psu_basic_agaricus] (Note: Penn State prints `(1–2.5 percent)` next to `1,000–2,500 ppm`; physically `1,000–2,500 ppm` equals `0.1–0.25%`.) First harvest follows `15–21 days` after casing across `3–4` breaks on `7–10 day` intervals, with commercial farms averaging `5.75 lb/sq ft` (and top operations exceeding `8.0 lb/sq ft`).<a id="bcp-flush-yield-benchmark"></a>[^psu_basic_agaricus]

## Key Procedures & Diagnostics

- **[Establish & Case Button, Cremini, and Portobello Mushrooms](../procedures/establish-button-cremini-portobello.md)** — Stepwise Phase I/II composting, ammonia clearance, spawning rates, mandatory pH 7.5 peat-limestone casing (plus optional CAC/CI inoculum), and CO2/temperature pinning shock.[^psu_basic_agaricus][^psu_peat_safety]
- **[Care, Disease Diagnostics & Sanitation](../procedures/care-for-button-cremini-portobello.md)** — Watering control, splash prevention, side-by-side separation of dry bubble, wet bubble, bacterial blotch, mummy, *Trichoderma* green mold, and LaFrance virus,<a id="bcp-diagnostic-disorders"></a>[^psu_dry_bubble][^psu_blotch][^psu_green_mold][^psu_ipm_organic] plus post-crop `150 F` steam-off and spent mushroom substrate (`SMS`) aging.
- **[Harvest, Postharvest Storage & Culinary Preparation](../procedures/harvest-button-cremini-portobello.md)** — Picking white buttons vs cremini vs portobello by veil tightness, cold storage (`5–7 days` refrigerated vs `1–3 days` ambient),<a id="bcp-postharvest-storage"></a>[^pmc_fresh_preservation][^psu_preserve] preservation (drying, steam-blanched freezing, pressure canning), and reducing phenylhydrazine **agaritine** (`200–450 mg/kg FW`) through frying, microwaving, or discarding boiling water.<a id="bcp-agaritine-cooking-hygiene"></a>[^vscht_agaritine_cooking]

## Footnotes

[^psu_basic_agaricus]: Penn State Extension — *Basic Procedures for Agaricus Mushroom Growing* (`https://extension.psu.edu/basic-procedures-for-agaricus-mushroom-growing`).
[^psu_substrate]: Penn State Extension — *Substrate Preparation for White Button Mushrooms* (`https://extension.psu.edu/substrate-preparation-for-white-button-mushrooms`).
[^psu_seeding]: Penn State Extension — *Seeding Substrate and Management of Growing Agaricus bisporus* (`https://extension.psu.edu/seeding-substrate-and-management-of-growing-agaricus-bisporus`).
[^psu_microbial]: Penn State Extension — *Growing Mushrooms: Microbial Activity in Substrate* (`https://extension.psu.edu/growing-mushrooms-microbial-activity-in-substrate`).
[^psu_dry_bubble]: Penn State Extension — *Verticillium Dry Bubble* (`https://extension.psu.edu/verticillium-dry-bubble`).
[^psu_green_mold]: Penn State Extension — *Green Mold of Mushrooms* (`https://extension.psu.edu/green-mold-of-mushrooms`).
[^psu_blotch]: Penn State Extension — *Bacterial Blotch Disease* (`https://extension.psu.edu/bacterial-blotch-disease`).
[^psu_ipm_organic]: Penn State Extension — *Basic IPM Practices for Organic Mushroom Farms: Bacterial and Viral Diseases of Mushrooms* (`https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms`).
[^psu_preserve]: Penn State Extension — *Preparing and Preserving Mushrooms* (`https://extension.psu.edu/preparing-and-preserving-mushrooms`).
[^psu_peat_safety]: Penn State Extension — *Dark and Light Mushroom Peat Casing Soils Suppress Populations of Listeria and Salmonella* (`https://extension.psu.edu/dark-and-light-mushroom-peat-casing-soils-suppress-populations-of-listeria-and-salmonella`).
[^pmc_fresh_preservation]: PMC8465629 — *Fresh Mushroom Preservation Techniques* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/`).
[^vscht_agaritine_cooking]: Schulzova et al. (2002) — *Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom*, *Food Additives & Contaminants* 19(9):853–862 (`https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf`).
