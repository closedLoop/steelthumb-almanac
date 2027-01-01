---
type: Procedure
title: Harvest wine caps from Jiangsu seasonal beds
description: Veil-stage harvest, supported hand detachment and fresh-product refrigeration without an
  invented shelf life.
status: draft
sources:
- id: jiangsu-winecap-2024
  title: Jiangsu Administration for Market Regulation — DB32/T 4950–2024, 大球盖菇栽培技术规程
  resource: https://dbba.sacinfo.org.cn/portal/download/618d77e4b8b118c73e5d814c1e28d401b291bd00deb00afaec14313a4387aaf1
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: Harvest before the veil ruptures.
    applicability:
      conditions: Jiangsu DB32/T 4950–2024 seasonal wine-cap beds; positively identified cultivated fruitbodies,
        not wild-mushroom identification or Johnny’s containers.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 6.1.1, printed p. 4
  - id: detach
    kind: recommendation
    statement: Grip the stem base, twist gently to loosen, hold the surrounding substrate down, then lift
      without damaging nearby pins.
    applicability:
      conditions: Jiangsu DB32/T 4950–2024 seasonal wine-cap beds; positively identified cultivated fruitbodies,
        not wild-mushroom identification or Johnny’s containers.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 6.1.2, printed p. 4
  - id: sort-cool
    kind: recommendation
    statement: Reject malformed or pest/disease-affected mushrooms; promptly refrigerate selected fresh
      mushrooms at 1–4°C.
    applicability:
      conditions: Jiangsu DB32/T 4950–2024 seasonal wine-cap beds; positively identified cultivated fruitbodies,
        not wild-mushroom identification or Johnny’s containers.
    evidence:
    - source_id: jiangsu-winecap-2024
      relation: supports
      locator: 6.3(a), printed p. 4
    quantity:
      property: fresh_mushroom_refrigeration_temperature
      min: 1
      max: 4
      unit: °C
      basis: Postharvest fresh-product quality handling in this standard; not a validated safe storage
        duration or a cooked-dish setting.
  relations:
  - predicate: applies_to
    target: /crops/wine-cap.md
---

# Harvest wine caps from Jiangsu seasonal beds

Start with an established, fruiting [wine-cap](../crops/wine-cap.md) bed managed under the [Jiangsu branch](../guides/wine-cap-jiangsu-fruiting.md). Keep the stock/bed record and harvest date. Resolve mushroom identity first: use the separate [identification referral](harvest-wine-cap.md#identity-check) for uncertain specimens, rather than using harvest maturity as an identification key.

Prepare a clean collection container and a working refrigerator with a means of checking its temperature. This is a fresh-harvest task; it does not supply a complete commercial grading, packing or transport plan.

## Select and remove

<a id="stage"></a>
Harvest before the veil ruptures.[^jiangsu-winecap-2024]

This is a visible developmental cue. Do not substitute elapsed days for inspecting the actual mushroom. If the veil cannot be confidently recognized, obtain a demonstration before harvesting for this grade.

<a id="detach"></a>
Grip the stem base, twist gently to loosen, hold the surrounding substrate down, then lift without damaging nearby pins.[^jiangsu-winecap-2024]

If the substrate lifts with the base or nearby pins are being pulled, stop rather than increasing force. Check your grip and access to the surrounding material; seek a practical demonstration if removal remains difficult. This is an editorial precaution, not a tested repair for damaged pins. Keep damage observations separate from later yield claims.

## Sort and cool

<a id="sort-cool"></a>
Reject malformed or pest/disease-affected mushrooms; promptly refrigerate selected fresh mushrooms at 1–4°C.[^jiangsu-winecap-2024]

Visual sorting is a product-quality step, not proof of food safety. Retain only authenticated food mushrooms; chilling does not resolve uncertain identity. The passage gives no allowable holding time, package specification or validated storage lifespan. Obtain applicable food-handling guidance before extending storage or selling the crop.

The existing [cooking requirement](harvest-wine-cap.md#cook) is separately sourced supplier advice; neither it nor this refrigeration target supplies a calibrated cooking recipe. Do not infer raw use, preservation or a safe leftover interval.

Record actual harvest stage, condition and cooling history. When the flush has finished, use the separate [between-flush task](reset-wine-cap-jiangsu.md), keeping the bed lot identifiable. [Source review](../sources/wine-cap-jiangsu-research.md).

[^jiangsu-winecap-2024]: [Jiangsu Administration for Market Regulation — DB32/T 4950–2024, 大球盖菇栽培技术规程](https://dbba.sacinfo.org.cn/portal/download/618d77e4b8b118c73e5d814c1e28d401b291bd00deb00afaec14313a4387aaf1).
