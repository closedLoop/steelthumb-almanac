---
type: Procedure
title: "Harvest and Cure Jujube"
status: draft
sources:
  - id: nmsu_h330
    title: "NMSU Extension Guide H-330: Jujube - Chinese Date in New Mexico"
    resource: https://pubs.nmsu.edu/_h/H330/
  - id: nmsu_h340
    title: "NMSU Extension Guide H-340: Jujube Cultivars in New Mexico"
    resource: https://pubs.nmsu.edu/_h/H340/index.html
  - id: tamu_jujube
    title: "Texas A&M AgriLife Extension: Jujubes - Easiest Tree Fruit for Home Gardeners"
    resource: https://mytexas.ag.tamu.edu/publications/jujubes-easiest-tree-fruit-for-home-gardeners/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  stage: harvest
  relations:
    - predicate: applies_to
      target: /crops/jujube.md
  claims:
    - id: harvest-jujube-crisp-fresh-stage
      kind: recommendation
      statement: Harvest fresh-eating cultivars across multiple passes once fruit reach cultivar-specific crisp maturity (creamy stage for Dongzao, or half-red/half-creamy to full-red mahogany for Li and most fresh types), because picking Li too early leaves fruit flavorless and prone to permanent scratch marks.
      evidence:
        - source_id: nmsu_h340
          relation: supports
          locator: Multiple picks and Dongzao creamy vs Li half-red harvest thresholds
        - source_id: nmsu_h330
          relation: supports
          locator: Non-uniform maturation and staggered fresh picking
    - id: harvest-jujube-fresh-cold-storage
      kind: recommendation
      statement: Chill freshly picked crisp jujubes promptly at 40 F (4 C) to hold firm apple-like crunch for 2 weeks or longer.
      quantity:
        property: fresh cold storage temperature
        value: 40
        unit: F
      evidence:
        - source_id: nmsu_h330
          relation: supports
          locator: Storage at 40 F (4 C) for 2+ weeks crisp retention
    - id: harvest-jujube-dried-climate-split
      kind: recommendation
      statement: For shriveled red dates, allow full-red fruit of high-Brix drying cultivars (such as Jinsi 2, Jinsi 3, Jinkuiwang, Sihong, and Lang) to partially sun-cure on the tree in dry semiarid climates, but harvest promptly at full red and finish in a dryer in humid regions before rain causes yeast or mold spoilage.
      evidence:
        - source_id: nmsu_h330
          relation: supports
          locator: Tree-cure semiarid vs humid-region full-red dry-down protocol
        - source_id: nmsu_h340
          relation: supports
          locator: High-Brix drying cultivar performance
    - id: harvest-jujube-rain-crack-investigate
      kind: recommendation
      statement: Scout ripe canopies ahead of late-summer storms to harvest susceptible thin-skinned early cultivars (e.g., Fucuimi) before rain cracking ruins marketability, and separate crack-rot spoilage from Alternaria spot or insect boring.
      evidence:
        - source_id: nmsu_h340
          relation: supports
          locator: Fucuimi harvest rain-cracking sensitivity and bird loss
        - source_id: nmsu_h330
          relation: supports
          locator: Alternaria leaf spot and Carposina boring distinction
    - id: harvest-jujube-sharp-pit-handling
      kind: recommendation
      statement: Label fresh and dried jujubes (except incomplete-kernel Pitless lots) with a hard sharp-pointed pit warning before serving, and wear leather gloves when picking inside thorny branches.
      evidence:
        - source_id: nmsu_h330
          relation: supports
          locator: Hard pointed seed caution for fresh and dried dates
        - source_id: nmsu_h340
          relation: qualifies
          locator: Pitless cultivar exception
        - source_id: tamu_jujube
          relation: supports
          locator: Spine protection during orchard tasks
---

# Harvest and Cure Jujube

Applies to [Jujube](../crops/jujube.md).

## Staggered crisp fresh-eating harvest

<a id="harvest-jujube-crisp-fresh-stage"></a>Because jujube blooms continuously over weeks, fruit on the same branch ripen unevenly from August into October and require multiple hand harvests [^nmsu_h330] [^nmsu_h340]. Adjust the color pick cue to the cultivar: `Dongzao` already eats crisp and sweet at the creamy-yellow stage, whereas standard commercial fresh cultivars such as `Li` are insipid and retain fingernail scars if picked creamy-white and should wait until the half-creamy/half-red-brown stage (`26–33° Brix` at full red) [^nmsu_h340]. Wear sturdy gloves when reaching into spiny varieties such as `Sugar Cane` and `Chico` [^tamu_jujube] [^nmsu_h340].

<a id="harvest-jujube-fresh-cold-storage"></a>Cool crisp fresh lots rapidly and hold near 40°F (4°C) in vented containers; properly matured fresh jujubes hold crunch for 2 weeks or more without mealy breakdown, though thin-skinned early `Honeyjar` shrivels sooner than thicker-skinned selections once fully red [^nmsu_h330] [^nmsu_h340].

## Dried red-date stage by climate

<a id="harvest-jujube-dried-climate-split"></a>High-sugar drying and multipurpose cultivars (`Jinsi 2`, `Jinsi 3`, `Jinkuiwang`, `Sihong`, `Lang`) accumulate 34–42° Brix by full red coloration [^nmsu_h340]. Follow a regional moisture rule at the red-to-wrinkled transition [^nmsu_h330]:

- **Semiarid / desert climates:** Leave drying cultivars on the tree until fruit transition from glossy dark red to wrinkled reddish-brown "Chinese dates," then shake or hand-pick dry pods and finish briefly in shade/low heat if needed [^nmsu_h330].
- **Humid or rainy-autumn regions:** Pick as soon as fruit reach solid full red rather than leaving them through dew and rain; dehydrate promptly indoors to prevent yeast fermentation and mold inside softening skins [^nmsu_h330].

## Diagnostics and serving safety

<a id="harvest-jujube-rain-crack-investigate"></a>Inspect swelling fruit closely before predicted August–September rainstorms: thin-skinned early cultivars such as `Fucuimi` split rapidly after rainfall and attract birds and secondary rot, distinguishing abiotic rain cracking from sunken dry *Alternaria* lesions or internal frass tunnels of peach fruit moth (*Carposina niponensis*) [^nmsu_h340] [^nmsu_h330].

<a id="harvest-jujube-sharp-pit-handling"></a>Warn eaters and label packaged lots that every standard jujube contains an elongated, needle-pointed woody pit capable of fracturing teeth or injuring the throat if chewed blindly (`Pitless` / `Wuhexiaozao` carries only an incomplete soft seed shell) [^nmsu_h330] [^nmsu_h340].

[^nmsu_h330]: NMSU Extension Guide H-330: *Jujube: Chinese Date in New Mexico* (https://pubs.nmsu.edu/_h/H330/)
[^nmsu_h340]: NMSU Extension Guide H-340: *Jujube Cultivars in New Mexico* (https://pubs.nmsu.edu/_h/H340/index.html)
[^tamu_jujube]: Texas A&M AgriLife Extension: *Jujubes: Easiest Tree Fruit for Home Gardeners* (https://mytexas.ag.tamu.edu/publications/jujubes-easiest-tree-fruit-for-home-gardeners/)
