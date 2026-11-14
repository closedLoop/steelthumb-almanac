---
type: Cultivar
title: Pigeon pea BSR 1
description: TNAU perennial kitchen-garden selection; cultivar and seasonal applicability remain explicit.
status: draft
sources:
- id: tnau-redgram
  title: 'Tamil Nadu Agricultural University — Crop Production: Pulses: Redgram, undated'
  resource: https://agritech.tnau.ac.in/agriculture/CropProduction/Pulses/pulses_redgram.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: scope
    kind: descriptive
    statement: TNAU presents BSR 1 as a perennial redgram selection for kitchen gardens, backyards and
      other boundary plantings.
    applicability:
      conditions: BSR 1 in Tamil Nadu guidance; not every pigeon pea cultivar.
    evidence:
    - source_id: tnau-redgram
      relation: supports
      locator: PERENNIAL REDGRAM, Variety and Economic uses
  - id: food
    kind: descriptive
    statement: TNAU describes tender BSR 1 beans for cooked curry and mature beans for dhal.
    applicability:
      conditions: Named variety and two seed stages; no cooking duration.
    evidence:
    - source_id: tnau-redgram
      relation: supports
      locator: PERENNIAL REDGRAM, Economic uses
  - id: flowering
    kind: descriptive
    statement: TNAU places BSR 1 flowering at about five months from sowing.
    applicability:
      conditions: Source regional observation/guidance, not global harvest maturity.
    evidence:
    - source_id: tnau-redgram
      relation: supports
      locator: PERENNIAL REDGRAM, Flowering
    quantity:
      property: sowing_to_flowering
      unit: month
      value: 5
      basis: Flowering only, not green-pod or dry-grain harvest.
  relations:
  - predicate: cultivar_of
    target: /crops/pigeon-pea.md
---

# Pigeon pea BSR 1

<a id="scope"></a>
TNAU presents BSR 1 as a perennial redgram selection for kitchen gardens, backyards and other boundary plantings.[^tnau-redgram]

<a id="food"></a>
TNAU describes tender BSR 1 beans for cooked curry and mature beans for dhal.[^tnau-redgram]

<a id="flowering"></a>
TNAU places BSR 1 flowering at about five months from sowing.[^tnau-redgram]

This selection belongs to the [pigeon-pea crop](../crops/pigeon-pea.md). Obtain authentic labeled seed and current local advice; publication of a variety name does not establish availability. The [BSR 1 growing procedure](../procedures/grow-pigeon-pea-bsr-1.md) keeps its garden pit layout distinct from the page's bund and field layouts.

The source describes regrowth after branch pruning following the first harvest, but does not give a cutting height or retained-bud criterion. A repeat-harvest pruning prescription and guaranteed second flush are therefore not supplied. Local perennial survival, photoperiod response, cool-season flowering and pot culture require additional evidence. [Care](../procedures/care-for-pigeon-pea.md) · [Green harvest](../procedures/harvest-green-pigeon-peas.md) · [Dry harvest](../procedures/harvest-dry-pigeon-peas.md) · [Sources](../sources/pigeon-pea-research.md).


[^tnau-redgram]: [Tamil Nadu Agricultural University — Crop Production: Pulses: Redgram, undated](https://agritech.tnau.ac.in/agriculture/CropProduction/Pulses/pulses_redgram.html).
