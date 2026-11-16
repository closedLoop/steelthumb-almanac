---
type: Procedure
title: 'Harvest, Oxidize & Cure Honeybush (Cyclopia spp.)'
description: 'Species-safe pruning of honeybush shoots followed by chopping, wetting, 60-70 degC oven or heap oxidation, sun-drying (or unfermented green drying), and soft-water brewing.'
status: draft
sources:
  - id: sanbi_genistoides
    title: 'SANBI PlantZAfrica: Cyclopia genistoides'
    resource: 'https://pza.sanbi.org/cyclopia-genistoides'
  - id: redlist_intermedia
    title: 'SANBI Red List of South African Plants: Cyclopia intermedia (Bergtee)'
    resource: 'https://redlist.sanbi.org/species.php?species=439-30'
  - id: redlist_subternata
    title: 'SANBI Red List of South African Plants: Cyclopia subternata (Vleitee)'
    resource: 'https://redlist.sanbi.org/species.php?species=439-64'
  - id: omoruyi_2023
    title: 'Biocontrol of Fusarium Species Utilizing Indigenous Rooibos and Honeybush Extracts'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10269529/'
  - id: im_2014
    title: 'Inhibitory Effect of Non-Fermented and Fermented Cyclopia intermedia Extracts on Skin Wrinkle Formation'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4232710/'
  - id: vanschoor_2025
    title: 'The Impact of Water Quality on the Volatile Profile, Chemical Composition, and Sensory Attributes of Honeybush (Cyclopia spp.) Infusion'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12663755/'
  - id: pmc7231271
    title: 'Characterization of the Volatile Profile and Sensory Attributes of Commercial Honeybush Tea Blends'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7231271/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/honeybush.md
  claims:
    - id: harvest-honeybush-species-safe-cutting
      kind: recommendation
      statement: 'Harvest leafy flowering-period or succulent new shoots while avoiding unsustainable 1-2 year clear-cutting on wild lignotuber resprouters (C. intermedia) and avoiding heavy woody cuts on obligate reseeder C. subternata, which cannot resprout from a basal lignotuber.'
      applicability:
        conditions:
          - 'C. subternata retains live leafy nodes; C. intermedia and C. genistoides receive adequate recovery cycles'
      evidence:
        - source_id: sanbi_genistoides
          relation: supports
          locator: 'Pruning advice (regular pruning encourages succulent regrowth in C. genistoides)'
        - source_id: redlist_intermedia
          relation: supports
          locator: 'Unsustainable 1-2 year harvest interval threat on slow-growing wild C. intermedia'
        - source_id: redlist_subternata
          relation: supports
          locator: 'Obligate reseeder vulnerability to destructive cutting and absence of basal lignotuber'
    - id: harvest-honeybush-chop-wet-oven-oxidize
      kind: recommendation
      statement: 'For traditional fermented dark honeybush, finely chop harvested stems and leaves, wet the mass thoroughly, ferment in turning heaps or curing ovens held at 60-70 degC until oxidized and sweet-smelling, then sun-dry and sift.'
      quantity:
        property: oven-fermentation-temperature
        min: 60
        max: 70
        unit: degC
        basis: 'recommended heated oven oxidation temperature for honeybush curing'
      evidence:
        - source_id: sanbi_genistoides
          relation: supports
          locator: 'Processing section (chopping, wetting, heap/60-70 C oven fermentation, sun-drying, sifting)'
        - source_id: pmc7231271
          relation: supports
          locator: 'Sensory outcome of oxidized commercial honeybush blends'
    - id: harvest-honeybush-unfermented-green-branch
      kind: recommendation
      statement: 'To produce unfermented green honeybush with higher phenolic retention, dry the chopped green leaves and tender stems directly without heat-fermentation, retaining roughly double the total polyphenols of fermented material in C. subternata (9.105 vs 4.333 g/100 g extract).'
      evidence:
        - source_id: omoruyi_2023
          relation: supports
          locator: 'Table 1 HPLC-DAD phenolic totals (green 9.105 vs fermented 4.333 g/100 g C. subternata)'
        - source_id: im_2014
          relation: supports
          locator: 'Extraction separation of non-fermented vs fermented C. intermedia'
    - id: harvest-honeybush-soft-water-brewing
      kind: recommendation
      statement: 'Brew cured honeybush infusions with reverse-osmosis or soft water (pH 5.3-7.8, EC <10 mS/m) rather than alkaline mineralized water (pH 8.3, EC >10 mS/m) to prevent cup darkening, off-flavor date-pudding aromatics, and reduced extraction of mangiferin, isomangiferin, and iriflophenone glucosides.'
      quantity:
        property: brewing-water-ph
        min: 5.3
        max: 7.8
        unit: pH
        basis: 'sensory and polyphenol extraction window vs pH 8.3 hard water'
      evidence:
        - source_id: vanschoor_2025
          relation: supports
          locator: 'Water chemistry trials across fermented honeybush infusions'
