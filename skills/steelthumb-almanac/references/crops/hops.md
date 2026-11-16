---
type: Crop
title: Hops
description: Perennial dioecious climbing Humulus lupulus bines grown for lupulin-bearing female brewing and infusion cones.
status: draft
sources:
- id: osu-hops
  title: OSU Extension EM 9115 — Growing hops in the home garden
  resource: https://extension.oregonstate.edu/catalog/pub/em9115
- id: psu-hops
  title: Penn State Extension — Growing hops at home
  resource: https://extension.psu.edu/growing-hops-at-home
- id: cornell-hops
  title: Cornell CCE Madison — Growing hops at home
  resource: https://ccemadison.org/agriculture/hops-program/growing-hops-at-home
- id: usu-hops
  title: Utah State University Extension — Hops in the garden (Apr 2020)
  resource: https://extension.usu.edu/yardandgarden/research/hops-in-the-garden.pdf
- id: aspcapro-hops
  title: ASPCApro — The rising danger of hops ingestion in pets
  resource: https://www.aspcapro.org/resource/rising-danger-hops-ingestion-pets
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Hops (Humulus lupulus L.) are perennial dioecious climbing herbs whose clockwise-twining hexagonal bines use hooked hairs to grip tall supports; only female plants produce the resinous lupulin-bearing cones used for brewing.
    applicability:
      conditions: Cultivated clonal female cultivars planted via dormant rhizomes or potted starts; seed mixes sexes and loses true cultivar chemistry.
    evidence:
    - source_id: osu-hops
      relation: supports
      locator: Introduction / Propagating hops
  - id: japanese-hop-distinction
    kind: descriptive
    statement: Distinguish cultivated Humulus lupulus (typically 3-lobed leaves, including cultivars such as Sorachi Ace) from invasive annual Japanese hop (Humulus japonicus, usually 5 to 7 leaf lobes), which is unsuitable for brewing.
    applicability:
      conditions: Botanical inspection when selecting planting stock or checking volunteers.
    evidence:
    - source_id: psu-hops
      relation: supports
      locator: Choosing hop varieties / Plant biology
  - id: climate-photoperiod
    kind: descriptive
    statement: Commercial and productive home cone production favors temperate regions around 35 to 55 degrees latitude with at least 120 frost-free days and 15 or more hours of summer daylight to trigger flowering.
    quantity:
      property: minimum_frost_free_days
      value: 120
      unit: d
    applicability:
      conditions: Field and trellis cone yield; low-latitude daylength limits cone formation.
    evidence:
    - source_id: cornell-hops
      relation: supports
      locator: Site selection / Sunlight and day length
  - id: soil-ph
    kind: recommendation
    statement: Grow hops in full sun with well-drained sandy loam at soil pH 6.0 to 7.0 (eastern/northeastern guidance) to 6.0 to 7.5 (Utah guidance), avoiding soggy poorly drained ground.
    quantity:
      property: soil_ph
      min: 6.0
      max: 7.5
      unit: pH
    applicability:
      conditions: Well-drained field beds and raised hills; OSU cautions against wet feet.
    evidence:
    - source_id: cornell-hops
      relation: supports
      locator: Soil requirements
    - source_id: usu-hops
      relation: supports
      locator: Site and soil preparation
    - source_id: osu-hops
      relation: supports
      locator: Planting and watering
  - id: dog-toxicity-hazard
    kind: descriptive
    statement: All forms of hops (fresh cones, dried cones, pellets, and spent brewing hops) are hazardous to dogs and can trigger rapid malignant hyperthermia, vomiting, tachycardia, tremors, and death, requiring immediate veterinary care and strict compost/pet exclusion.
    applicability:
      conditions: Household, brewing, harvesting, and spent-hop composting safety around dogs.
    evidence:
    - source_id: aspcapro-hops
      relation: supports
      locator: Clinical overview
---

# Hops

