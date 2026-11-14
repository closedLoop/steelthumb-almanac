---
type: Guide
title: Celtuce production evidence and transfer limits
description: Hydroponic treatment evidence and seasonal cultivar selection without an invented recipe.
status: draft
sources:
- id: pan-celtuce2019
  title: Zhiwei Pan, Helen Kraus, Kathryn Boys and Chris Gunter — Nitrogen and Boron Effect Celtuce Yield
    and Quality in Hydroponic Production; ASHS conference abstract, 24 July 2019
  resource: https://ashs.confex.com/ashs/2019/webprogramarchives/Paper31134.html
- id: davis-celtuce-program
  title: UC Davis Plant Breeding — Celtuce; updated 10 April 2026
  resource: https://plantbreeding.ucdavis.edu/celtuce
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: hydroponic-study
    kind: descriptive
    statement: Pan and colleagues tested the commercial cultivars “Celtuce” and “Summer 38” in a hydroponic
      experiment at NC State in 2018–2019.
    applicability:
      conditions: NC State Raleigh 2018–2019 hydroponic experiment; conference abstract only, not full
        methods or independently reviewed data.
    evidence:
    - source_id: pan-celtuce2019
      relation: supports
      locator: Abstract paragraphs 1–2
  - id: nitrogen-treatments
    kind: descriptive
    statement: The experiment compared nitrogen concentrations of 50, 100, 150 and 200 mg/L with boron
      at 0.5 or 1 mg/L in constant-feed systems.
    applicability:
      conditions: NC State Raleigh 2018–2019 hydroponic experiment; conference abstract only, not full
        methods or independently reviewed data.
    evidence:
    - source_id: pan-celtuce2019
      relation: supports
      locator: Abstract paragraph 2
    quantity:
      property: experimental_nitrogen_concentration
      unit: mg/L
      min: 50
      max: 200
      basis: Bounds of four discrete treatments listed in statement, not a recommended operating range.
  - id: nitrate-tradeoff
    kind: descriptive
    statement: The abstract reports increased yield and quality at the highest nitrogen treatment alongside
      increased celtuce nitrate content.
    applicability:
      conditions: NC State Raleigh 2018–2019 hydroponic experiment; conference abstract only, not full
        methods or independently reviewed data.
    evidence:
    - source_id: pan-celtuce2019
      relation: supports
      locator: Abstract results paragraph beginning The 100 and 150
  - id: daylength
    kind: descriptive
    statement: UC Davis describes long photoperiods as promoting early flowering and associated bitterness
      in celtuce.
    applicability:
      conditions: Program-level explanation; no numerical daylength threshold or universal cultivar response.
    evidence:
    - source_id: davis-celtuce-program
      relation: supports
      locator: Opening celtuce description
---

# Celtuce production evidence and transfer limits

<a id="hydroponic-study"></a>
Pan and colleagues tested the commercial cultivars “Celtuce” and “Summer 38” in a hydroponic experiment at NC State in 2018–2019.[^pan-celtuce2019]

<a id="nitrogen-treatments"></a>
The experiment compared nitrogen concentrations of 50, 100, 150 and 200 mg/L with boron at 0.5 or 1 mg/L in constant-feed systems.[^pan-celtuce2019]

<a id="nitrate-tradeoff"></a>
The abstract reports increased yield and quality at the highest nitrogen treatment alongside increased celtuce nitrate content.[^pan-celtuce2019]

<a id="daylength"></a>
UC Davis describes long photoperiods as promoting early flowering and associated bitterness in celtuce.[^davis-celtuce-program]

## What the evidence supports

The hydroponic experiment establishes crop-specific research for [celtuce](../crops/celtuce.md). It does not establish a home-system formulation: the abstract omits the complete nutrient recipe, nutrient salts, pH/EC management, reservoir replacement, oxygen/flow settings, spacing, harvest endpoint and experimental uncertainty. Do not turn elemental treatment concentrations into fertilizer-product doses. The nitrate result is a measured-composition direction, not a food-safety threshold or dietary conclusion.

The thesis original could not be inspected because the repository returned a bot-check page. The abstract is the only inspected NC State experimental account here. Full methods, data, replication and statistical comparisons need inspection before a production procedure or cultivar ranking can be authored.

## Seasonal choice and investigation

The [Summer 38 profile](../cultivars/celtuce-summer38.md) retains UC Davis preliminary fall/spring evidence. Its season labels describe the trial context rather than hemisphere-independent instructions. Keep cultivar, sowing/transplant dates, local daylength and temperature history when investigating early flowering. The [existing stem-harvest procedure](../procedures/tend-and-harvest-celtuce.md) remains the physical harvest reference; elongation alone does not replace inspection of the intended enlarged stem and flowering stage.

Editorial comparison: observe flowering, stem size and texture separately. Compare the same cultivar across planting windows before attributing an outcome solely to nutrient supply. Davis and Raleigh differ in climate, growing system and evaluation methods; neither result proves performance in Oakland, Ontario, Osaka or another location without applicable evidence. No yield estimate, nutrient optimum or release recommendation is established here.

[Source catalog](../sources/celtuce-research.md).


[^pan-celtuce2019]: [Zhiwei Pan, Helen Kraus, Kathryn Boys and Chris Gunter — Nitrogen and Boron Effect Celtuce Yield and Quality in Hydroponic Production; ASHS conference abstract, 24 July 2019](https://ashs.confex.com/ashs/2019/webprogramarchives/Paper31134.html).
[^davis-celtuce-program]: [UC Davis Plant Breeding — Celtuce; updated 10 April 2026](https://plantbreeding.ucdavis.edu/celtuce).