---

# Harvest, Oxidize & Cure Honeybush (*Cyclopia* spp.)

This harvest and curing procedure applies to [Honeybush](../crops/honeybush.md) and covers field-safe cutting limits, traditional high-temperature oxidation versus unfermented green drying, and water-quality protection during brewing.

## 1. Field Harvest Strategy by Fire-Response Guild

<a id="harvest-honeybush-species-safe-cutting"></a>Cut succulent, leaf-dense shoots carefully according to species physiology:

- **Lignotuber resprouters (*C. genistoides*, *C. intermedia*):** Regular pruning in cultivated *C. genistoides* encourages tender leafy regrowth for tea cutting.[^sanbi_genistoides] On wild or slow-growing mountain *C. intermedia*, **never harvest on 1–2 year cycles**, which exhausts rootstocks and degrades stand persistence.[^redlist_intermedia]
- **Obligate reseeder (*C. subternata*):** Because *C. subternata* grows on a single main framework lacking a subterranean lignotuber, leave green foliage and viable lateral buds above the cut; excessive stripping or cutting deep into leafless old stems kills the shrub.[^redlist_subternata]

## 2. Processing Options: Fermented Dark vs. Unfermented Green

### Route A — Traditional Fermented (High-Temperature Oxidized) Honeybush

<a id="harvest-honeybush-chop-wet-oven-oxidize"></a>Harvested stems and leaves are finely chopped to break plant tissue, wetted with clean water, and oxidized either in **self-heating turning heaps** or in **heated curing ovens held at `60–70 °C`**—notably higher than ambient rooibos sweating—until the mash turns dark mahogany brown and develops sweet honey-floral aromatics.[^sanbi_genistoides][^pmc7231271] Spread oxidized tea thinly on clean surfaces to **sun-dry**, then sift out coarse woody stem fragments.[^sanbi_genistoides] *(Verified optimal oven residence time in hours and finished moisture % targets remain open gaps for follow-up extension trials.)*

### Route B — Unfermented Green Honeybush

<a id="harvest-honeybush-unfermented-green-branch"></a>Bypassing the wetted `60–70 °C` oxidation phase preserves green-herb chemistry: in *C. subternata*, HPLC-DAD profiling shows **unfermented material retains `9.105 g/100 g` dry extract total polyphenols versus `4.333 g/100 g` in fermented tea**, including elevated `mangiferin`, `isomangiferin`, `iriflophenone` glucosides, `eriocitrin`, and `hesperidin`, while *C. intermedia* studies similarly separate fermented from non-fermented extracts.[^omoruyi_2023][^im_2014]

## 3. Cup Brewing & Water Quality

<a id="harvest-honeybush-soft-water-brewing"></a>Brew oxidized honeybush using **reverse-osmosis or soft low-mineral water (`pH 5.3–7.8`, electrical conductivity `< 10 mS/m`)**.[^vanschoor_2025] High-alkalinity, mineral-rich water (`pH 8.3`, `EC > 10 mS/m`) degrades sweet fynbos-floral volatiles into stale `'date pudding'` notes, unacceptably darkens cup color, and reduces extractable `mangiferin`, `isomangiferin`, and iriflophenone glucosides.[^vanschoor_2025]

[^sanbi_genistoides]: SANBI PlantZAfrica — *Cyclopia genistoides*: https://pza.sanbi.org/cyclopia-genistoides
[^redlist_intermedia]: SANBI Red List — *Cyclopia intermedia*: https://redlist.sanbi.org/species.php?species=439-30
[^redlist_subternata]: SANBI Red List — *Cyclopia subternata*: https://redlist.sanbi.org/species.php?species=439-64
[^omoruyi_2023]: Omoruyi & Volschenk (2023) — *Rooibos and Honeybush Polyphenols & Biocontrol*: https://pmc.ncbi.nlm.nih.gov/articles/PMC10269529/
[^im_2014]: Im et al. (2014) — *Non-Fermented and Fermented Cyclopia intermedia Extracts*: https://pmc.ncbi.nlm.nih.gov/articles/PMC4232710/
[^vanschoor_2025]: van Schoor et al. (2025) — *Water Quality Impact on Honeybush Infusions*: https://pmc.ncbi.nlm.nih.gov/articles/PMC12663755/
[^pmc7231271]: Commercial Honeybush Volatiles and Sensory Lexicon (2020): https://pmc.ncbi.nlm.nih.gov/articles/PMC7231271/
