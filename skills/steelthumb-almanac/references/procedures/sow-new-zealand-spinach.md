---
type: Procedure
title: Sow New Zealand spinach
description: Choose a complete direct-sowing layout and record emergence.
status: draft
sources:
- id: usu-nz
  title: Jill Samuelson and Dan Drost — New Zealand Spinach in the Garden; USU Extension (April 2020)
  resource: https://extension.usu.edu/yardandgarden/research/new-zealand-spinach-in-the-garden
- id: seedcollection-nz
  title: The Seed Collection — How to Grow Warrigal Greens, Guide 2343
  resource: https://www.theseedcollection.com.au/growguide/warrigal-greens
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: soak
    kind: recommendation
    statement: USU recommends soaking seed in water for 24 hours before sowing to hasten emergence.
    applicability:
      conditions: Utah seed-starting guidance; not a universal prerequisite.
    evidence:
    - source_id: usu-nz
      relation: supports
      locator: Plants
    quantity:
      property: seed_soak_duration
      unit: h
      value: 24
      basis: Pre-sowing water soak.
  - id: utah-sow
    kind: recommendation
    statement: After frost danger, sow ½ inch deep, 2 inches apart in rows 3 feet apart; keep moist and
      thin to 12 inches when seedlings stand 1–2 inches tall.
    applicability:
      conditions: USU Utah ground route.
    evidence:
    - source_id: usu-nz
      relation: supports
      locator: Plants; Planting and Spacing
    quantity:
      property: sowing_depth
      unit: in
      value: 0.5
      basis: Seed burial depth; other stage-specific dimensions retained in statement.
  - id: supplier-sow
    kind: recommendation
    statement: The Seed Collection directs sowing 10 mm deep at 50 × 50 cm spacing after frost danger,
      without required pretreatment.
    applicability:
      conditions: Australian supplier alternative; not combined with Utah spacing.
    evidence:
    - source_id: seedcollection-nz
      relation: supports
      locator: How to Sow; Sow Direct; frost caution
    quantity:
      property: sowing_depth
      unit: mm
      value: 10
      basis: Supplier direct-sowing depth.
  relations:
  - predicate: applies_to
    target: /crops/new-zealand-spinach.md
---

# Sow New Zealand spinach

## Prepare

Have labeled seed, water and a fine prepared bed at the [selected site](care-for-new-zealand-spinach.md#site). Resolve soil fertility using the [soil-test branch](care-for-new-zealand-spinach.md#fertility). Choose one ground route below. Record the source, seed lot, sowing date and local frost boundary; do not mix the two density settings.

<a id="soak"></a>
USU recommends soaking seed in water for 24 hours before sowing to hasten emergence.[^usu-nz]

<a id="utah-sow"></a>
After frost danger, sow ½ inch deep, 2 inches apart in rows 3 feet apart; keep moist and thin to 12 inches when seedlings stand 1–2 inches tall.[^usu-nz]

<a id="supplier-sow"></a>
The Seed Collection directs sowing 10 mm deep at 50 × 50 cm spacing after frost danger, without required pretreatment.[^seedcollection-nz]

## Follow up

Inspect emerging seedlings and thin the Utah route at its stated stage. Record gaps and seedbed wetness before deciding whether to resow. Seed treatment differs between sources; the supplier’s omission of a required soak does not demonstrate that soaking cannot help. Germination comparisons across sources need matched seed lots and temperature before a faster method can be claimed.

For stalled emergence, check moisture, planting depth, temperature and seed condition against the actual packet, then seek supplier advice if the lot remains unresponsive. No guaranteed germination day is adopted. Transplant propagation, cutting methods, final pot spacing and a controlled nursery climate are separate unfinished decisions. Continue with [care](care-for-new-zealand-spinach.md) and [harvest](harvest-new-zealand-spinach.md). [Crop card](../crops/new-zealand-spinach.md).


[^usu-nz]: [Jill Samuelson and Dan Drost — New Zealand Spinach in the Garden; USU Extension (April 2020)](https://extension.usu.edu/yardandgarden/research/new-zealand-spinach-in-the-garden).
[^seedcollection-nz]: [The Seed Collection — How to Grow Warrigal Greens, Guide 2343](https://www.theseedcollection.com.au/growguide/warrigal-greens).
