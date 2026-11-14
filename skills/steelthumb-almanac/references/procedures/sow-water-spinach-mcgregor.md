---
type: Procedure
title: Direct-sow McGregor’s water spinach
description: Named product depth, sowing interval and thinning for a warm, moist soil bed.
status: draft
sources:
- id: mcgregor-water-spinach
  title: McGregor’s — Water Spinach, product M2071, planting instructions and specifications; date unspecified
  resource: https://www.mcgregors.co.nz/product/spinach-water-spinach-m2071
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: site
    kind: recommendation
    statement: Choose well-drained soil in full sun or partial shade.
    applicability:
      conditions: McGregor’s Water Spinach M2071 New Zealand supplier instructions, direct-sown soil-bed
        branch. Not a named cultivar trial, nursery tray depth or reservoir protocol.
    evidence:
    - source_id: mcgregor-water-spinach
      relation: supports
      locator: Planting Instruction, How To Sow
  - id: depth
    kind: recommendation
    statement: Cover directly sown seed with 1 cm of soil.
    applicability:
      conditions: McGregor’s Water Spinach M2071 New Zealand supplier instructions, direct-sown soil-bed
        branch. Not a named cultivar trial, nursery tray depth or reservoir protocol.
    evidence:
    - source_id: mcgregor-water-spinach
      relation: supports
      locator: Planting Instruction, How To Sow; Specs & Warranty, Seed Planting Depth
    quantity:
      property: direct_sowing_depth
      unit: cm
      value: 1
      basis: Direct seedbed branch; tray instructions instead describe surface sprinkling.
  - id: seed-spacing
    kind: descriptive
    statement: The product specifications give 3 cm seed spacing.
    applicability:
      conditions: McGregor’s Water Spinach M2071 New Zealand supplier instructions, direct-sown soil-bed
        branch. Not a named cultivar trial, nursery tray depth or reservoir protocol.
    evidence:
    - source_id: mcgregor-water-spinach
      relation: supports
      locator: Specs & Warranty, Seed Spacing
    quantity:
      property: seed_spacing
      unit: cm
      value: 3
      basis: Sowing interval, not final plant spacing.
  - id: thin
    kind: recommendation
    statement: When seedlings are large enough, thin to 30–45 cm apart.
    applicability:
      conditions: McGregor’s Water Spinach M2071 New Zealand supplier instructions, direct-sown soil-bed
        branch. Not a named cultivar trial, nursery tray depth or reservoir protocol.
    evidence:
    - source_id: mcgregor-water-spinach
      relation: supports
      locator: Planting Instruction, How To Sow; Specs & Warranty, Plant Spacing
    quantity:
      property: final_plant_spacing
      unit: cm
      min: 30
      max: 45
      basis: Direct-sown thinning branch; supplier also permits transplanting, not detailed here.
  - id: moisture
    kind: recommendation
    statement: Keep the seedbed evenly moist through germination and maintain warm, consistently moist
      soil.
    applicability:
      conditions: McGregor’s Water Spinach M2071 New Zealand supplier instructions, direct-sown soil-bed
        branch. Not a named cultivar trial, nursery tray depth or reservoir protocol.
    evidence:
    - source_id: mcgregor-water-spinach
      relation: supports
      locator: Planting Instruction, Seedling Care; Hints & Tips
  - id: feeding
    kind: descriptive
    statement: The supplier calls for fertilizer two weeks after germination.
    applicability:
      conditions: McGregor’s Water Spinach M2071 New Zealand supplier instructions, direct-sown soil-bed
        branch. Not a named cultivar trial, nursery tray depth or reservoir protocol.
    evidence:
    - source_id: mcgregor-water-spinach
      relation: supports
      locator: Planting Instruction, Seedling Care
    quantity:
      property: first_fertilizer_timing
      unit: week
      value: 2
      basis: After germination; product, dose and subsequent frequency are not established by this instruction.
  relations:
  - predicate: applies_to
    target: ../crops/water-spinach.md
---

# Direct-sow McGregor’s water spinach

Confirm [water-spinach identity and local eligibility](../crops/water-spinach.md) before obtaining seed. Retain the M2071 packet and lot. Prepare a soil bed with reliable irrigation and arrange locally appropriate nutrient inputs. The source’s New Zealand seasonal labels do not set a sowing date for another hemisphere or climate.

<a id="site"></a>
Choose well-drained soil in full sun or partial shade.[^mcgregor-water-spinach]

<a id="depth"></a>
Cover directly sown seed with 1 cm of soil.[^mcgregor-water-spinach]

<a id="seed-spacing"></a>
The product specifications give 3 cm seed spacing.[^mcgregor-water-spinach]

<a id="thin"></a>
When seedlings are large enough, thin to 30–45 cm apart.[^mcgregor-water-spinach]

<a id="moisture"></a>
Keep the seedbed evenly moist through germination and maintain warm, consistently moist soil.[^mcgregor-water-spinach]

<a id="feeding"></a>
The supplier calls for fertilizer two weeks after germination.[^mcgregor-water-spinach]

## Apply the branch consistently

This procedure selects direct sowing. The supplier’s tray instruction uses surface-sprinkled seed, so the direct-bed cover depth is not automatically a tray prescription. Final thinning is separate from seed spacing. Separate row width, precise thinning stage and numeric soil-temperature threshold are not supplied; choose an accessible layout that preserves the final separation and record that layout as your adaptation.

For feeding, use the actual fertilizer label and soil/medium assessment to resolve product and dose. The supplier’s timing alone does not establish a rate. A marketing link to a fertilizer is not an inspected label. No container dimensions, optimal count, maturity guarantee or water-garden design is inferred from the page.

## Inspect and follow up

Editorial check: distinguish an unsprouted bed from missing or visibly damaged seedlings. Record soil moisture, cover depth, seed lot and conditions; inspect for slugs/snails or chewing insects before attributing losses to them. No pesticide treatment or germination guarantee is supplied here. For unexplained collapse, seek local plant-health diagnosis.

The [Nepal shoot-cutting procedure](harvest-water-spinach-shoots.md) supplies a physical harvest action; transferring that cutting height to this product is an editorial adaptation, not a trial of the combined route. [Sources](../sources/water-spinach-research.md).


[^mcgregor-water-spinach]: [McGregor’s — Water Spinach, product M2071, planting instructions and specifications; date unspecified](https://www.mcgregors.co.nz/product/spinach-water-spinach-m2071).
