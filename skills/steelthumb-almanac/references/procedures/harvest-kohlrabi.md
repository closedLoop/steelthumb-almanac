---
type: Procedure
title: Harvest kohlrabi stems
description: Choose an ordinary-size or mini endpoint and remove the plant.
status: draft
sources:
- id: umn-kohlrabi
  title: Marissa Schuh and Jill MacKenzie — Growing kohlrabi in home gardens (reviewed 2024)
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-kohlrabi
- id: rhs-kohlrabi
  title: RHS Advice Team — How to Grow Kohlrabi (undated)
  resource: https://www.rhs.org.uk/vegetables/kohl-rabi/grow-your-own
- id: illinois-kohlrabi
  title: Illinois Extension — Kohlrabi (undated)
  resource: https://extension.illinois.edu/gardening/kohlrabi
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: size
    kind: recommendation
    statement: UMN recommends harvesting ordinary kohlrabi at 2–3 inches stem width.
    applicability:
      conditions: UK outdoor ordinary-size kohlrabi route; US extension transfers identified separately.
        Giant cultivars excluded.
    evidence:
    - source_id: umn-kohlrabi
      relation: supports
      locator: Harvest
    quantity:
      property: harvest_stem_diameter
      unit: in
      min: 2
      max: 3
      basis: Ordinary-size stems; giant cultivars have separate endpoints.
  - id: mini
    kind: descriptive
    statement: RHS container guidance targets golf-ball-sized stems.
    applicability:
      conditions: UK outdoor ordinary-size kohlrabi route; US extension transfers identified separately.
        Giant cultivars excluded.
    evidence:
    - source_id: rhs-kohlrabi
      relation: supports
      locator: Sowing in containers
  - id: cut
    kind: recommendation
    statement: Pull the plant or cut it at ground level.
    applicability:
      conditions: UK outdoor ordinary-size kohlrabi route; US extension transfers identified separately.
        Giant cultivars excluded.
    evidence:
    - source_id: illinois-kohlrabi
      relation: supports
      locator: Harvesting Kohlrabi
  relations:
  - predicate: applies_to
    target: /crops/kohlrabi.md
---

# Harvest kohlrabi stems

Identify the planted [kohlrabi](../crops/kohlrabi.md) cultivar and its intended endpoint. Have a ruler and cutting tool if using the cut method. Measure the swollen stem rather than the leaf spread. These are fresh-harvest instructions, not a storage or preservation protocol.

<a id="size"></a>
UMN recommends harvesting ordinary kohlrabi at 2–3 inches stem width.[^umn-kohlrabi]

<a id="mini"></a>
RHS container guidance targets golf-ball-sized stems.[^rhs-kohlrabi]

<a id="cut"></a>
Pull the plant or cut it at ground level.[^illinois-kohlrabi]

UMN supplies the ordinary-size endpoint, RHS the container mini endpoint, and Illinois the physical action. This combination is editorial. Giant selections require their own packet and quality checks; do not infer their endpoint from this route. Record date, stem size and texture, including disappointing results. Repeated sowings are separate plants; no regrowth harvest is promised after cutting.

[Care and investigation](care-for-kohlrabi.md) · [Source review](../sources/kohlrabi-research.md). Refrigeration conditions, storage duration and preservation remain unauthored.


[^umn-kohlrabi]: [Marissa Schuh and Jill MacKenzie — Growing kohlrabi in home gardens (reviewed 2024)](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/growing-kohlrabi).
[^rhs-kohlrabi]: [RHS Advice Team — How to Grow Kohlrabi (undated)](https://www.rhs.org.uk/vegetables/kohl-rabi/grow-your-own).
[^illinois-kohlrabi]: [Illinois Extension — Kohlrabi (undated)](https://extension.illinois.edu/gardening/kohlrabi).


[Jammu and Kashmir knol-khol context](../guides/kohlrabi-jammu-kashmir.md).
