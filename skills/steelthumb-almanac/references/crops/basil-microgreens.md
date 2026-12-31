---
type: Crop
title: Basil Microgreens (Ocimum basilicum — Microgreen Stage)
description: Navigation hub for sweet and purple basil microgreens; crop-stage-specific storage evidence
  remains unresolved.
status: draft
sources:
- id: grin_ocimum_basilicum
  title: 'GRIN-Global Taxonomy: Ocimum basilicum L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25478
- id: vt_basil_mucilage
  title: The Production and Function of Mucilage by Sweet Basil (Ocimum basilicum L.) Seed — VTechWorks
  resource: https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361
- id: usu_microgreens
  title: Grow Your Own Microgreens — Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
steelthumb:
  ontology_version: '0.2'
  license: MIT
  identity:
    preferred_common_name: Basil Microgreens
    scientific_name: Ocimum basilicum L.
    cultivar_group: Sweet, Genovese & Purple Microgreen Basil (Lamiaceae, microgreen stage)
  claims:
  - id: taxonomy-and-culinary-stage
    kind: descriptive
    statement: Basil microgreens are young shoots of Ocimum basilicum L., separate in growing purpose
      from mature basil herb harvest.
    evidence:
    - source_id: grin_ocimum_basilicum
      relation: supports
      locator: GRIN-Global taxon detail for Ocimum basilicum L.
    - source_id: usu_microgreens
      relation: supports
      locator: Crop list (basil); Harvest (microgreen stage)
    applicability:
      conditions: This profile concerns the microgreen use of sweet basil; harvest readiness is maintained
        in the linked harvest task.
  - id: mucilage-dry-sow-requirement
    kind: descriptive
    statement: Sweet basil seeds develop mucilage after hydration; the inspected abstract reports seed
      anchoring and germination effects, not a fixed irrigation requirement.
    evidence:
    - source_id: vt_basil_mucilage
      relation: supports
      locator: 'Repository abstract: hydrated seeds and comparison after chemical mucilage removal'
    applicability:
      conditions: Repository abstract inspected; no microgreen irrigation or contamination-diagnosis trial
        established.
---

This profile covers basil grown for young-shoot harvest. Use the linked establishment and harvest tasks alongside [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md) and [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md). Mature-herb production has separate hubs: [Basil](basil.md) and [Sweet Basil](sweet-basil.md).

<a id="taxonomy-and-culinary-stage"></a>
## Botany and Stage Separation

The species scope is *Ocimum basilicum* L.[^grin_ocimum_basilicum] USU includes basil among microgreen crops; the [harvest task](../procedures/harvest-basil-microgreens.md#harvest-at-first-true-leaf) applies its general visible leaf-stage cue.[^usu_microgreens] Cultivar-specific schedules and older-leaf storage studies must retain their own growing and harvest conditions. They do not establish one harvest date or storage regime for every basil microgreen.

<a id="mucilage-dry-sow-requirement"></a>
## Seed mucilage and the sowing route

Hydrated sweet basil seeds develop mucilage; the Virginia Tech repository abstract describes anchoring and compares germination after mucilage removal.[^vt_basil_mucilage] It does not establish a fixed water-holding mass ratio for tray irrigation or identify harmless growth by appearance. Use the [dry-sowing instruction](../procedures/establish-basil-microgreens.md#never-presoak-dry-sow-on-premoistened-media) and [source limitations](../sources/basil-microgreens-research.md#mucilage-scope).

<a id="warm-root-zone-and-disease-susceptibility"></a>
<a id="divergent-seeding-rates-and-purple-lag"></a>
## Quick reference

| Decision | Guidance owner |
| --- | --- |
| Seed | [Microgreen seed selection and supplier checks](../procedures/establish-basil-microgreens.md#steam-treated-and-clean-seed-selection). |
| Medium and conditions | [Lightweight soilless mix and general indoor temperature](../procedures/establish-basil-microgreens.md#warm-root-zone-and-dome-cover). |
| Sowing | [Dry sowing, small-seed density and light covering](../procedures/establish-basil-microgreens.md#seeding-density-options); not a cultivar-specific optimum. |
| Emergence | [Visible uncovering cue](../procedures/establish-basil-microgreens.md#uncover-after-emergence). |
| Care | [Light, moisture, airflow and short-cycle feeding scope](../procedures/establish-basil-microgreens.md#post-anchoring-bottom-water-and-airflow). |
| Failure | [Seedling-failure checks](../guides/microgreen-seedling-failure.md) and [suspect-crop response](../guides/microgreen-water-and-handling.md#mold-disposition). A gel halo is not a contamination test. |
| Harvest | [Leaf-stage cue, clean cutting and immediate use](../procedures/harvest-basil-microgreens.md). |
| Yield | [Named-cultivar trial observations](../sources/basil-microgreens-research.md#basil-seeding-density-divergence); no universal purple-versus-green offset. |
| Food handling | [Consumer washing](../guides/microgreen-water-and-handling.md#consumer-washing). Microgreen-specific nutrient and compound concentrations remain unresolved; mature-herb or essential-oil data do not settle them. |
| Systems beyond mix | [Fiber-mat study](../sources/basil-microgreens-research.md#fiber-mat-study-scope), [floating-culture study](../sources/basil-microgreens-research.md#floating-study-scope) and [rockwool ebb-and-flow study](../sources/basil-microgreens-research.md#fulvio-ebb-flow-scope): documented experiments with unresolved operating steps. Aquaponic/aeroponic routes remain unassessed. |
| Limits | Extended storage remains unresolved; see [source scope and gaps](../sources/basil-microgreens-research.md). |

<a id="chilling-injury-threshold"></a>
## Workflow Navigation

- **Establishment & Mucilage Dry-Sowing Protocol:** [Establish Basil Microgreens](../procedures/establish-basil-microgreens.md)
- **Diagnostics, True-Leaf Harvest & Storage Limits:** [Harvest Basil Microgreens](../procedures/harvest-basil-microgreens.md)
- **Related Bundle Standards:** [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md), [Microgreen Water and Handling](../guides/microgreen-water-and-handling.md), and mature-herb hubs [Basil](../crops/basil.md) and [Sweet Basil](../crops/sweet-basil.md)

[^grin_ocimum_basilicum]: [GRIN-Global: Ocimum basilicum L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25478)
[^vt_basil_mucilage]: [Virginia Tech VTechWorks: Production and Function of Mucilage by Sweet Basil Seed](https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens)
