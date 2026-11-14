---
type: Guide
title: 'Sesame postharvest moisture: evidence and limits'
description: Distinguish commercial cutting and storage targets from a complete household protocol.
status: draft
sources:
- id: nc-sesame-2026
  title: David Suchoff, Shannon Henriquez Inoa, Brad Thompson and Willie Howell — Sesame Production Fact
    Sheet, NC State Extension (23 March 2026)
  resource: https://content.ces.ncsu.edu/sesame-production-fact-sheet
- id: ontario-sesame
  title: 'Ontario Ministry of Agriculture — Specialty Cropportunities: Sesame (17 October 2012)'
  resource: https://www.omafra.gov.on.ca/CropOp/en/indus_misc/oil_crops/ses.html
- id: alemayehu-sesame-storage
  title: Samuel Alemayehu, Fetien Abay Abera, Kiros Meles Ayimut, Ross Darnell, Rizana Mahroof, Jagger
    Harvey and Bhadriraju Subramanyam — Effects of Storage Duration and Structures on Sesame Seed Germination,
    Mold Growth, and Mycotoxin Accumulation (2023), Toxins 15:39
  resource: https://pdfs.semanticscholar.org/53e5/1b911d6b300e322728cd2f18f7a363a6cadd.pdf
- id: armstrong-sesame-emc
  title: Paul R. Armstrong, Elizabeth B. Maghirang, Bhadriraju Subramanyam and Samuel G. McNeill — Equilibrium
    Moisture Content of Kabuli Chickpea, Black Sesame, and White Sesame Seeds (2017), repository abstract
  resource: https://uknowledge.uky.edu/bae_facpub/215/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: nc-cutting
    kind: descriptive
    statement: North Carolina guidance specifies 7% seed moisture at cutting.
    applicability:
      conditions: 2026 North Carolina commercial harvest guidance; not a household shelf-life claim.
    evidence:
    - source_id: nc-sesame-2026
      relation: supports
      locator: Harvest, paragraph on brittle stems and cutting
    quantity:
      property: seed_moisture_at_cutting
      unit: '%'
      value: 7
      basis: Source percentage; wet/dry basis and meter calibration are not specified.
  - id: ontario-harvest
    kind: descriptive
    statement: Ontario’s profile calls for crop moisture below 6% before harvest.
    applicability:
      conditions: 2012 Ontario commercial crop profile; limited local production evidence.
    evidence:
    - source_id: ontario-sesame
      relation: supports
      locator: Additional Harvest Notes
    quantity:
      property: preharvest_moisture_threshold
      unit: '%'
      value: 6
      basis: Strictly below this value; source says crop moisture and does not specify measurement basis.
  - id: ontario-storage
    kind: descriptive
    statement: Ontario’s profile specifies seed moisture of 6% or less for storage.
    applicability:
      conditions: 2012 commercial storage guidance; not proof of household pathogen control or shelf life.
    evidence:
    - source_id: ontario-sesame
      relation: supports
      locator: Days to harvest
    quantity:
      property: maximum_storage_seed_moisture
      unit: '%'
      value: 6
      basis: At most this percentage; source does not specify wet/dry basis or measurement protocol.
  - id: meter
    kind: descriptive
    statement: NC State recommends a handheld grain moisture meter when checking combine settings.
    applicability:
      conditions: North Carolina mechanical harvesting; source does not name a sesame calibration.
    evidence:
    - source_id: nc-sesame-2026
      relation: supports
      locator: Harvest — Combine settings
  - id: ethiopia-design
    kind: descriptive
    statement: The Mekelle experiment compared PICS, Super GrainPro, polypropylene and jute bags using
      Setit I sesame during July–December 2017.
    applicability:
      conditions: Single Ethiopian study, not validation of every household container.
    evidence:
    - source_id: alemayehu-sesame-storage
      relation: supports
      locator: Sections 5.1–5.2
  - id: ethiopia-sampling
    kind: descriptive
    statement: Samples combined seed from upper, middle and lower bag positions after gas measurements.
    applicability:
      conditions: Study sampling method; bags were opened repeatedly, not kept unopened throughout.
    evidence:
    - source_id: alemayehu-sesame-storage
      relation: supports
      locator: Section 5.3
  - id: ethiopia-emc
    kind: descriptive
    statement: The study estimated equilibrium moisture from measured temperature and relative humidity
      using a meter described as validated with black sesame.
    applicability:
      conditions: Reported method, not an independent calibration audit or gravimetric measurement.
    evidence:
    - source_id: alemayehu-sesame-storage
      relation: supports
      locator: Section 5.3
  - id: model-branches
    kind: descriptive
    statement: Armstrong and colleagues developed separate adsorption and desorption models for black
      and white sesame.
    applicability:
      conditions: Abstract-level inspection only; model coefficients and full laboratory methods not inspected.
    evidence:
    - source_id: armstrong-sesame-emc
      relation: supports
      locator: Repository Abstract, model-development paragraphs
  - id: model-basis
    kind: descriptive
    statement: The model-development abstract reports moisture content on a dry basis.
    applicability:
      conditions: Dry-basis model reporting; not a basis assignment for other sources’ storage thresholds.
    evidence:
    - source_id: armstrong-sesame-emc
      relation: supports
      locator: Repository Abstract, MC_db ranges and prediction statistics
