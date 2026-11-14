---
type: Cultivar
title: Blackcurrant Ben Sarek
description: A compact named blackcurrant with source-specific descriptive traits.
status: draft
sources:
- id: rhs-sarek
  title: RHS — Ribes nigrum Ben Sarek
  resource: https://www.rhs.org.uk/plants/85003/ribes-nigrum-ben-sarek-b/details
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: compact
    kind: descriptive
    statement: RHS describes Ben Sarek as compact, reaching 1.5 m, with black mid-season fruit for culinary
      or dessert use.
    applicability:
      conditions: RHS cultivar description; UK seasonal classification, not a global harvest date.
    evidence:
    - source_id: rhs-sarek
      relation: supports
      locator: Description below heading
    quantity:
      property: described_height
      unit: m
      value: 1.5
      basis: Described height to 1.5 m; not a pot size or guaranteed maximum in all conditions.
  relations:
  - predicate: cultivar_of
    target: /crops/blackcurrant.md
---

# Blackcurrant Ben Sarek

<a id="compact"></a>
RHS describes Ben Sarek as compact, reaching 1.5 m, with black mid-season fruit for culinary or dessert use.[^rhs-sarek]

Use a plant labeled with this cultivar and record the nursery and health certification where supplied. “Mid-season” is relative to the source's local blackcurrant season. No yield, cold-region survival, disease immunity or synchronized bunch-ripening claim follows from the description.

The [crop hub](../crops/blackcurrant.md) links planting, care, pruning and harvest. The [pot route](../procedures/plant-blackcurrant.md#pot) uses general blackcurrant guidance, not an independent Ben Sarek container trial. Ontario blister-rust site suitability and Nordic overwintering remain open decisions. Do not propagate unidentified or unhealthy stock merely to reproduce the cultivar name.


[^rhs-sarek]: [RHS — Ribes nigrum Ben Sarek](https://www.rhs.org.uk/plants/85003/ribes-nigrum-ben-sarek-b/details).
