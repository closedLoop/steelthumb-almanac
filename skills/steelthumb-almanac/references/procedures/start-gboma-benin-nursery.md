---
type: Procedure
title: 'Start a gboma ground nursery: Benin guidance'
description: Regional sowing and field-layout instructions with unresolved nutrition and transplant handling.
status: draft
sources:
- id: inrab-gboma2019
  title: Armel C. G. Mensah et al. (2019) — Les techniques culturales performantes du Gboma pour l’amélioration
    des revenus des maraîchers au Bénin; INRAB/PADMAR/WorldVeg
  resource: https://www.procarbenin.org/wp-content/uploads/2019/12/RTE-Gboma-definitif.pdf
- id: inrab-gboma2016
  title: Françoise Assogba Komlan, Rachidatou Sikirou, Tiemoko Yo, Jean Adanguidi and Armel C. G. Mensah
    (2016) — La culture de la Grande morelle au Bénin; FAO/INRAB, No. 4
  resource: https://agritheque.chambreagri.bj/ebooks/13-ft-grande_morelle/download/4d6a4578
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: bed
    kind: recommendation
    statement: Choose well-drained ground and raise the nursery bed 15 cm.
    applicability:
      conditions: Benin leafy gboma production, INRAB 2019 regional manual; cultivar not specified in
        selected instructions. Ground nursery and field route; not a hydroponic protocol.
    evidence:
    - source_id: inrab-gboma2019
      relation: supports
      locator: Printed p. 16, 1.1 Pépinière
    quantity:
      property: nursery_bed_height
      unit: cm
      value: 15
      basis: Above surrounding ground.
  - id: sow
    kind: recommendation
    statement: Sow 1 cm deep, about 1 cm apart, in rows 10–15 cm apart.
    applicability:
      conditions: Benin leafy gboma production, INRAB 2019 regional manual; cultivar not specified in
        selected instructions. Ground nursery and field route; not a hydroponic protocol.
    evidence:
    - source_id: inrab-gboma2019
      relation: supports
      locator: Printed pp. 16–17, 1.1 Pépinière
    quantity:
      property: sowing_depth
      unit: cm
      value: 1
      basis: Nursery sowing; separate seed and row spacings retained in statement.
  - id: cover
    kind: recommendation
    statement: Cover lightly with sand, water and mulch the nursery.
    applicability:
      conditions: Benin leafy gboma production, INRAB 2019 regional manual; cultivar not specified in
        selected instructions. Ground nursery and field route; not a hydroponic protocol.
    evidence:
    - source_id: inrab-gboma2019
      relation: supports
      locator: Printed p. 17, final paragraph
  - id: layout
    kind: recommendation
    statement: The Benin manual uses 30 cm between field plants and rows.
    applicability:
      conditions: Benin leafy gboma production, INRAB 2019 regional manual; cultivar not specified in
        selected instructions. Ground nursery and field route; not a hydroponic protocol.
    evidence:
    - source_id: inrab-gboma2019
      relation: supports
      locator: Printed p. 18, 1.2 Repiquage et entretien
    quantity:
      property: field_spacing
      unit: cm
      value: 30
      basis: Square layout for regional leafy crop.
  - id: inrab-ready
    kind: recommendation
    statement: INRAB’s 2016 guide selects vigorous seedlings with 5–6 true leaves.
    applicability:
      conditions: FAO/INRAB 2016 Benin gboma field planting; used alongside the matching 30 cm square
        layout, not the GBioS stage.
    evidence:
    - source_id: inrab-gboma2016
      relation: supports
      locator: Printed p. 7, Plantation
  relations:
  - predicate: applies_to
    target: /crops/gboma-eggplant.md
---

# Start a gboma ground nursery: Benin guidance

For labeled cultivated leaf-purpose [gboma](../crops/gboma-eggplant.md), using the regional Benin route. Obtain locally suitable seed, water, nursery sand/mulch and a site with a soil-based fertility plan. This procedure supplies selected nursery steps; transplant handling and nutrient decisions remain incomplete.

<a id="bed"></a>
Choose well-drained ground and raise the nursery bed 15 cm.[^inrab-gboma2019]

<a id="sow"></a>
Sow 1 cm deep, about 1 cm apart, in rows 10–15 cm apart.[^inrab-gboma2019]

<a id="cover"></a>
Cover lightly with sand, water and mulch the nursery.[^inrab-gboma2019]

<a id="layout"></a>
The Benin manual uses 30 cm between field plants and rows.[^inrab-gboma2019]

Editorial follow-up: check nursery moisture and emergence, recording sowing date and seed lot. Inspect beneath mulch as shoots emerge. The [GBioS maintenance branch](tend-gboma-benin.md#emergence) supplies a removal stage; applying it here is a disclosed cross-source adaptation. Nursery watering volume remains unspecified. Obtain local nursery advice before implementing a mulch or net arrangement that prevents inspection. Record stand losses separately from ungerminated positions; persistent collapse needs diagnosis using moisture and root/stem observations.

The manual's ground amendments are not adopted as a universal mix. Its above-ground nursery branch uses heated material without an operational heat-treatment specification; that branch is not reproduced. Seed mass rates disagree within the manual, so this route retains geometric placement only. It also includes unspecified crop-protection treatments; this selected procedure does not reproduce the full source protocol or claim equivalent protection.

Use the INRAB readiness criterion below; before moving plants, resolve hardening, root handling and planting depth with local advice. Use the [fertility comparison](tend-gboma-benin.md#urea-record) to obtain a local plan; the 2019 manual contains a dose-conversion discrepancy. Keep this layout separate from the [PROTA alternatives](../guides/gboma-establishment.md). Continue to [leaf harvest](harvest-gboma-leafy-shoots.md) only after successful establishment. [Source review](../sources/gboma-research.md).


[^inrab-gboma2019]: [Armel C. G. Mensah et al. (2019) — Les techniques culturales performantes du Gboma pour l’amélioration des revenus des maraîchers au Bénin; INRAB/PADMAR/WorldVeg](https://www.procarbenin.org/wp-content/uploads/2019/12/RTE-Gboma-definitif.pdf).


## INRAB transplant readiness

<a id="inrab-ready"></a>
INRAB’s 2016 guide selects vigorous seedlings with 5–6 true leaves.[^inrab-gboma2016]

This adds a physiological selection criterion to the INRAB branch. Root handling, planting depth and acclimation remain local inputs. The [GBioS transplant branch](transplant-gboma-gbios.md) has different readiness and spacing; do not silently combine them.

[^inrab-gboma2016]: [Françoise Assogba Komlan, Rachidatou Sikirou, Tiemoko Yo, Jean Adanguidi and Armel C. G. Mensah (2016) — La culture de la Grande morelle au Bénin; FAO/INRAB, No. 4](https://agritheque.chambreagri.bj/ebooks/13-ft-grande_morelle/download/4d6a4578).
