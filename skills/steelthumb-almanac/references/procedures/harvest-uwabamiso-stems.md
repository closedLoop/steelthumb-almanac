---
type: Procedure
title: Harvest cultivated uwabamiso stems
description: A conditional established-stock harvest combining separately identified regional sources.
status: draft
sources:
- id: ffpri-uwabamiso2011
  title: 山梨森林総合研究所 — ウワバミソウ; FFPRI regional forest-production manual, January 2011, pp. 37–38
  resource: https://www.ffpri.go.jp/pubs/various/documents/tokuyou-manual.pdf
- id: akita-mizu
  title: あきた森づくり活動サポートセンター — 山菜採りシリーズ⑯ ミズ（ウワバミソウ）
  resource: https://www.forest-akita.jp/data/sansai/16-mizu/mizu.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: readiness
    kind: recommendation
    statement: The Yamanashi manual begins harvest around the second year after transplanting, when stems
      reach at least 10 cm.
    applicability:
      conditions: Historical Yamanashi forest-soil production, FFPRI 2011; not a tested container or soilless
        recipe.
    evidence:
    - source_id: ffpri-uwabamiso2011
      relation: supports
      locator: Printed p. 38, section 2-4
    quantity:
      property: stem_length_at_harvest
      value: 10
      unit: cm
      basis: Minimum stem length; around the second year after transplanting, not a cut height.
  - id: root-retaining-cut
    kind: descriptive
    statement: The Akita gathering account cuts or breaks individual stems near the base while retaining
      roots, then removes leaves.
    applicability:
      conditions: Akita gathering guidance; transfer to cultivated identified stock is editorial, not
        a matched Yamanashi trial.
    evidence:
    - source_id: akita-mizu
      relation: supports
      locator: 採り方
  - id: peel-stems
    kind: descriptive
    statement: The Akita food account peels stems before cooking.
    applicability:
      conditions: Stem preparation only; not a complete cooking, storage or preservation endpoint.
    evidence:
    - source_id: akita-mizu
      relation: supports
      locator: 料理
  relations:
  - predicate: applies_to
    target: /crops/uwabamiso.md
---

# Harvest cultivated uwabamiso stems

## Before starting

Use established, correctly identified cultivated [uwabamiso](../crops/uwabamiso.md). Have a clean knife and collection container; tool hygiene and the following observation workflow are editorial implementation. This task ends with harvested stems ready for a separately specified food preparation.

<a id="readiness"></a>
1. Check readiness: the Yamanashi manual starts around **the second year after transplanting**, at **at least 10 cm stem length**.[^ffpri-uwabamiso2011] This is not the height of the cut or a guaranteed maturity date.

<a id="root-retaining-cut"></a>
2. Cut individual selected stems near the base, **retaining roots**, then remove leaves.[^akita-mizu] This action comes from an Akita gathering account; applying it to cultivated stock is an editorial transfer, not a tested combined Yamanashi protocol. It gives no repeat interval or harvest fraction: do not infer that stripping every stem is sustainable.

<a id="peel-stems"></a>
3. Keep stems separate from autumn bulbils. The Akita account **peels stems before cooking**.[^akita-mizu] Choose a suitable complete preparation separately; this step does not establish a raw-use, preservation or storage endpoint.

## Follow-up

Inspect remaining plants for new growth before considering another harvest. Record cut date, stock age and recovery; pause on declining plants. This is an observation plan, not a source-tested recovery schedule. If stems harden early, review the [moisture association](../guides/uwabamiso-yamanashi-establishment.md#drying) without treating it as a diagnosis. [Evidence boundaries](../sources/uwabamiso-research.md) retain the two regional contexts.

[^ffpri-uwabamiso2011]: [山梨森林総合研究所 — ウワバミソウ; FFPRI regional forest-production manual, January 2011, pp. 37–38](https://www.ffpri.go.jp/pubs/various/documents/tokuyou-manual.pdf).

[^akita-mizu]: [あきた森づくり活動サポートセンター — 山菜採りシリーズ⑯ ミズ（ウワバミソウ）](https://www.forest-akita.jp/data/sansai/16-mizu/mizu.html).
