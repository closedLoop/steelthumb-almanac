---
type: Cultivar
title: Terere Smart
description: Kenyan register identity with unresolved seed-lot, species and local
  cultivation inputs.
status: draft
sources:
- id: kephis-amaranth2025
  title: KEPHIS — National Crop Variety List, version 5-2-2025, section 48, pp. 221–222
  resource: https://www.kephis.go.ke/sites/default/files/2025-02/NATIONAL%20CROP%20VARIETY%20LIST-%202025%20EDITION.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: listed-identity
    kind: descriptive
    statement: KEPHIS pairs Katumani White (KAM 001) with release name Terere Smart,
      released in 2018.
    applicability:
      conditions: Kenyan variety-list record, 2025 edition; identity and attributed
        purpose only. Species below Amaranthus spp., present seed availability and
        cultivar-specific growing protocol unresolved.
    evidence:
    - source_id: kephis-amaranth2025
      relation: supports
      locator: Printed/PDF p. 222, section 48, row 4; variety name, release name and
        year columns
  - id: listed-purpose
    kind: descriptive
    statement: The entry describes both grain and vegetable use.
    applicability:
      conditions: Kenyan variety-list record, 2025 edition; identity and attributed
        purpose only. Species below Amaranthus spp., present seed availability and
        cultivar-specific growing protocol unresolved.
    evidence:
    - source_id: kephis-amaranth2025
      relation: supports
      locator: Printed/PDF p. 222, row 4, Special attributes
  relations:
  - predicate: cultivar_of
    target: /crops/leaf-amaranth.md
  - predicate: cultivar_of
    target: /crops/grain-amaranth.md
---

# Terere Smart

<a id="listed-identity"></a>
KEPHIS pairs Katumani White (KAM 001) with release name Terere Smart, released in 2018.[^kephis-amaranth2025]

<a id="listed-purpose"></a>
The entry describes both grain and vegetable use.[^kephis-amaranth2025]

Practical crop navigation: [leaf amaranth](../crops/leaf-amaranth.md) · [grain amaranth](../crops/grain-amaranth.md). These relationships organize food-purpose knowledge; they do not resolve the species or certify the identity of a seed lot.

## Before choosing seed

Match both names against the seed supplier’s label. Retain seed-lot identity and ask for species confirmation, local recommendations and present availability. A historical listing is not a current offer or seed-lot certificate. If names conflict, resolve them with the supplier or listed maintainer before attaching cultivar observations.

Use the [Kenyan selection guide](../guides/choose-kenyan-amaranth.md) to separate food purposes and missing inputs. Nearby crop procedures are separately scoped evidence, not automatically this cultivar’s tested recipe.

| Decision | Remaining evidence |
| --- | --- |
| Sowing | Cultivar-specific covering depth, seed-rate basis, row geometry and local season |
| Care | Site-specific nutrient and water plan; named-material response to repeated cutting |
| Harvest | Local readiness cue, edible-part handling and preparation |
| Failure | Record emergence, moisture and affected/unaffected plants; obtain local diagnosis before assuming cultivar weakness |
| Containers or controlled systems | Dimensions, environment and complete nutrient/water procedures unassessed |

Dual-purpose labeling does not establish how much leaf removal preserves grain yield. Keep the grain and leaf objectives explicit; a defoliation schedule needs a trial on identified material.

Read the [register source notes](../sources/kenyan-amaranth-variety-list.md) before interpreting maturity or yield figures. No harvest-date, yield, nutrition or disease-resistance promise is made here.

[^kephis-amaranth2025]: [KEPHIS — National Crop Variety List, version 5-2-2025, section 48, pp. 221–222](https://www.kephis.go.ke/sites/default/files/2025-02/NATIONAL%20CROP%20VARIETY%20LIST-%202025%20EDITION.pdf).
