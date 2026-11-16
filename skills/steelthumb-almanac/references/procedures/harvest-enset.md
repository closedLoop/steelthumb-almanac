---
type: Procedure
title: Harvest Before Flowering and Process Enset (Kocho, Bulla, Amicho)
description: Timing Ensete ventricosum harvest at 4–8 years strictly prior to flower-spike emergence to capture pseudostem and corm starch, decorticating leaf sheaths and pulverizing corms, executing two-stage kocho lactic fermentation, extracting bulla starch, and balancing enset's low-protein dietary profile.
status: draft
sources:
- id: borrell-2019
  title: Enset in Ethiopia — a poorly characterized but resilient starch staple — Borrell et al. (2019, PMC6526316)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6526316/
- id: yemataw-2018
  title: Traditional enset macropropagation and nursery practices — Yemataw et al. (2018, Fruits)
  resource: https://revues.cirad.fr/index.php/fruits/article/download/37081/37082/42173
- id: addisu-2016
  title: Traditional enset processing and kocho/bulla fermentation in Gamo Highlands — Addisu et al. (2016)
  resource: https://www.tropentag.de/2016/abstracts/links/Addisu_wBaebdNk.pdf
- id: seboka-2023
  title: Microbial and physicochemical dynamics of kocho and bulla/amicho nutritional profile — Seboka et al. (2023, PMC10602703)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10602703/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/enset.md
  claims:
  - id: pre-flowering-harvest-window
    kind: recommendation
    statement: "Harvest enset between 4 and 8 years after field establishment strictly BEFORE or at earliest initiation of the terminal flower spike; unlike fruiting bananas, enset produces inedible seedy berries and full flowering mobilizes stored corm and pseudostem carbohydrates away into the reproductive stalk before plant death."
    quantity:
      property: years_to_starch_harvest
      unit: years
      min: 4
      max: 8
      basis: typical Ethiopian highland age at vegetative starch harvest prior to flowering
    evidence:
    - source_id: yemataw-2018
      relation: supports
      locator: 4–8 year harvest maturity window before inflorescence extrusion
    - source_id: borrell-2019
      relation: supports
      locator: Monocarpic post-flowering starch depletion and inedible dry fruit
  - id: decortication-and-kocho-fermentation
    kind: recommendation
    statement: "Peel outer pseudostem leaf sheaths apart, scrape succulent inner parenchyma down against an inclined wooden plank using a split bamboo scraper, grate/pulverize the trimmed corm, and combine pulp for two-stage anaerobic lactic fermentation: Phase I surface heap wrapped in wilted enset leaves (15–21 days) followed by Phase II leaf-lined earthen pit or woven erosa basket pressing (1–12+ months, lactic bacteria reducing pH to ~3.8–4.5) to yield kocho."
    quantity:
      property: kocho_fermentation_ph
      unit: pH
      min: 3.8
      max: 4.5
      basis: acidic lactic acid bacteria fermentation endpoint stabilizing stored kocho
    evidence:
    - source_id: addisu-2016
      relation: supports
      locator: Inclined wood plank, bamboo scraper, 15–21 day Phase I heap, and lined pit/erosa Phase II kocho
    - source_id: seboka-2023
      relation: supports
      locator: Lactic acid bacteria acidification kinetics (pH 3.8–4.5) and anaerobic storage
  - id: bulla-amicho-and-dietary-balance
    kind: recommendation
    statement: "Squeeze fresh scraped pseudostem pulp (often reserving starter for kocho) and let decanted liquid settle to collect fine white bulla starch flour, or boil peeled young corms directly as potato-like amicho; pair all enset dishes with legumes, dairy (ayib), or meat because fermented kocho and bulla are energy-, calcium-, and potassium-rich yet very low in protein, fats, and vitamins."
    evidence:
    - source_id: addisu-2016
      relation: supports
      locator: Squeezed juice settling for pure white bulla starch recovery
    - source_id: seboka-2023
      relation: supports
      locator: Kocho/bulla/amicho nutritional profile (high starch/Ca/K, severe protein deficiency caveat)
---

# Harvest Before Flowering and Process Enset (Kocho, Bulla, Amicho)

Timing harvest prior to reproductive senescence, scraping leaf sheaths and corms cleanly, running two-stage *kocho* lactic fermentation, decanting *bulla*, and complementing enset's macronutrient profile for [enset](../crops/enset.md).

