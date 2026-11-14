---
type: Procedure
title: Direct-sow Burgundy sprouting broccoli
description: Named field sowing and thinning route with local season and nutrient inputs.
status: draft
sources:
- id: johnnys-burgundy
  title: Johnny’s Selected Seeds — Burgundy F1, product 3460
  resource: https://www.johnnyseeds.com/featured/burgundy-f1-broccoli-seed-3460.html?cgid=featured
- id: johnnys-mini-8304
  title: Johnny’s Selected Seeds — Mini Broccoli Production, sheet 8304
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwf8cc89c2/assets/information/8304-broccoli-early-sprouting-production.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose fertile, well-drained soil rich in organic matter and maintain consistent moisture.
    applicability:
      conditions: Burgundy F1 sprouting broccoli in soil beds; supplier direct-sowing branch, local season
        and fertility plan required.
    evidence:
    - source_id: johnnys-burgundy
      relation: supports
      locator: Growing Information — Culture
  - id: sow
    kind: recommendation
    statement: Direct-sow 2–3 seeds per foot, ½ inch deep, in rows 18–36 inches apart.
    applicability:
      conditions: Burgundy F1 sprouting broccoli in soil beds; supplier direct-sowing branch, local season
        and fertility plan required.
    evidence:
    - source_id: johnnys-burgundy
      relation: supports
      locator: Growing Information — Direct Seeding
    quantity:
      property: sowing_depth
      unit: in
      value: 0.5
      basis: Direct sowing; 2–3 seeds/ft and 18–36 in rows.
  - id: thin
    kind: recommendation
    statement: Thin Burgundy to 12–18 inches between plants.
    applicability:
      conditions: Burgundy F1 sprouting broccoli in soil beds; supplier direct-sowing branch, local season
        and fertility plan required.
    evidence:
    - source_id: johnnys-burgundy
      relation: supports
      locator: Growing Information — Direct Seeding and Transplanting, Burgundy entry
    quantity:
      property: plant_spacing
      unit: in
      min: 12
      max: 18
      basis: Named Burgundy final spacing; not sowing density.
  - id: fertility
    kind: recommendation
    statement: The mini-broccoli sheet calls for no in-season fertilizer where soil fertility is adequate;
      deficient soil needs supplemental feeding.
    applicability:
      conditions: Burgundy F1 sprouting broccoli in soil beds; supplier direct-sowing branch, local season
        and fertility plan required.
    evidence:
    - source_id: johnnys-mini-8304
      relation: supports
      locator: PDF page 1, Fertilizing
  relations:
  - predicate: applies_to
    target: /crops/sprouting-broccoli.md
---

# Direct-sow Burgundy sprouting broccoli

Use labeled [Burgundy F1](../cultivars/broccoli-burgundy.md) seed, a prepared irrigable bed and a means of measuring depth and spacing. Resolve the [cold-exposure question](../cultivars/broccoli-burgundy.md#cold) and local sowing season before starting; this procedure does not assign a universal date.

<a id="site"></a>
Choose fertile, well-drained soil rich in organic matter and maintain consistent moisture.[^johnnys-burgundy]

<a id="sow"></a>
Direct-sow 2–3 seeds per foot, ½ inch deep, in rows 18–36 inches apart.[^johnnys-burgundy]

<a id="thin"></a>
Thin Burgundy to 12–18 inches between plants.[^johnnys-burgundy]

<a id="fertility"></a>
The mini-broccoli sheet calls for no in-season fertilizer where soil fertility is adequate; deficient soil needs supplemental feeding.[^johnnys-mini-8304]

## Care and follow-up

Select any required fertilizer from a soil assessment and applicable product directions; this collection has no numerical nutrient prescription. Editorial monitoring: inspect the seed row for emergence, check soil moisture rather than relying on a calendar, and record thinning and subsequent plant growth. For patchy emergence, compare seed placement, moisture and surface crusting before deciding whether to resow. These checks are an investigation, not a proven diagnosis.

Proceed to [Burgundy pinching and shoot harvest](harvest-burgundy-broccoli.md). The generic [sprouting-broccoli support and pest-exclusion guidance](plant-sprouting-broccoli.md#care) is a separately scoped UK reference; transferring it is an editorial adaptation. Purchased transplants or module sowing require their own nursery directions. Container, fabric and soilless routes remain unresolved. [Source review](../sources/sprouting-broccoli-research.md#burgundy-route).


[^johnnys-burgundy]: [Johnny’s Selected Seeds — Burgundy F1, product 3460](https://www.johnnyseeds.com/featured/burgundy-f1-broccoli-seed-3460.html?cgid=featured).
[^johnnys-mini-8304]: [Johnny’s Selected Seeds — Mini Broccoli Production, sheet 8304](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwf8cc89c2/assets/information/8304-broccoli-early-sprouting-production.pdf).

[Sprouting broccoli crop hub](../crops/sprouting-broccoli.md).