<a id="identity"></a>
Hops (*Humulus lupulus* L.) are perennial dioecious climbing herbs whose clockwise-twining hexagonal bines use hooked hairs to grip tall supports; only female plants produce the resinous lupulin-bearing cones used for brewing.[^osu-hops]

<a id="japanese-hop-distinction"></a>
Distinguish cultivated *Humulus lupulus* (typically 3-lobed leaves, including cultivars such as `Sorachi Ace`) from invasive annual Japanese hop (*Humulus japonicus*, usually 5 to 7 leaf lobes), which is unsuitable for brewing.[^psu-hops]

<a id="climate-photoperiod"></a>
Commercial and productive home cone production favors temperate regions around 35 to 55 degrees latitude with at least 120 frost-free days and 15 or more hours of summer daylight to trigger flowering.[^cornell-hops]

<a id="soil-ph"></a>
Grow hops in full sun with well-drained sandy loam at soil pH 6.0 to 7.0[^cornell-hops] to 6.0 to 7.5,[^usu-hops] avoiding soggy poorly drained ground.[^osu-hops]

<a id="dog-toxicity-hazard"></a>
All forms of hops (fresh cones, dried cones, pellets, and spent brewing hops) are hazardous to dogs and can trigger rapid malignant hyperthermia, vomiting, tachycardia, tremors, and death, requiring immediate veterinary care and strict compost/pet exclusion.[^aspcapro-hops]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Clonal female cultivars (*H. lupulus*—bitter, aroma, or dual-purpose) from virus-free certified rhizomes or potted plants; sterilize cutting tools between hills |
| Trellis & Site | Full sun (12+ hr light in high summer), well-drained pH 6.0–7.5 soil, 14–20 ft rough coir/sisal twine support in [Establish and train hops](../procedures/establish-hops.md) |
| Planting | Hills 3 ft apart (same cultivar) or 5 ft apart (different cultivars); OSU covers rhizomes vertically in late winter while PSU/Cornell/USU plant ~1 in deep in spring |
| Containers | Optional 5-gal drained bucket sunk at ground level to contain spreading rhizomes, pruning any escaped roots in [Establish and train hops](../procedures/establish-hops.md) |
| Bine Training | First year prioritize root growth on a ~4 ft stake; established hills train 2–3 vigorous shoots clockwise per string (~1–3 ft height) and strip lower 1–4 ft foliage mid-season |
| Water & Fertility | Base/drip irrigation only (avoid wet foliage and wet feet); spring nitrogen feed stopped after mid-July so late growth hardens |
| Diagnostics | Inspect pale stunted non-climbing spring shoots for downy mildew spores vs. lower stem vascular browning (*Verticillium*) vs. rough cracked herbicide residue in [Harvest and dry hop cones](../procedures/harvest-hops.md) |
| Harvest & Cure | Dry papery cones with golden-yellow lupulin and strong aroma; air/shade/warm-air dry `<= 125–140°F` until central stem snaps crisply; freeze airtight |
| Pet Safety | Strictly exclude dogs from harvested, raw, dried, and spent composted hops |
| Sources & Gaps | [Source inspection](../sources/hops-research.md) records regional planting disagreements and pelletizing/alpha-acid assay limits |

Spring culinary shoot harvesting and pelletizing/alpha-acid laboratory chemistry were not inspected in primary sources here. No supplied field report is attached.

[^osu-hops]: [OSU Extension EM 9115 — Growing hops in the home garden](https://extension.oregonstate.edu/catalog/pub/em9115).
[^psu-hops]: [Penn State Extension — Growing hops at home](https://extension.psu.edu/growing-hops-at-home).
[^cornell-hops]: [Cornell CCE Madison — Growing hops at home](https://ccemadison.org/agriculture/hops-program/growing-hops-at-home).
[^usu-hops]: [Utah State University Extension — Hops in the garden (Apr 2020)](https://extension.usu.edu/yardandgarden/research/hops-in-the-garden.pdf).
[^aspcapro-hops]: [ASPCApro — The rising danger of hops ingestion in pets](https://www.aspcapro.org/resource/rising-danger-hops-ingestion-pets).
