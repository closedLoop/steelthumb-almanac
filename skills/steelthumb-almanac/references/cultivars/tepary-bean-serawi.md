---
type: Cultivar
title: Tepary bean Serawi
description: Mayo/Yoreme seed lineage with an explicit distinction between variety and accession.
status: draft
sources:
- id: ns-serawi
  title: Native Seeds/SEARCH ADAPTS — Serawi PT003, accession P01-009, undated record
  resource: https://adapts.nativeseeds.org/index.php/adapts?accession_number=P01-009&mode=view
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: lineage
    kind: descriptive
    statement: Native Seeds/SEARCH describes Serawi, also called Yoreme White, as white tepary seed from
      Mayo/Yoreme communities along the Sonora–Sinaloa border.
    applicability:
      conditions: Serawi PT003; source attribution, not universal community practice.
    evidence:
    - source_id: ns-serawi
      relation: supports
      locator: Catalog Information and Instructions
  - id: accession
    kind: descriptive
    statement: P01-009 is a Serawi accession collected in Sinaloa in 1985; the distributor supplies varieties
      rather than guaranteeing this exact accession.
    applicability:
      conditions: Record distinction between accession and distributed variety.
    evidence:
    - source_id: ns-serawi
      relation: supports
      locator: Basic Collection Information; availability note
  relations:
  - predicate: cultivar_of
    target: /crops/tepary-bean.md
---

# Tepary bean Serawi

<a id="lineage"></a>
Native Seeds/SEARCH describes Serawi, also called Yoreme White, as white tepary seed from Mayo/Yoreme communities along the Sonora–Sinaloa border.[^ns-serawi]

<a id="accession"></a>
P01-009 is a Serawi accession collected in Sinaloa in 1985; the distributor supplies varieties rather than guaranteeing this exact accession.[^ns-serawi]

This is a named cultivated selection under the project's Cultivar convention, not a claim of uniformity or formal registration. Preserve community attribution and the delivered lot identity. Do not infer exact accession identity from the catalog name alone. Consult the custodian for actual material availability and accession requirements.

The ADAPTS observation table contains lot-specific flowering and harvest records, including a harvest interval outside the growing article's general range. Those records do not establish local maturity; the lot code and environment would need interpretation before transfer. No fixed maturity value or guaranteed yield is adopted.

[Crop](../crops/tepary-bean.md) · [Planting](../procedures/plant-tepary-bean.md) · [Care](../procedures/care-for-tepary-bean.md) · [Harvest](../procedures/harvest-tepary-beans.md) · [Sources](../sources/tepary-bean-research.md).


[^ns-serawi]: [Native Seeds/SEARCH ADAPTS — Serawi PT003, accession P01-009, undated record](https://adapts.nativeseeds.org/index.php/adapts?accession_number=P01-009&mode=view).