## Harvest timing before flower-spike emergence

<a id="pre-flowering-harvest-window"></a>
Enset reaches peak harvestable starch **`4–8 years`** after field planting depending on elevation, cultivar, and soil manure richness.[^yemataw-2018][^borrell-2019] Monitor mature swollen pseudostem crowns closely for central constriction or bud swelling and **fell the plant strictly BEFORE (or right at earliest onset of) flower-spike emergence**:[^borrell-2019]
- Unlike dessert *Musa* bananas, enset berries are leathery, woody, and packed with hard black seeds—**there is no edible sweet fruit harvest**.[^borrell-2019]
- Delaying harvest until bloom exhausts pseudostem and corm carbohydrate reserves into the giant monocarpic inflorescence, spoiling starch yield before the plant dies naturally.[^borrell-2019] (In food-short years, hungry households occasionally cut younger pre-mature `2–3 yr` plants preferentially for tender *amicho* corm, accepting reduced total yield.)[^borrell-2019][^seboka-2023]

## Decortication and two-stage *kocho* fermentation

<a id="decortication-and-kocho-fermentation"></a>
Process felled stems promptly in shaded clean yards (lining the ground with fresh clean enset leaves):
1. **Separate & scrape (*decortication*):** Strip individual overlapping pseudostem leaf sheaths away from the inner core, lay succulent inner sheaths along an inclined smooth wooden plank, and scrape parenchyma cleanly away from long tough fibers using a flattened split bamboo edge (leaving clean cordage fiber separately).[^addisu-2016]
2. **Pulverize corm:** Dig, wash, peel, and finely grate or pound the massive white underground corm using wooden pestles or serrated graters.[^addisu-2016]
3. **Phase I (surface heap fermentation, `15–21 days`):** Blend scraped sheath pulp with crushed corm (optionally inoculating with traditional starter culture), stack on clean enset leaves, wrap tightly, and weight with stones for `15–21 days` to initiate active lactic bacteria acidification and drain bitter liquid.[^addisu-2016][^seboka-2023]
4. **Phase II (sealed underground pit / *erosa* basket, `1–12+ months`):** Transfer compacted, softened mash into a densely leaf-lined earthen pit (layered clean enset leaves + stone weights to keep out air and groundwater) or tightly woven *erosa* basket where fermentation progresses to **`pH ~3.8–4.5`**, producing shelf-stable ***kocho*** baked into flatbreads.[^addisu-2016][^seboka-2023]

## Extracting *bulla*, boiling *amicho*, and dietary balance

<a id="bulla-amicho-and-dietary-balance"></a>
- ***Bulla* extraction:** Firmly twist and squeeze freshly scraped succulent pseudostem pulp (usually prior to pooling into *kocho*), collect the milky starch liquor in clean basins, and decant clear supernatant water once the heavy, fine **white starch (*bulla*)** settles at the bottom—dried and cooked into porridges or fine flatbreads.[^addisu-2016][^seboka-2023]
- ***Amicho* preparation:** Peel tender young or pre-flowering central inner corms cleanly into chunks and boil whole just like potatoes or taro without fermentation.[^seboka-2023]
- **Nutritional & food-safety caution:** Cleanly seal fermentation pits against soil intrusion and seepage, and always serve *kocho*, *bulla*, and *amicho* alongside protein- and micronutrient-dense complements (cooked fava beans, chickpeas, cabbage/kale, *ayib* cottage cheese, milk, or meat), because enset products concentrate digestible carbohydrate, calcium, and potassium while remaining critically low in dietary protein, lipids, and vitamins.[^seboka-2023]

[^borrell-2019]: [Borrell et al. (2019) — Enset in Ethiopia, Annals of Botany (PMC6526316)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6526316/)
[^yemataw-2018]: [Yemataw et al. (2018) — Traditional enset macropropagation and nursery practices, Fruits](https://revues.cirad.fr/index.php/fruits/article/download/37081/37082/42173)
[^addisu-2016]: [Addisu et al. (2016) — Traditional enset fermentation process in Gamo Highlands](https://www.tropentag.de/2016/abstracts/links/Addisu_wBaebdNk.pdf)
[^seboka-2023]: [Seboka et al. (2023) — Microbial and physicochemical dynamics of kocho (PMC10602703)](https://pmc.ncbi.nlm.nih.gov/articles/PMC10602703/)
