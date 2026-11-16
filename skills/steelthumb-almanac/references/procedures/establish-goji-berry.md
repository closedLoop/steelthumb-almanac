---
type: Procedure
title: Establish goji berry plantings
description: Site goji in fast-draining neutral-to-alkaline soil to prevent Solanaceae root rots, space and trellis sprawling canes, quarantine arrival stock against gall mites, and feed lightly on drip.
status: draft
sources:
- id: usu-goji
  title: 'Utah State University Extension — Goji in the Garden'
  resource: https://extension.usu.edu/yardandgarden/research/goji-in-the-garden.pdf
- id: uarizona-goji
  title: 'University of Arizona Cooperative Extension — Goji Berries (AZ Backyard Gardener #218)'
  resource: https://extension.arizona.edu/sites/default/files/attachment/GogiBerries.pdf
- id: rhs-goji
  title: 'RHS — Goji berries'
  resource: https://www.rhs.org.uk/fruit/goji-berries/grow-your-own
- id: ars-fusarium
  title: 'USDA-ARS (Xu et al., 2024) — Fusarium redolens goji root rot'
  resource: https://www.ars.usda.gov/research/publications/publication/?seqNo115=399367
- id: defra-kuko
  title: 'UK Defra Plant Health Risk Register — Aceria kuko (Goji gall mite) PRA'
  resource: https://planthealthportal.defra.gov.uk/pests-and-diseases/uk-plant-health-risk-register/downloadExternalPra.cfm?id=3806
- id: eppo-kuko
  title: 'EPPO Reporting Service — Aceria kuko on Lycium spp., Capsicum annuum, and Solanum nigrum'
  resource: https://gd.eppo.int/reporting/article-2439
- id: usu-mildew
  title: 'Utah State University IPM — Powdery Mildew'
  resource: https://extension.usu.edu/planthealth/ipm/notes_orn/list-flowers/powdery-mildew
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: drainage-ph-quarantine
    kind: recommendation
    statement: 'Inspect incoming goji nursery stock closely for overwintering Aceria kuko bud-scale/bark mites or leaf galls before planting into a hot, sunny, fast-draining bed (pH 7.0 to 8.0) away from Solanaceae crop residues (tomato, potato, pepper, eggplant) or nightshade weeds (Solanum nigrum), digging the hole 2x container width on raised beds or mounds wherever winter wet threatens root rot.'
    quantity:
      property: minimum_hole_width_multiplier
      value: 2
      unit: count
    applicability:
      conditions: 'Critical pre-plant exclusion for Solanaceae wilt/rot pathogens (Fusarium, Phytophthora) and regulatory nursery-borne Aceria gall mites.'
    evidence:
    - source_id: usu-goji
      relation: supports
      locator: 'Site, pH 7-8, 2x hole width, and nightshade/pepper exclusion'
    - source_id: uarizona-goji
      relation: supports
      locator: 'Drainage and pH 7-8'
    - source_id: ars-fusarium
      relation: supports
      locator: 'Cross-crop risk with potato, tomato, eggplant, and pepper'
    - source_id: defra-kuko
      relation: supports
      locator: 'Nursery stock pathway and bud/bark overwintering'
    - source_id: eppo-kuko
      relation: supports
      locator: 'Alternation with Capsicum annuum and Solanum nigrum'
  - id: spacing-and-support
    kind: recommendation
    statement: 'Space bushes 2 to 4 feet apart within rows and 6 to 8 feet between rows in sunny North American garden rows (at least 2 m apart or trained along wall wires per UK RHS guidance), wear gloves around stem spines, and provide simple wires or stakes to lift sprawling canes off damp soil.'
    quantity:
      property: in_row_spacing_us
      min: 2
      max: 4
      unit: ft
    applicability:
      conditions: 'Bush spread typically reaches 4 to 5 ft; wall/wire spacing aids air movement and sheet-shake harvesting.'
    evidence:
    - source_id: usu-goji
      relation: supports
      locator: 'Planting, 2-4 ft x 6-8 ft spacing, and 4-5 ft spread'
    - source_id: rhs-goji
      relation: supports
      locator: '>= 2 m spacing, wall/fence wire training, and spine glove caution'
  - id: drip-mulch-light-fertility
    kind: recommendation
    statement: 'Mulch over the root zone while avoiding excess organic acidifiers, deliver roughly 1 inch of water weekly by drip irrigation (avoiding evening overhead sprinklers that drive powdery mildew), and restrain nitrogen—applying at most light spring-split fertilizer (e.g., 4 to 5 tbsp 16-16-16 per 10 sq ft split in three doses only if growth lags) and halting late-season N.'
    quantity:
      property: weekly_drip_irrigation
      value: 1
      unit: in
    applicability:
      conditions: 'Excess nitrogen encourages soft foliage susceptible to Arthrocladiella powdery mildew at the expense of flower/fruit set.'
    evidence:
    - source_id: usu-goji
      relation: supports
      locator: 'Irrigation (~1 in/wk drip), mulch, and moderate/split fertilization'
    - source_id: usu-mildew
      relation: supports
      locator: 'Base drip over evening overhead irrigation and limiting fall nitrogen'
  relations:
  - predicate: applies_to
    target: /crops/goji-berry.md
