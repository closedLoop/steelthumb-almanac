---
type: Guide
title: 'Tava nursery evidence: preserve source and seed-lot context'
description: Preparation direction and non-equivalent nursery metrics from Pacific
  agroforestry and Thai restoration sources.
status: draft
sources:
- id: thomson-thaman-tava2006
  title: Lex A. J. Thomson and Randolph R. Thaman — Pometia pinnata (tava), version
    2.1, April 2006; in C. R. Elevitch (ed.), Species Profiles for Pacific Island
    Agroforestry, Permanent Agriculture Resources
  resource: https://raskisimani.com/wp-content/uploads/2013/01/pometia-pinnata-tava-soapberry-family.pdf
- id: forru-tava
  title: FORRU-CMU — Pometia pinnata J.R. Forst. & G. Forst (SAPINDACEAE); undated
    restoration species page
  resource: https://www.forru.org/species/pometia-pinnata-j-r-forst-g-forst-sapindaceae
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: clean
    kind: descriptive
    statement: The Pacific profile recommends removing the fruit flesh and sowing
      promptly after cleaning.
    applicability:
      conditions: Pacific species-profile guidance; no full seed-lot nursery protocol.
    evidence:
    - source_id: thomson-thaman-tava2006
      relation: supports
      locator: Printed pp. 7–8, Seed processing; Seed pretreatment
  - id: viability
    kind: descriptive
    statement: It gives fresh-seed initial viability above 90% as an example.
    applicability:
      conditions: Example of initial fresh-seed viability; not a guaranteed germination
        outcome.
    evidence:
    - source_id: thomson-thaman-tava2006
      relation: supports
      locator: Printed p. 8, Germination
    quantity:
      property: reported_viability_threshold
      unit: '%'
      value: 90
      basis: Source example is strictly above this threshold, not exactly 90% or an
        average.
  - id: gp
    kind: descriptive
    statement: FORRU reports an approximate GP of 10% in its sapling-growing guidance.
    applicability:
      conditions: Thai restoration context; GP retained as printed; underlying seed
        lot and denominator not supplied.
    evidence:
    - source_id: forru-tava
      relation: supports
      locator: How are saplings grown?
    quantity:
      property: reported_GP
      unit: '%'
      value: 10
      basis: Approximate page-reported figure; not an independently audited trial
        result.
  - id: transfer
    kind: descriptive
    statement: FORRU describes pot transfer around 35 days; the Pacific profile favours
      prompt transfer after germination.
    applicability:
      conditions: Different source schedules, not a combined nursery recommendation;
        time origin for FORRU figure not explicit.
    evidence:
    - source_id: forru-tava
      relation: supports
      locator: How are saplings grown?
    - source_id: thomson-thaman-tava2006
      relation: supports
      locator: Printed p. 8, Growing area — Shade house
    quantity:
      property: reported_pot_transfer_interval
      unit: day
      value: 35
      basis: Approximate FORRU interval; starting event unspecified; not the Pacific
        recommendation.
---

# Tava nursery evidence: preserve source and seed-lot context

Use this guide to choose further nursery evidence for identified [tava](../crops/tava.md). It is not a complete sowing procedure: container geometry, depth, medium, moisture/light controls and transfer handling still need a coherent local protocol.

## Starting material

<a id="clean"></a>The Pacific profile recommends removing the fruit flesh and sowing promptly after cleaning.[^thomson-thaman-tava2006] Obtain a confirmed, appropriately collected seed lot and have the receiving nursery setup ready before preparation. Do not treat a fruit-use selection and an unselected restoration lot as the same production material.

## Compare the right measure

<a id="viability"></a>It gives fresh-seed initial viability above 90% as an example.[^thomson-thaman-tava2006]

<a id="gp"></a>FORRU reports an approximate GP of 10% in its sapling-growing guidance.[^forru-tava]

Keep initial viability and the reported germination figure separate. Neither passage supplies a matched experiment with the same seed lot, storage history, denominator and conditions. Do not average the values, assign their difference to climate, or promise either result for a new batch. The guide retains FORRU's GP abbreviation as printed; obtain its trial definitions and underlying records before quantitative comparison.

<a id="transfer"></a>FORRU describes pot transfer around 35 days; the Pacific profile favours prompt transfer after germination.[^forru-tava][^thomson-thaman-tava2006] The sources do not establish a common starting event or development stage for these schedules. Select a nursery protocol before choosing a transfer date rather than combining their numbers.

## Investigate a poor batch

Record collection and sowing dates, storage and cleaning history, nursery conditions, numbers sown and separately observed emergence. Distinguish an absent emergence record from visible decay or damage. Ask the supplier which endpoint its stated success rate measures and whether the stock has the same handling history. These are editorial evidence checks, not a seed-viability assay.

Do not compensate for uncertainty by adopting the restoration page's field fertilizer quantity or planting density as fruit-production instructions. Product identity and orchard objectives remain unresolved. Seek local nursery assessment for persistent deterioration and retain failed as well as successful batch records. No actual growing outcomes were supplied for this guide.

The [source record](../sources/tava-research.md) lists the inspected passages and next research. Field establishment, ongoing fruit-tree care, physical harvest and food handling remain open.


[^thomson-thaman-tava2006]: [Lex A. J. Thomson and Randolph R. Thaman — Pometia pinnata (tava), version 2.1, April 2006; in C. R. Elevitch (ed.), Species Profiles for Pacific Island Agroforestry, Permanent Agriculture Resources](https://raskisimani.com/wp-content/uploads/2013/01/pometia-pinnata-tava-soapberry-family.pdf).
[^forru-tava]: [FORRU-CMU — Pometia pinnata J.R. Forst. & G. Forst (SAPINDACEAE); undated restoration species page](https://www.forru.org/species/pometia-pinnata-j-r-forst-g-forst-sapindaceae).
