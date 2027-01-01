---
type: Procedure
title: Harvest and field-pack acerola
description: Gentle picking and shallow field packing for cultivated acerola; cooling guidance is separate
  from unresolved storage and food-processing endpoints.
status: draft
tags:
- procedure
- harvest
- postharvest
- acerola
sources:
- id: morton-acerola
  title: Julia F. Morton — Barbados Cherry, Fruits of Warm Climates (1987), pp. 204–207
  resource: https://hort.purdue.edu/newcrop/morton/barbados_cherry.html
- id: ctahr-fn36
  title: Ken Love, Nancy Chen, and Robert Paull — Quick Harvest and Postharvest Tips for Better Quality and
    Longer Postharvest Life, UH-CTAHR F_N-36, July 2014
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/acerola.md
  claims:
  - id: hawaii-picking-stage
    kind: recommendation
    statement: Pick gently when acerola is almost fully red.
    applicability:
      conditions: UH-CTAHR Hawaii harvest guidance (2014), cultivated Malpighia emarginata; no cultivar-specific
        storage validation.
    evidence:
    - source_id: ctahr-fn36
      relation: supports
      locator: Printed p. 1, Acerola paragraph, opening sentences
  - id: hawaii-pack-depth
    kind: recommendation
    statement: Pack clamshells at most two fruit layers deep.
    applicability:
      conditions: UH-CTAHR Hawaii harvest guidance (2014), cultivated Malpighia emarginata; no cultivar-specific
        storage validation.
    evidence:
    - source_id: ctahr-fn36
      relation: supports
      locator: Printed p. 1, Acerola paragraph, packing sentences
    quantity:
      property: maximum_clamshell_pack_layers
      unit: count
      value: 2
  - id: hawaii-immediate-cooling
    kind: recommendation
    statement: Put packed clamshells in a pre-chilled field cooler immediately.
    applicability:
      conditions: UH-CTAHR Hawaii harvest guidance (2014), cultivated Malpighia emarginata; no cultivar-specific
        storage validation.
    evidence:
    - source_id: ctahr-fn36
      relation: supports
      locator: Printed p. 1, Acerola paragraph, cooling sentences
  - id: morton-picker-protection
    kind: recommendation
    statement: Use gloves and long sleeves against irritating leaf and petiole hairs.
    applicability:
      conditions: Morton (1987), cultivated Barbados cherry under historical nomenclature; household harvest,
        not a validated preservation process.
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Harmful Effects, second paragraph
  - id: morton-processing-stage
    kind: recommendation
    statement: For processing, pick as fruit turns from yellow to red.
    applicability:
      conditions: Morton (1987), cultivated Barbados cherry under historical nomenclature; household harvest,
        not a validated preservation process.
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Harvesting, first paragraph
  - id: morton-shaded-morning
    kind: recommendation
    statement: Pick in the cool morning; keep picked fruit shaded.
    applicability:
      conditions: Morton (1987), cultivated Barbados cherry under historical nomenclature; household harvest,
        not a validated preservation process.
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Harvesting, second paragraph
  - id: morton-field-transfer
    kind: recommendation
    statement: Transfer harvested fruit out of the field within three hours.
    applicability:
      conditions: Morton (1987), cultivated Barbados cherry under historical nomenclature; household harvest,
        not a validated preservation process.
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Harvesting, second paragraph; field transfer, not cooling deadline
    quantity:
      property: maximum_harvest_to_field_transfer_time
      unit: h
      value: 3
  - id: morton-no-water-transport
    kind: recommendation
    statement: Avoid transporting fruit in water tanks because color and ascorbic acid are lost.
    applicability:
      conditions: Morton (1987), cultivated Barbados cherry under historical nomenclature; household harvest,
        not a validated preservation process.
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Keeping Quality, first paragraph
  - id: morton-remove-stones
    kind: recommendation
    statement: Separate stones when eating fruit, or strain cooked pulp.
    applicability:
      conditions: Morton (1987), cultivated Barbados cherry under historical nomenclature; household harvest,
        not a validated preservation process.
    evidence:
    - source_id: morton-acerola
      relation: supports
      locator: Food Uses, first paragraph
---

# Harvest and field-pack acerola

For a known cultivated [acerola](../crops/acerola.md) (*Malpighia emarginata*), using Hawaii field-packing guidance with explicitly attributed handling advice from Morton. Finish with packed fruit in the field cooler; storage, washing, cooking and preservation need separate instructions. See [evidence and limits](../sources/acerola-harvest-research.md).

## Before picking

Have gloves, long sleeves, shallow clamshells, shade and a pre-chilled cooler ready. Arrange prompt onward handling before starting. Do not use this page to identify wild fruit.

## Pick and pack

<a id="ripeness-split-pick"></a>
<a id="hawaii-picking-stage"></a>
1. **Hawaii picking cue:** almost fully red; handle gently.[^ctahr-fn36]
<a id="morton-processing-stage"></a>
   **Morton’s processing alternative:** yellow changing to red. This is a separate purpose, not a vitamin-C target or a processing recipe.[^morton-acerola]

<a id="gloved-morning-pick"></a>
<a id="morton-picker-protection"></a>
2. Wear gloves and long sleeves.[^morton-acerola]
<a id="morton-shaded-morning"></a>
   Pick in the cool morning and shade the picked fruit.[^morton-acerola]

<a id="thin-skin-packing"></a>
<a id="hawaii-pack-depth"></a>
3. Keep clamshells to **two layers maximum**.[^ctahr-fn36]
<a id="hawaii-immediate-cooling"></a>
   Place them straight into the pre-chilled field cooler.[^ctahr-fn36]

<a id="morton-field-transfer"></a>
4. Morton’s **three-hour maximum concerns field transfer**, not permission to delay cooling.[^morton-acerola]
<a id="morton-no-water-transport"></a>
   Avoid water-tank transport. This is not a ban on washing before eating.[^morton-acerola]

## Check the pack and continue

Editorial follow-up: inspect bottom fruit for compression. If bruising appears, check layer count and handling before the next pack; compare subsequent bottom fruit. These observations do not establish edibility or diagnose microbial spoilage. Record picking stage, packing time and actual cooler conditions when investigating losses.

The Hawaii page gives no cooler setpoint or measured fruit-temperature endpoint. Obtain a cultivar- and use-specific handling plan from a local postharvest adviser before promising storage duration or commercial shipment. Its reported quality-life extension does not establish a food-safety deadline. Preservation and juice holding remain unresolved here.

<a id="seed-removal-warning"></a>
<a id="morton-remove-stones"></a>
For subsequent preparation, Morton separates stones during eating or strains cooked pulp.[^morton-acerola] This is not a complete cooking or preservation procedure.

[^ctahr-fn36]: [Love, Chen and Paull, UH-CTAHR F_N-36 (July 2014), p. 1, Acerola](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf).
[^morton-acerola]: [Morton, Barbados Cherry (1987), Harvesting, Keeping Quality, Food Uses and Harmful Effects](https://hort.purdue.edu/newcrop/morton/barbados_cherry.html).