---

# Establish goji berry plantings

Site [goji berry](../crops/goji-berry.md) in fast-draining, neutral-to-alkaline ground away from Solanaceae crop residues and nightshade weeds, space and support arching canes for airflow, and keep moisture steady at the roots without pushing lush foliage.

## Stock quarantine, alkaline site, and Solanaceae separation

<a id="drainage-ph-quarantine"></a>
Inspect incoming goji nursery stock closely for overwintering *Aceria kuko* bud-scale/bark mites or leaf galls before planting into a hot, sunny, fast-draining bed (`pH 7.0 to 8.0`)[^defra-kuko][^usu-goji][^uarizona-goji] away from Solanaceae crop residues (tomato, potato, pepper, eggplant) or nightshade weeds (*Solanum nigrum*),[^ars-fusarium][^eppo-kuko] digging the hole 2x container width on raised beds or mounds wherever winter wet threatens root rot.[^usu-goji]

## Spacing, support wires, and spine protection

<a id="spacing-and-support"></a>
Space bushes 2 to 4 feet apart within rows and 6 to 8 feet between rows in sunny North American garden rows[^usu-goji] (at least 2 m apart or trained along wall wires per UK RHS guidance), wear gloves around stem spines, and provide simple wires or stakes to lift sprawling canes off damp soil.[^rhs-goji]

## Drip irrigation, mulch, and fertilizer restraint

<a id="drip-mulch-light-fertility"></a>
Mulch over the root zone while avoiding excess organic acidifiers, deliver roughly 1 inch of water weekly by drip irrigation (avoiding evening overhead sprinklers that drive powdery mildew),[^usu-mildew] and restrain nitrogen—applying at most light spring-split fertilizer (e.g., 4 to 5 tbsp 16-16-16 per 10 sq ft split in three doses only if growth lags) and halting late-season N.[^usu-goji][^usu-mildew]

[^usu-goji]: [Utah State University Extension — Goji in the Garden](https://extension.usu.edu/yardandgarden/research/goji-in-the-garden.pdf).
[^uarizona-goji]: [University of Arizona Cooperative Extension — Goji Berries (AZ Backyard Gardener #218)](https://extension.arizona.edu/sites/default/files/attachment/GogiBerries.pdf).
[^rhs-goji]: [RHS — Goji berries](https://www.rhs.org.uk/fruit/goji-berries/grow-your-own).
[^ars-fusarium]: [USDA-ARS (Xu et al., 2024) — Fusarium redolens goji root rot](https://www.ars.usda.gov/research/publications/publication/?seqNo115=399367).
[^defra-kuko]: [UK Defra Plant Health Risk Register — Aceria kuko (Goji gall mite) PRA](https://planthealthportal.defra.gov.uk/pests-and-diseases/uk-plant-health-risk-register/downloadExternalPra.cfm?id=3806).
[^eppo-kuko]: [EPPO Reporting Service — Aceria kuko on Lycium spp., Capsicum annuum, and Solanum nigrum](https://gd.eppo.int/reporting/article-2439).
[^usu-mildew]: [Utah State University IPM — Powdery Mildew](https://extension.usu.edu/planthealth/ipm/notes_orn/list-flowers/powdery-mildew).
