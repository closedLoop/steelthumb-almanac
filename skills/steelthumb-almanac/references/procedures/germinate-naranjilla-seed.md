---
type: Procedure
title: Germinate naranjilla seed in protected containers
description: Supplier-specific sowing with explicit conflicts and an early-seedling endpoint.
status: draft
sources:
- id: entresemillas-lulo-product
  title: EntreSemillas — Lulo - Semillas (Solanum quitoense), product sowing instructions; date unspecified
  resource: https://entresemillas.com/hortalizas/579-lulo-sobre-8-semillas.html
- id: umn-seedling
  title: Michelle Grabowski — How to prevent seedling damping off, University of Minnesota Extension,
    reviewed 2024
  resource: https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/yard-and-garden-problems/how-to-prevent-seedling-damping-off
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: surface
    kind: recommendation
    statement: The EntreSemillas product page directs lightly pressing lulo seed into the substrate surface
      rather than burying it deeply.
    applicability:
      conditions: Supplier product-page instructions for seed labeled Solanum quitoense; no named cultivar
        or batch trial established.
    evidence:
    - source_id: entresemillas-lulo-product
      relation: supports
      locator: Cómo sembrar semillas de Lulo, sowing paragraph
  - id: temperature
    kind: recommendation
    statement: The product page specifies a germination temperature of 20–25 °C.
    applicability:
      conditions: Supplier product-page instructions for seed labeled Solanum quitoense; no named cultivar
        or batch trial established.
    evidence:
    - source_id: entresemillas-lulo-product
      relation: supports
      locator: Cómo sembrar semillas de Lulo, temperature paragraph
    quantity:
      property: supplier_germination_temperature
      unit: °C
      min: 20
      max: 25
      basis: Product-page range; air versus medium measurement is not specified.
  - id: moisture
    kind: recommendation
    statement: The product page calls for even watering after sowing and lightly moist conditions without
      waterlogging.
    applicability:
      conditions: Supplier product-page instructions for seed labeled Solanum quitoense; no named cultivar
        or batch trial established.
    evidence:
    - source_id: entresemillas-lulo-product
      relation: supports
      locator: Cómo sembrar semillas de Lulo, watering paragraph
  - id: leaves
    kind: recommendation
    statement: The product page uses the development of some true leaves as the cue for moving seedlings
      to individual pots if needed.
    applicability:
      conditions: Supplier product-page instructions for seed labeled Solanum quitoense; no named cultivar
        or batch trial established.
    evidence:
    - source_id: entresemillas-lulo-product
      relation: supports
      locator: Cómo sembrar semillas de Lulo, final paragraph
  - id: hygiene
    kind: recommendation
    statement: Minnesota Extension recommends new potting mix, clean tools and containers with drainage
      for seedling disease prevention.
    applicability:
      conditions: General vegetable/flower seedling guidance, editorially adapted to lulo; not a lulo-specific
        trial.
    evidence:
    - source_id: umn-seedling
      relation: supports
      locator: Preventing and managing the disease
  - id: collapse
    kind: descriptive
    statement: Minnesota Extension describes water-soaked, thinning seedling stems among damping-off symptoms.
    applicability:
      conditions: General seedling symptom description, not a diagnosis of an individual lulo seedling.
    evidence:
    - source_id: umn-seedling
      relation: supports
      locator: Identifying damping off symptoms
  relations:
  - predicate: applies_to
    target: /crops/naranjilla.md
---

# Germinate naranjilla seed in protected containers

Use for seed labeled Solanum quitoense, with its packet and lot information retained. This [crop](../crops/naranjilla.md) task follows the EntreSemillas product page, not an average of its differing publications. Confirm any newer lot-specific directions before sowing. It ends at emergence and the first true-leaf assessment; potting on, hardening and field planting are separate unfinished tasks.

## Prepare and sow

<a id="hygiene"></a>
Minnesota Extension recommends new potting mix, clean tools and containers with drainage for seedling disease prevention.[^umn-seedling]

Use new clean containers and fresh seed-starting mix with drainage; follow the mix instructions for moistening. Applying the general hygiene guidance to lulo is an editorial adaptation. Label the seed lot and date. Using separate cells to track individual seeds is an optional editorial layout, not a proven optimum count or container dimension.

<a id="surface"></a>
The EntreSemillas product page directs lightly pressing lulo seed into the substrate surface rather than burying it deeply.[^entresemillas-lulo-product]

<a id="temperature"></a>
The product page specifies a germination temperature of 20–25 °C.[^entresemillas-lulo-product]

<a id="moisture"></a>
The product page calls for even watering after sowing and lightly moist conditions without waterlogging.[^entresemillas-lulo-product]

Place the sowing in a protected, indirectly lit position. Check conditions where the seed is held and record the thermometer location; the supplier does not identify the measured temperature medium. A heating device's dial alone does not verify the seed's conditions. Check moisture and drainage during germination and water gently enough to avoid displacing seed. These measurement and handling checks are editorial implementation. No optional humidity cover is required for this version of the task.

## Observe and hand off

<a id="leaves"></a>
The product page uses the development of some true leaves as the cue for moving seedlings to individual pots if needed.[^entresemillas-lulo-product]

Record emergence separately from subsequent survival. Arrange adequate seedling light and obtain a potting-on plan before roots crowd the starting container. The source does not establish a lulo light intensity, nursery nutrient program or final pot size; do not infer those from germination temperature or field spacing.

<a id="collapse"></a>
Minnesota Extension describes water-soaked, thinning seedling stems among damping-off symptoms.[^umn-seedling]

For no emergence, review packet identity, seed age, depth, temperature and moisture before declaring the lot dead. For emerged plants that collapse, inspect the stem base, drainage and surrounding seedlings; color or collapse alone does not identify the causal organism. Keep suspect trays separate and seek plant-health advice. Do not prescribe a fungicide from this symptom description. Continue recording unaffected seedlings rather than calling emergence a completed nursery success.

The task succeeds when emergence and early seedling condition have been assessed and surviving seedlings can enter a separately planned nursery stage. It does not promise a germination percentage or deadline. The supplier gives substantially different emergence intervals and sowing instructions in its two pages; see the [source comparison](../sources/naranjilla-seed-research.md). No field yield or food-use result follows from successful germination.


[^entresemillas-lulo-product]: [EntreSemillas — Lulo - Semillas (Solanum quitoense), product sowing instructions; date unspecified](https://entresemillas.com/hortalizas/579-lulo-sobre-8-semillas.html).
[^umn-seedling]: [Michelle Grabowski — How to prevent seedling damping off, University of Minnesota Extension, reviewed 2024](https://extension.umn.edu/garden-and-home/yard-and-garden/gardening-in-minnesota/yard-and-garden-problems/how-to-prevent-seedling-damping-off).

Next task: [pot on seedlings and plan acclimation](pot-on-naranjilla-seedlings.md), using a disclosed general handling adaptation. Final field planting remains separate.
