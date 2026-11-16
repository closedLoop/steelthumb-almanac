---
type: Procedure
title: 'Harvest, Diagnose & Cook Natal Plum: Deep-Crimson Ripeness, Unripe Latex Exclusion, Pollination Triage, and Non-Aluminum Prep'
description: 'How to identify safe dark-crimson soft Carissa macrocarpa berries while discarding toxic/irritating unripe fruit and foliage sap, troubleshoot poor fruit set or wet-weather blights, and clean sticky cooked latex.'
status: draft
sources:
- id: morton_np
  title: 'Carissa (Carissa macrocarpa / C. grandiflora) - Julia Morton, Fruits of Warm Climates'
  resource: 'https://www.growables.org/information/TropicalFruit/CarissaJuliaMorton.htm'
- id: ncsu_np
  title: 'Carissa macrocarpa - North Carolina State Extension Plant Toolbox'
  resource: 'https://plants.ces.ncsu.edu/plants/carissa-macrocarpa/'
- id: nparks_np
  title: 'Carissa macrocarpa - NParks Flora & Fauna Web'
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3661'
- id: sanbi_np
  title: 'Carissa macrocarpa (PlantZAfrica - SANBI)'
  resource: 'https://pza.sanbi.org/carissa-macrocarpa'
- id: uf_sarasota_np
  title: 'Low-Maintenance Landscaping Shrubs: Natal Plum - UF/IFAS Extension Sarasota County'
  resource: 'https://blogs.ifas.ufl.edu/sarasotaco/2024/04/30/low-maintenance-landscaping-shrubs/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/natal-plum.md
  claims:
  - id: np-harv-deep-crimson-soft
    kind: recommendation
    statement: 'Harvest Carissa macrocarpa berries only after they deepen to full dark crimson and yield slightly to gentle fingertip pressure, leaving the calyx behind on the branch, and strictly discard green or half-ripe latex-rich berries, foliage, and flat brown seeds from fresh consumption.'
    applicability:
      conditions: 'Peak warm-season berry harvest across successive flushes'
    evidence:
    - source_id: morton_np
      relation: supports
      locator: 'Pick fully ripe dark-red slightly soft leaving calyx'
    - source_id: nparks_np
      relation: supports
      locator: 'Green latex-heavy unripe -> dark crimson ripe stage; 3-10 flat seeds'
    - source_id: ncsu_np
      relation: supports
      locator: 'Ripe fruits edible; ingestive hazard in sap-bearing plant parts'
  - id: np-harv-diag-sterility-blight
    kind: descriptive
    statement: 'Distinguish sterile flowering failure on Natal plum (heavy white star blooms with no fruit caused by deep shade or lack of functionally male cross-pollenizers/hawkmoths) from humid-climate dieback caused by Rhizoctonia ramicola thread/web blight or waterlogged Phytophthora/Pythium root rot.'
    applicability:
      conditions: 'Barren sun-grown bushes and humid-summer leaf/twig collapse'
    evidence:
    - source_id: morton_np
      relation: supports
      locator: 'Functional flower dimorphism, shade failure, Phytophthora/Pythium, Rhizoctonia, Colletotrichum, Cephaleuros'
    - source_id: uf_sarasota_np
      relation: supports
      locator: 'Web blight under excessive moisture'
  - id: np-harv-cook-latex-cleanup
    kind: recommendation
    statement: 'Slice ripe berries to remove the 3-10 flat papery seeds before eating fresh or making sauces, avoid aluminum cookware when stewing (which stains/reacts), and wipe away the sticky latex ring that separates during boiling using cooking oil on a paper towel before normal washing.'
    applicability:
      conditions: 'Fresh kitchen prep and jam, jelly, or cranberry-substitute sauce cooking'
    quantity:
      property: seeds_per_berry
      unit: count
      min: 3
      max: 10
    evidence:
    - source_id: morton_np
      relation: supports
      locator: 'No aluminum pans; oil wipe removes sticky latex residue after stewing; culinary sauce/jelly'
    - source_id: nparks_np
      relation: supports
      locator: '3-10 flat brown seeds inside ripe pulp'
    - source_id: sanbi_np
      relation: supports
      locator: 'Vitamin C, magnesium, phosphorus nutritional value in ripe jam/fresh fruit'
---
This procedure explains safe ripeness selection, pollination and disease diagnostics, and latex-managed kitchen processing for [Natal plum](../crops/natal-plum.md).

