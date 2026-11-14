---
type: Guide
title: French direct-sown cardoon branch
description: Seed-station establishment and dry-season care with unresolved density and harvest details.
status: draft
sources:
- id: sainte-marthe-cardoon
  title: La Ferme de Sainte Marthe — Réussir la culture du cardon
  resource: https://www.fermedesaintemarthe.com/blogs/comment-reussir-la-culture-de/reussir-la-culture-du-cardon
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sow
    kind: recommendation
    statement: The guide direct-sows in May, placing 3–4 seeds at each station, 1–2 cm deep, then thinning
      to one plant.
    applicability:
      conditions: La Ferme de Sainte Marthe French cardoon guidance; direct-sown stalk crop, not Porto
        Spineless-specific evidence.
    evidence:
    - source_id: sainte-marthe-cardoon
      relation: supports
      locator: Comment réussir le semis ? — Pleine terre, Profondeur, Eclaircissage
    quantity:
      property: sowing_depth
      unit: cm
      min: 1
      max: 2
      basis: Direct-sown station of 3–4 seeds, thinned to one; French May calendar.
  - id: layout
    kind: descriptive
    statement: Its spacing section places plants 1 m apart within rows 1.5 m apart.
    applicability:
      conditions: La Ferme de Sainte Marthe French cardoon guidance; direct-sown stalk crop, not Porto
        Spineless-specific evidence.
    evidence:
    - source_id: sainte-marthe-cardoon
      relation: supports
      locator: Comment réussir le semis ? — Distançage
    quantity:
      property: within_row_spacing
      unit: m
      value: 1
      basis: Between rows 1.5 m; conflicts with separate stated density.
  - id: water
    kind: recommendation
    statement: During particularly dry spring or summer conditions, the guide recommends regular, moderate
      watering.
    applicability:
      conditions: La Ferme de Sainte Marthe French cardoon guidance; direct-sown stalk crop, not Porto
        Spineless-specific evidence.
    evidence:
    - source_id: sainte-marthe-cardoon
      relation: supports
      locator: Entretien et soin des cultures — Arrosage
  - id: mulch
    kind: recommendation
    statement: Hoe and weed carefully as the soil warms, then mulch to retain soil moisture.
    applicability:
      conditions: La Ferme de Sainte Marthe French cardoon guidance; direct-sown stalk crop, not Porto
        Spineless-specific evidence.
    evidence:
    - source_id: sainte-marthe-cardoon
      relation: supports
      locator: Entretien et soin des cultures — Binage / sarclage / buttage / paillage
---

# French direct-sown cardoon branch

This reference expands [cardoon](../crops/cardoon.md) beyond the [Porto Spineless transplant task](../procedures/start-porto-spineless-cardoon.md). Treat the calendar as the French supplier's context; determine local season suitability before using it elsewhere.

<a id="sow"></a>
The guide direct-sows in May, placing 3–4 seeds at each station, 1–2 cm deep, then thinning to one plant.[^sainte-marthe-cardoon]

<a id="layout"></a>
Its spacing section places plants 1 m apart within rows 1.5 m apart.[^sainte-marthe-cardoon]

<a id="water"></a>
During particularly dry spring or summer conditions, the guide recommends regular, moderate watering.[^sainte-marthe-cardoon]

<a id="mulch"></a>
Hoe and weed carefully as the soil warms, then mulch to retain soil moisture.[^sainte-marthe-cardoon]

## Keep the branch intact

The guide separately states 2–3 plants per square metre, which does not match its row geometry. Do not combine the two, average them or call either an experimentally established optimum. Resolve the intended layout with a current named packet before treating this as a complete production route.

The watering language supplies a qualitative care instruction, not a measured irrigation dose. Check actual soil and weather in the local plan. Nutrient inputs still need the site's amendment/product decision. The [Plein Blanc Inerme profile](../cultivars/cardoon-plein-blanc-inerme.md) is a different supplier's named selection and is not automatically the stock tested by this general guide.

Editorial follow-up: record stock, seed stations, thinning, actual layout and moisture observations. Distinguish poor establishment from later stalk-quality problems. A complete direct-sown route still needs resolved spacing, local nutrient inputs and a specific blanching/physical-harvest handoff. The [Porto task](../procedures/blanch-and-harvest-cardoon.md) would be a disclosed adaptation if transferred here, not a Sainte Marthe instruction.

[Source inspection and withheld claims](../sources/cardoon-research.md#france).


[^sainte-marthe-cardoon]: [La Ferme de Sainte Marthe — Réussir la culture du cardon](https://www.fermedesaintemarthe.com/blogs/comment-reussir-la-culture-de/reussir-la-culture-du-cardon).
