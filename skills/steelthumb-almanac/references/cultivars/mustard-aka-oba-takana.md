---
type: Cultivar
title: Aka Ōba Takana (赤大葉高菜)
description: Takii large-leaf mustard selection with a named transplant-stage and bed-layout branch.
status: draft
sources:
- id: takii-akaoba
  title: Takii — Aka Ōba Takana (赤大葉高菜), variety catalog
  resource: https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000547
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity
    kind: descriptive
    statement: Takii describes Aka Ōba Takana as a large mustard with broad, crinkled red-purple leaves.
    applicability:
      conditions: Takii Aka Ōba Takana, named large-leaf mustard selection; Japanese supplier transplant
        branch.
    evidence:
    - source_id: takii-akaoba
      relation: supports
      locator: 特長 (Characteristics), first bullet
  - id: transplant
    kind: recommendation
    statement: Transplant at 5–6 true leaves into two rows on a 120 cm-wide bed, spacing plants 40 cm
      apart.
    applicability:
      conditions: Takii Aka Ōba Takana, named large-leaf mustard selection; Japanese supplier transplant
        branch.
    evidence:
    - source_id: takii-akaoba
      relation: supports
      locator: 栽培の要点 (Cultivation points), first bullet
    quantity:
      property: plant_spacing
      unit: cm
      value: 40
      basis: Within-row plant spacing; two rows on a 120 cm-wide bed, not 120 cm between rows.
  relations:
  - predicate: cultivar_of
    target: /crops/mustard-greens.md
---

# Aka Ōba Takana (赤大葉高菜)

<a id="identity"></a>
Takii describes Aka Ōba Takana as a large mustard with broad, crinkled red-purple leaves.[^takii-akaoba]

<a id="transplant"></a>
Transplant at 5–6 true leaves into two rows on a 120 cm-wide bed, spacing plants 40 cm apart.[^takii-akaoba]

A named selection within the [mustard-greens collection](../crops/mustard-greens.md). Keep the original Japanese name and supplier label with planting records. The short catalog text does not provide a botanical subgroup assignment beyond its takana/karashina identity.

The bed width is not row separation. In-row spacing also differs from the [JA staged-harvest guide](../guides/mustard-japanese-harvest-sizes.md) and the existing [Utah direct-sowing branch](../procedures/sow-mustard-greens.md). Use the named branch when selecting this stock; do not average the dimensions.

Sowing depth, nursery temperatures, transplant handling, exact inter-row placement and local soil/product nutrient rates still need evidence. No yield, cold-survival, delayed-flowering or preservation guarantee adopted. The supplier’s warm-region culinary season is not a sowing date. [Source scope](../sources/mustard-greens-research.md#japan).


[^takii-akaoba]: [Takii — Aka Ōba Takana (赤大葉高菜), variety catalog](https://www.takii.co.jp/CGI/tsk/shohin/shohin.cgi?breed_seq=00000547).