---

# Sesame postharvest moisture: evidence and limits

Use this evidence alongside [hand harvest](../procedures/harvest-sesame.md). A measured moisture target addresses a different question from how long cut plants were left to dry.

<a id="nc-cutting"></a>
North Carolina guidance specifies 7% seed moisture at cutting.[^nc-sesame-2026]

<a id="ontario-harvest"></a>
Ontario’s profile calls for crop moisture below 6% before harvest.[^ontario-sesame]

<a id="ontario-storage"></a>
Ontario’s profile specifies seed moisture of 6% or less for storage.[^ontario-sesame]

<a id="meter"></a>
NC State recommends a handheld grain moisture meter when checking combine settings.[^nc-sesame-2026]

## Resolve measurement before using a threshold

The cutting and storage figures refer to distinct stages and regions. Do not average them or treat meeting the higher cutting value as meeting the lower storage target. The Ontario page identifies no local research projects used to create its profile and was last modified in 2012; its numerical advice is not a new Ontario trial.

Before assigning a storage decision, obtain a sesame-compatible measurement method: sample preparation and representativeness, instrument calibration, temperature correction if required, and wet- or dry-basis reporting. These are editorial verification requirements, not settings established by the inspected pages. Neither page validates an improvised kitchen-oven method. Record the actual reading and method, not just days of sun drying.

Moisture alone does not establish contamination status, a pathogen-reduction process, acceptable packaging or a safe storage duration. This guide therefore does not complete household seed storage or edible sprout handling. The two regional hand-drying sequences remain separate from these commercial thresholds.

[Crop hub](../crops/sesame.md) · [Source record](../sources/sesame-research.md).


[^nc-sesame-2026]: [David Suchoff, Shannon Henriquez Inoa, Brad Thompson and Willie Howell — Sesame Production Fact Sheet, NC State Extension (23 March 2026)](https://content.ces.ncsu.edu/sesame-production-fact-sheet).
[^ontario-sesame]: [Ontario Ministry of Agriculture — Specialty Cropportunities: Sesame (17 October 2012)](https://www.omafra.gov.on.ca/CropOp/en/indus_misc/oil_crops/ses.html).

## Ethiopian storage and measurement research

<a id="ethiopia-design"></a>
The Mekelle experiment compared PICS, Super GrainPro, polypropylene and jute bags using Setit I sesame during July–December 2017.[^alemayehu-sesame-storage]

<a id="ethiopia-sampling"></a>
Samples combined seed from upper, middle and lower bag positions after gas measurements.[^alemayehu-sesame-storage]

<a id="ethiopia-emc"></a>
The study estimated equilibrium moisture from measured temperature and relative humidity using a meter described as validated with black sesame.[^alemayehu-sesame-storage]

<a id="model-branches"></a>
Armstrong and colleagues developed separate adsorption and desorption models for black and white sesame.[^armstrong-sesame-emc]

<a id="model-basis"></a>
The model-development abstract reports moisture content on a dry basis.[^armstrong-sesame-emc]

This resolves how moisture was estimated in that experiment, not whether any available meter is suitable for a different seed lot. Temperature/humidity inference requires the applicable model and its operating range. The 2017 repository abstract does not provide a complete implementation or independent field-calibration protocol. Do not compare its dry-basis numbers directly with a threshold whose basis is unspecified.

The storage study evaluated germination, cultured fungi and mycotoxins as separate outcomes. Germination is not a food-safety assay. No numerical efficacy result, detoxification claim or household shelf life is adopted here. Next inspect the full model paper, coefficients, calibration validation and uncertainty before authoring a measurement procedure.

[^alemayehu-sesame-storage]: [Samuel Alemayehu, Fetien Abay Abera, Kiros Meles Ayimut, Ross Darnell, Rizana Mahroof, Jagger Harvey and Bhadriraju Subramanyam — Effects of Storage Duration and Structures on Sesame Seed Germination, Mold Growth, and Mycotoxin Accumulation (2023), Toxins 15:39](https://pdfs.semanticscholar.org/53e5/1b911d6b300e322728cd2f18f7a363a6cadd.pdf).

[^armstrong-sesame-emc]: [Paul R. Armstrong, Elizabeth B. Maghirang, Bhadriraju Subramanyam and Samuel G. McNeill — Equilibrium Moisture Content of Kabuli Chickpea, Black Sesame, and White Sesame Seeds (2017), repository abstract](https://uknowledge.uky.edu/bae_facpub/215/).
