---
type: Procedure
title: Direct-sow broccoli raab
description: Supplier sowing branch with separately attributed RHS site and watering guidance.
status: draft
sources:
- id: rhs-raab
  title: RHS — Brassica rapa Ruvo Group
  resource: https://www.rhs.org.uk/plants/157220/brassica-rapa-ruvo-group/details
- id: johnnys-raab
  title: Johnny’s — Broccoli Rabe (Raab), Key Growing Information
  resource: https://www.johnnyseeds.com/growers-library/vegetables/broccoli/broccoli-raab-key-growing-information.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Use a sunny position with moist, well-drained soil.
    applicability:
      conditions: Broccoli raab/rapini, Brassica rapa Ruvo Group, for leaves and budded shoots in soil
        beds; not Brassica oleracea sprouting broccoli.
    evidence:
    - source_id: rhs-raab
      relation: supports
      locator: Position and Growing Conditions
  - id: sow
    kind: recommendation
    statement: Johnny’s direct-sowing route places seed 1–2 inches apart, ¼–½ inch deep, in rows 18–24
      inches apart.
    applicability:
      conditions: Broccoli raab/rapini, Brassica rapa Ruvo Group, for leaves and budded shoots in soil
        beds; not Brassica oleracea sprouting broccoli.
    evidence:
    - source_id: johnnys-raab
      relation: supports
      locator: Culture — Direct seed
    quantity:
      property: sowing_depth
      unit: in
      min: 0.25
      max: 0.5
      basis: Direct sowing; seed and row distances retained in statement.
  - id: thin
    kind: recommendation
    statement: Thin direct-sown raab to 4–6 inches between plants.
    applicability:
      conditions: Broccoli raab/rapini, Brassica rapa Ruvo Group, for leaves and budded shoots in soil
        beds; not Brassica oleracea sprouting broccoli.
    evidence:
    - source_id: johnnys-raab
      relation: supports
      locator: Culture — Direct seed
    quantity:
      property: plant_spacing
      unit: in
      min: 4
      max: 6
      basis: Final spacing for direct sowing, not the separate transplant recommendation.
  - id: water
    kind: recommendation
    statement: RHS emphasizes watering during summer.
    applicability:
      conditions: Broccoli raab/rapini, Brassica rapa Ruvo Group, for leaves and budded shoots in soil
        beds; not Brassica oleracea sprouting broccoli.
    evidence:
    - source_id: rhs-raab
      relation: supports
      locator: How to Grow — Cultivation
  - id: protect
    kind: recommendation
    statement: Use fabric row covers to exclude insects from young plants.
    applicability:
      conditions: Broccoli raab/rapini, Brassica rapa Ruvo Group, for leaves and budded shoots in soil
        beds; not Brassica oleracea sprouting broccoli.
    evidence:
    - source_id: johnnys-raab
      relation: supports
      locator: Diseases and Pests
  relations:
  - predicate: applies_to
    target: /crops/broccoli-raab.md
---

# Direct-sow broccoli raab

Use labeled [raab](../crops/broccoli-raab.md) seed, a prepared bed, water, depth/spacing measures and insect-exclusion fabric. Choose the local season from the actual cultivar packet before sowing. Resolve nutrient amendments through local soil and product guidance; no fertilizer dose is established here.

<a id="site"></a>
Use a sunny position with moist, well-drained soil.[^rhs-raab]

<a id="sow"></a>
Johnny’s direct-sowing route places seed 1–2 inches apart, ¼–½ inch deep, in rows 18–24 inches apart.[^johnnys-raab]

<a id="thin"></a>
Thin direct-sown raab to 4–6 inches between plants.[^johnnys-raab]

<a id="water"></a>
RHS emphasizes watering during summer.[^rhs-raab]

<a id="protect"></a>
Use fabric row covers to exclude insects from young plants.[^johnnys-raab]

## Inspect and continue

This is an editorial combination of supplier establishment and RHS site/care guidance, not a tested multi-source protocol. Check emergence, soil moisture and cover integrity; record thinning and later growth. If seedlings fail to thrive, distinguish missing emergence from damaged emerged leaves and inspect under the cover rather than assuming a nutrient deficiency. Unexplained collapse or persistent injury needs local diagnosis.

Continue to [harvest](harvest-broccoli-raab.md). Do not substitute the much denser Florida greens layout or a transplant spacing without selecting that separate route. Quantitative irrigation, product nutrition and exact local seasonal suitability remain inputs. Pot volume and protected-system settings are unresolved.


[^rhs-raab]: [RHS — Brassica rapa Ruvo Group](https://www.rhs.org.uk/plants/157220/brassica-rapa-ruvo-group/details).
[^johnnys-raab]: [Johnny’s — Broccoli Rabe (Raab), Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/broccoli/broccoli-raab-key-growing-information.html).
