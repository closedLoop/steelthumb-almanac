---
type: Guide
title: Separate the retinodes-group names
description: Taxonomic boundaries needed before reusing cultivation, pollination or
  food evidence.
status: draft
sources:
- id: wattle-retinodes
  title: B.R. Maslin, revised by B.R. Maslin and M. O'Leary — Acacia retinodes, WATTLE
    fact sheet, copyright 2018
  resource: https://apps.lucidcentral.org/wattle/pdf/entities/acacia_retinodes.pdf
- id: vicflora-provincialis
  title: VicFlora — Acacia provincialis, updated Val Stajsic 12 May 2023
  resource: https://vicflora.rbg.vic.gov.au/flora/taxon/70059a9d-a1fc-46b1-8339-0034360edf0c
- id: vicflora-uncifolia
  title: VicFlora — Acacia uncifolia, updated Val Stajsic 19 January 2018
  resource: https://vicflora.rbg.vic.gov.au/flora/taxon/820b727a-dfe1-4df5-b805-61983db3d6b1
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: split
    kind: descriptive
    statement: WATTLE separates Acacia uncifolia and divides the former Acacia retinodes
      var. retinodes concept between A. retinodes and A. provincialis.
    applicability:
      conditions: WATTLE account of O’Leary 2007; original revision not independently
        inspected.
    evidence:
    - source_id: wattle-retinodes
      relation: supports
      locator: Page 2, final Notes paragraph
  - id: wet-sites
    kind: descriptive
    statement: VicFlora describes Acacia provincialis in poorly drained inland open-forest
      habitats and distinguishes it from A. retinodes.
    applicability:
      conditions: VicFlora updated 12 May 2023; habitat description, not waterlogging
        recommendation for other species.
    evidence:
    - source_id: vicflora-provincialis
      relation: supports
      locator: Distribution and comparative note
---

# Separate the retinodes-group names

<a id="split"></a>WATTLE treats *A. uncifolia* separately and splits the former var. *retinodes* concept between *A. retinodes* and *A. provincialis*.[^wattle-retinodes] Therefore an old label alone cannot determine which current species a study or nursery plant represents.

<a id="wet-sites"></a>VicFlora's poorly drained inland habitat description concerns *A. provincialis*.[^vicflora-provincialis] It must not automatically become wet-soil advice for Hills Wirilda.

VicFlora also provides a separate accepted *A. uncifolia* account and explicitly links its former varietal name.[^vicflora-uncifolia] Consult the botanical descriptions and an appropriate identifier when stock cannot be reconciled. This guide does not replace a diagnostic key.

## Applying the distinction

Use the [stock identity task](../procedures/check-retinodes-stock-identity.md) before selecting growing instructions. Retain source date, taxon concept, provenance and any specimen reference with each cultivation or food claim. Where those details are absent, leave applicability unresolved. Do not assign all older retinodes observations to provincialis, or erase a genuine retinodes record simply because a nursery uses another name.

For a plant performing poorly under supposed swamp-wattle instructions, assemble its original label, supplier provenance, site and treatment history. Ask the nursery or a botanical specialist to resolve identity before changing watering based on a different species' habitat. Record identification and subsequent growth separately; neither establishes edible preparation.

[Coast wirilda research boundary](coast-wirilda-research-boundary.md) · [Swamp wirilda hub](../crops/swamp-wirilda.md) · [Hills Wirilda hub](../crops/hills-wirilda.md) · [source scope](../sources/retinodes-research.md). Complete growing routes for all three taxa require further work.

[^wattle-retinodes]: [B.R. Maslin, revised by B.R. Maslin and M. O'Leary — Acacia retinodes, WATTLE fact sheet, copyright 2018](https://apps.lucidcentral.org/wattle/pdf/entities/acacia_retinodes.pdf).

[^vicflora-provincialis]: [VicFlora — Acacia provincialis, updated Val Stajsic 12 May 2023](https://vicflora.rbg.vic.gov.au/flora/taxon/70059a9d-a1fc-46b1-8339-0034360edf0c).

[^vicflora-uncifolia]: [VicFlora — Acacia uncifolia, updated Val Stajsic 19 January 2018](https://vicflora.rbg.vic.gov.au/flora/taxon/820b727a-dfe1-4df5-b805-61983db3d6b1).