## 1. Troubleshoot Barren Blooms & Wet-Weather Diseases

- <a id="np-harv-diag-sterility-blight"></a>**Heavy bloom with zero fruit set?** Inspect lighting and flower anatomy first:
  - **Shaded canopy or solitary sterile clone:** Natal plum refuses to set heavy crops in shade, and some clones carry functionally female blooms with short sterile stamens requiring dusk/night hawkmoths or pollen from a separate seedling/`'Torrey Pines'`/`'Frank'` bush.[^morton_np]
- **Foliage & twig lesions in humid summers:**
  - **Webbing or matted brown leaves (`web/thread blight`):** *Rhizoctonia ramicola* spreads when canopies stay wet overnight; thin dense hedges and avoid overhead sprinkling.[^morton_np][^uf_sarasota_np]
  - **Root collapse (`sudden wilt in wet ground`):** *Phytophthora parasitica* or *Pythium* rots flooded roots—improve mound drainage immediately.[^morton_np]
  - **Sunken dark spots vs. fuzzy orange crusts:** Distinguish *Colletotrichum* anthracnose or *Sphaeropsis* woody stem galls from harmless velvety *Cephaleuros virescens* algal leaf spot.[^morton_np]

## 2. Pick Strictly Deep-Crimson Soft Berries (Zero Green Latex Fruit)

- <a id="np-harv-deep-crimson-soft"></a>**Wait out the color shift:** Unripe Natal plums turn bright red slightly before full sugar development while still oozing thick white latex when bruised.[^nparks_np][^morton_np] Wait until berries deepen to **dark crimson/mahogany-red (`1.5–5 cm` long)** and **yield gently to light finger pressure**, then pull/twist cleanly so the **green calyx stays on the shrub** (limiting latex bleed onto fruit skins).[^nparks_np][^morton_np]
- **Strict discard rule:** Reject all green, half-turned, stem-damaged, or fallen rotting berries, and never chew leaves or twigs—extension poison guides flag green/vegetative latex for gastrointestinal upset (`vomiting/diarrhea`) and skin irritation.[^ncsu_np][^nparks_np][^uf_sarasota_np]

## 3. De-Seed, Stew Safely & Clean Separated Latex

- <a id="np-harv-cook-latex-cleanup"></a>**Fresh & raw prep:** Wash chilled ripe crimson berries, halve lengthwise, and spoon out the **`3–10` thin flat brown seeds** inside the pale-speckled crimson pulp (`rich in vitamin C, magnesium, and phosphorus`).[^nparks_np][^sanbi_np][^morton_np] Fresh flavor resembles tart-sweet cranberries mixed with strawberry.
- **Stewing & pot cleanup:** Heat transforms remaining trace fruit latex into a harmless but stubborn sticky ring on cookware:
  1. Cook sauces, pies, or jellies in **stainless steel, glass, or unchipped enamel**—**avoid reactive aluminum pots**.[^morton_np]
  2. Skip detergent scrubbing first—wipe the warm dried latex ring clean with a **drop of cooking oil on a paper towel**, which dissolves plant rubber effortlessly before ordinary dishwashing.[^morton_np] *(Note: Older Florida recipes occasionally added a few unripe berries for pectin/color when cooked, but modern household food-safety guidance restricts eating strictly to fully ripe crimson berries free of latex.)*[^morton_np][^ncsu_np]

[^morton_np]: Julia F. Morton, *Carissa (Carissa macrocarpa)*, *Fruits of Warm Climates* hosted at Growables (`https://www.growables.org/information/TropicalFruit/CarissaJuliaMorton.htm`).
[^ncsu_np]: North Carolina State Extension Plant Toolbox, *Carissa macrocarpa* (`https://plants.ces.ncsu.edu/plants/carissa-macrocarpa/`).
[^nparks_np]: NParks Flora & Fauna Web, *Carissa macrocarpa* (`https://www.nparks.gov.sg/florafaunaweb/flora/3/6/3661`).
[^sanbi_np]: SANBI PlantZAfrica, *Carissa macrocarpa* (`https://pza.sanbi.org/carissa-macrocarpa`).
[^uf_sarasota_np]: UF/IFAS Extension Sarasota County, *Low-Maintenance Landscaping Shrubs: Natal Plum* (`https://blogs.ifas.ufl.edu/sarasotaco/2024/04/30/low-maintenance-landscaping-shrubs/`).
