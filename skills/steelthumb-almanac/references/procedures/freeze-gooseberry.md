---
type: Procedure
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: recommendation
    statement: For later pie use, select fully ripe gooseberries; for jelly making, select berries that
      are slightly under-ripe.
    applicability:
      conditions: NCHFP home-food preservation guidance for identified cultivated Ribes gooseberry fruit;
        unsweetened whole-fruit pack, not Cape gooseberry or amla.
    evidence:
    - source_id: nchfp-gooseberries
      relation: supports
      locator: Preparation, first sentence
  - id: prepare
    kind: recommendation
    statement: Sort gooseberries, remove stems and blossom ends, and wash them before freezing.
    applicability:
      conditions: NCHFP home-food preservation guidance for identified cultivated Ribes gooseberry fruit;
        unsweetened whole-fruit pack, not Cape gooseberry or amla.
    evidence:
    - source_id: nchfp-gooseberries
      relation: supports
      locator: Preparation
  relations:
  - predicate: applies_to
    target: /crops/gooseberry.md
title: Freeze gooseberries without added sugar
description: Purpose-specific maturity and preparation, linked to a shared direct or tray freezing task.
status: draft
sources:
- id: nchfp-gooseberries
  title: NCHFP — Freezing Gooseberries
  resource: https://nchfp.uga.edu/how/freeze/fruits/freezing-gooseberries/
---

# Freeze gooseberries without added sugar

Use identified cultivated [gooseberry](../crops/gooseberry.md) fruit after [harvest](harvest-gooseberry.md). This route supports unsweetened whole-fruit freezing for later recipe use. It supplies no jelly-making, canning or shelf-stable preservation process.

## Choose maturity and prepare

<a id="maturity"></a>
For later pie use, select fully ripe gooseberries; for jelly making, select berries that are slightly under-ripe.[^nchfp-gooseberries]

<a id="prepare"></a>
Sort gooseberries, remove stems and blossom ends, and wash them before freezing.[^nchfp-gooseberries]

The crop-specific source favors dry packing for pies or preserves and permits either direct packing or freezing on a tray before packaging.[^nchfp-gooseberries] Choose the intended later recipe now; its quantities and processing requirements still need to be followed when the fruit is used.

## Complete the shared task

Follow [packing, freezing and refrigerator thawing](pack-freeze-prepared-berries.md). That procedure owns the appropriate containers, separate direct/tray headspace rules, sealing, labels, temperature and capacity checks. Have those supplies and freezer space ready before preparing the berries.

Label the fruit and intended use so the maturity choice is retained. If berries show uncertain decay or fungal growth, use the [harvest handling guidance](harvest-gooseberry.md#prepare) and seek food-preservation advice before packing. Do not infer that a frozen batch is sterilized or has a guaranteed storage duration. At use, record quality separately from the handling method; no actual household outcome is supplied here.

[Source inspection and limits](../sources/berry-freezing-research.md).

[^nchfp-gooseberries]: [NCHFP — Freezing Gooseberries](https://nchfp.uga.edu/how/freeze/fruits/freezing-gooseberries/).
