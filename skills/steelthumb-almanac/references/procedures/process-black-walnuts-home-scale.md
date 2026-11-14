---
type: Procedure
title: Process a small black-walnut harvest
description: Source-based home hulling, washing, air drying, cracking and freezer storage.
status: draft
sources:
- id: isu-black-post
  title: Eldon Everhart — How to Harvest, Crack, and Store Black Walnuts; Iowa State University, reviewed
    November 2024
  resource: https://yardandgarden.extension.iastate.edu/how-to/how-harvest-crack-and-store-black-walnuts
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sample
    kind: recommendation
    statement: Crack a few nuts to check kernel filling before processing a large batch.
    applicability:
      conditions: Iowa State home-scale black-walnut handling; identified sound mature Juglans nigra nuts.
    evidence:
    - source_id: isu-black-post
      relation: supports
      locator: How to Harvest
  - id: hull
    kind: recommendation
    statement: Remove hulls promptly, using a hammer for small batches; wear rubber gloves against staining.
    applicability:
      conditions: Iowa State home-scale black-walnut handling; identified sound mature Juglans nigra nuts.
    evidence:
    - source_id: isu-black-post
      relation: supports
      locator: How to Hull Walnuts
  - id: wash
    kind: recommendation
    statement: Wash hulled nuts thoroughly in a bucket or tub to remove hull residues.
    applicability:
      conditions: Iowa State home-scale black-walnut handling; identified sound mature Juglans nigra nuts.
    evidence:
    - source_id: isu-black-post
      relation: supports
      locator: How to Hull Walnuts
  - id: dry
    kind: recommendation
    statement: Air-dry washed in-shell nuts for two to three weeks in a cool, dry, ventilated place.
    applicability:
      conditions: Iowa State home-scale black-walnut handling; identified sound mature Juglans nigra nuts.
    evidence:
    - source_id: isu-black-post
      relation: supports
      locator: Drying Walnuts
    quantity:
      property: source_drying_interval
      unit: week
      min: 2
      max: 3
      basis: Iowa home method after washing; not a measured moisture endpoint.
  - id: layer
    kind: recommendation
    statement: On a wire screen, keep drying layers no more than three nuts deep.
    applicability:
      conditions: Iowa State home-scale black-walnut handling; identified sound mature Juglans nigra nuts.
    evidence:
    - source_id: isu-black-post
      relation: supports
      locator: Drying Walnuts
    quantity:
      property: maximum_drying_layer_depth
      unit: nut
      value: 3
      basis: In-shell black walnuts on a drying screen.
  - id: crack
    kind: recommendation
    statement: Crack dried shells with a suitable nutcracker and extract kernels with a pick or pliers.
    applicability:
      conditions: Iowa State home-scale black-walnut handling; identified sound mature Juglans nigra nuts.
    evidence:
    - source_id: isu-black-post
      relation: supports
      locator: Cracking Walnuts
  - id: freeze
    kind: recommendation
    statement: Bag the extracted kernels and store them in the freezer.
    applicability:
      conditions: Iowa State home-scale black-walnut handling; identified sound mature Juglans nigra nuts.
    evidence:
    - source_id: isu-black-post
      relation: supports
      locator: Storing Walnuts
  relations:
  - predicate: applies_to
    target: /crops/black-walnut.md
---

# Process a small black-walnut harvest

## Prepare

Start with identified [black walnuts](../crops/black-walnut.md) from the [collection route](collect-ripe-black-walnuts.md). Prepare a clean work surface, washing vessel, screened drying space, suitable cracking tool and freezer capacity. Protect eyes and keep hands clear of hammer blows; use tools according to their instructions. This is not a route for moldy or contaminated nuts, nor a microbial decontamination process.

## Process

<a id="sample"></a>
Crack a few nuts to check kernel filling before processing a large batch.[^isu-black-post]

<a id="hull"></a>
Remove hulls promptly, using a hammer for small batches; wear rubber gloves against staining.[^isu-black-post]

<a id="wash"></a>
Wash hulled nuts thoroughly in a bucket or tub to remove hull residues.[^isu-black-post]

<a id="dry"></a>
Air-dry washed in-shell nuts for two to three weeks in a cool, dry, ventilated place.[^isu-black-post]

<a id="layer"></a>
On a wire screen, keep drying layers no more than three nuts deep.[^isu-black-post]

<a id="crack"></a>
Crack dried shells with a suitable nutcracker and extract kernels with a pick or pliers.[^isu-black-post]

<a id="freeze"></a>
Bag the extracted kernels and store them in the freezer.[^isu-black-post]

## Review before packaging

Editorial checks: keep lots labeled with cultivar and collection/drying dates. Protect the drying area from animals, dirt and rain. The published interval supplies a planning range, not proof that every climate or batch will reach adequate dryness. If kernels remain damp or conditions were humid, hold the batch and obtain local food-preservation guidance before packaging; do not substitute an English-walnut heated-drying setting. Inspect extracted kernels for shell fragments.

This route omits pre-cracking soaking and chemical washing. No freezer temperature, finite quality life or pathogen-kill step was established by the adopted source. Record the storage date and obtain food-preservation guidance for those decisions; freezing is not a method for repairing a suspect batch. [Source scope](../sources/black-walnut-postharvest-research.md).


[^isu-black-post]: [Eldon Everhart — How to Harvest, Crack, and Store Black Walnuts; Iowa State University, reviewed November 2024](https://yardandgarden.extension.iastate.edu/how-to/how-harvest-crack-and-store-black-walnuts).
