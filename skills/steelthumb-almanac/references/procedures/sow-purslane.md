---
type: Procedure
title: Sow cultivated edible purslane
description: Purpose-specific supplier sowing routes and an explicit atoll surface-sowing alternative.
status: draft
sources:
- id: johnny-purslane
  title: 'Johnny’s — Purslane: Key Growing Information'
  resource: https://www.johnnyseeds.com/growers-library/vegetables/greens/purslane-key-growing-information.html
- id: atoll-purslane
  title: 'Lyons, Dean and Kiata — Nutritious Leafy Vegetables for Atolls, Factsheet 12: Purslane'
  resource: https://piras.lrd.spc.int/sites/default/files/2021-01/Factsheet12_PURSLANE.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: season
    kind: recommendation
    statement: Plant after the last frost under Johnny’s guidance; the crop is sensitive to hard frost.
    applicability:
      conditions: Johnny’s cultivated edible purslane instructions; labeled seed, ground production.
    evidence:
    - source_id: johnny-purslane
      relation: supports
      locator: Culture
  - id: direct
    kind: recommendation
    statement: For full-size direct-sown plants, sow about ½ inch apart and ¼ inch deep; thin to 4–6 inches.
    applicability:
      conditions: Johnny’s cultivated edible purslane instructions; labeled seed, ground production.
    evidence:
    - source_id: johnny-purslane
      relation: supports
      locator: Direct seeding
    quantity:
      property: sowing_depth
      unit: in
      value: 0.25
      basis: Full-size direct-sown branch; not the transplant or baby-leaf depth.
  - id: baby
    kind: recommendation
    statement: For baby leaves, sow 1–2 seeds per inch in rows at least 2 inches apart.
    applicability:
      conditions: Johnny’s cultivated edible purslane instructions; labeled seed, ground production.
    evidence:
    - source_id: johnny-purslane
      relation: supports
      locator: Direct seeding
    quantity:
      property: linear_seed_density
      unit: seed/in
      min: 1
      max: 2
      basis: Baby-leaf row density, not mass per tray or microgreen spacing.
  - id: transplant
    kind: recommendation
    statement: For transplants, sow 3–4 seeds per 1-inch cell, cover ⅛ inch, thin to two plants, then
      transplant after frost about 8 inches apart without damaging roots.
    applicability:
      conditions: Johnny’s cultivated edible purslane instructions; labeled seed, ground production.
    evidence:
    - source_id: johnny-purslane
      relation: supports
      locator: Transplanting
    quantity:
      property: transplant_spacing
      unit: in
      value: 8
      basis: Supplier transplant branch; do not merge with direct-seed final spacing.
  - id: atoll-surface
    kind: recommendation
    statement: The atoll factsheet directs hand sowing on the soil surface rather than burial.
    applicability:
      conditions: Atoll factsheet guidance for Portulaca oleracea in Kiribati/Tuvalu context.
    evidence:
    - source_id: atoll-purslane
      relation: supports
      locator: Propagation methods, PDF page 2
  relations:
  - predicate: applies_to
    target: /crops/purslane.md
---

# Sow cultivated edible purslane

Retain the edible-crop seed label, lot and sowing date. Select full-size leaves/stems, baby leaf or transplants before measuring spacing. Have a prepared growing area, water and the actual packet instructions. Nutrient and container choices need their own evidence; this task does not size a hydroponic installation.

<a id="season"></a>
Plant after the last frost under Johnny’s guidance; the crop is sensitive to hard frost.[^johnny-purslane]

<a id="direct"></a>
For full-size direct-sown plants, sow about ½ inch apart and ¼ inch deep; thin to 4–6 inches.[^johnny-purslane]

<a id="baby"></a>
For baby leaves, sow 1–2 seeds per inch in rows at least 2 inches apart.[^johnny-purslane]

<a id="transplant"></a>
For transplants, sow 3–4 seeds per 1-inch cell, cover ⅛ inch, thin to two plants, then transplant after frost about 8 inches apart without damaging roots.[^johnny-purslane]

<a id="atoll-surface"></a>
The atoll factsheet directs hand sowing on the soil surface rather than burial.[^atoll-purslane]

The atoll surface-sowing method and Johnny’s buried direct-sown method differ. Use the instructions for the actual material and production context; neither their average nor a universal darkness requirement is justified. The baby-leaf passage does not state sowing depth. Resolve that input with the packet before treating it as a complete baby-leaf route.

Editorial follow-up: record emergence separately from seedlings that emerged then died. For failed emergence, check actual sowing depth, seed label, recent moisture and temperature before changing one supported input. No numeric germination-temperature optimum is inferred from weed emergence observations. [Care](care-for-purslane.md) owns water and spread checks; [crop](../crops/purslane.md) records broader gaps.


[^johnny-purslane]: [Johnny’s — Purslane: Key Growing Information](https://www.johnnyseeds.com/growers-library/vegetables/greens/purslane-key-growing-information.html).
[^atoll-purslane]: [Lyons, Dean and Kiata — Nutritious Leafy Vegetables for Atolls, Factsheet 12: Purslane](https://piras.lrd.spc.int/sites/default/files/2021-01/Factsheet12_PURSLANE.pdf).
