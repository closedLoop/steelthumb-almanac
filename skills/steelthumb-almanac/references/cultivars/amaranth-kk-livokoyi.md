---
type: Cultivar
title: KK Livokoyi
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
    statement: KEPHIS pairs AM 38 with release name KK Livokoyi, released in 2017.
    applicability:
      conditions: Kenyan variety-list record, 2025 edition; identity and attributed
        purpose only. Species below Amaranthus spp., present seed availability and
        cultivar-specific growing protocol unresolved.
    evidence:
    - source_id: kephis-amaranth2025
      relation: supports
      locator: Printed/PDF p. 221, section 48, row 1; variety name, release name and
        year columns
  - id: listed-maintainer
    kind: descriptive
    statement: The listed maintainer is KALRO Kakamega.
    applicability:
      conditions: Kenyan variety-list record, 2025 edition; identity and attributed
        purpose only. Species below Amaranthus spp., present seed availability and
        cultivar-specific growing protocol unresolved.
    evidence:
    - source_id: kephis-amaranth2025
      relation: supports
      locator: Printed/PDF p. 221, row 1, Maintainer and source
  relations:
  - predicate: cultivar_of
    target: /crops/leaf-amaranth.md
---

# KK Livokoyi

<a id="listed-identity"></a>
KEPHIS pairs AM 38 with release name KK Livokoyi, released in 2017.[^kephis-amaranth2025]

<a id="listed-maintainer"></a>
The listed maintainer is KALRO Kakamega.[^kephis-amaranth2025]

Practical crop navigation: [leaf amaranth](../crops/leaf-amaranth.md). These relationships organize food-purpose knowledge; they do not resolve the species or certify the identity of a seed lot.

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

This page is linked to the leaf-purpose collection. It does not establish a grain-production or microgreen route for this selection.

Read the [register source notes](../sources/kenyan-amaranth-variety-list.md) before interpreting maturity or yield figures. No harvest-date, yield, nutrition or disease-resistance promise is made here.

[^kephis-amaranth2025]: [KEPHIS — National Crop Variety List, version 5-2-2025, section 48, pp. 221–222](https://www.kephis.go.ke/sites/default/files/2025-02/NATIONAL%20CROP%20VARIETY%20LIST-%202025%20EDITION.pdf).
