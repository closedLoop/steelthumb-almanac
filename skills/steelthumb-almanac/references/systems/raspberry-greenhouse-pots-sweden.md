---
type: GrowingSystem
title: 'Raspberry greenhouse pots: Swedish advisory route'
description: Historical protected-container production decisions with unresolved cultivar and operating
  details.
status: draft
sources:
- id: slu-nilsson-2011
  title: Thilda Nilsson — Odling av hallon under tak, LTJ-fakultetens faktablad 2011:9, SLU
  resource: https://pub.epsilon.slu.se/5686/1/nilsson_t_110210_6.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pot-size
    kind: recommendation
    statement: For repeated harvests from one plant, the advisory gives a minimum pot-size range of 10–15
      L.
    applicability:
      conditions: Swedish protected raspberry production advisory, 2011; historical regional recommendations,
        not a current cultivar trial or all-climate recipe.
    evidence:
    - source_id: slu-nilsson-2011
      relation: supports
      locator: p. 2 — Hallon i växthus
    quantity:
      property: minimum_pot_volume_range
      unit: L
      min: 10
      max: 15
      basis: Source advisory range for more than one harvest; not optimal volume or a universal minimum.
  - id: substrate
    kind: recommendation
    statement: Select a moisture-retentive substrate that maintains structure, with pH 5.5–6.5.
    applicability:
      conditions: Swedish protected raspberry production advisory, 2011; historical regional recommendations,
        not a current cultivar trial or all-climate recipe.
    evidence:
    - source_id: slu-nilsson-2011
      relation: supports
      locator: p. 2 — Hallon i växthus
    quantity:
      property: substrate_pH
      unit: pH
      min: 5.5
      max: 6.5
      basis: Protected pot production advisory; measurement method unspecified.
  - id: winter-roots
    kind: recommendation
    statement: Potted roots are particularly exposed to winter cold; the Swedish advisory calls for protected
      winter storage.
    applicability:
      conditions: Swedish protected raspberry production advisory, 2011; historical regional recommendations,
        not a current cultivar trial or all-climate recipe.
    evidence:
    - source_id: slu-nilsson-2011
      relation: supports
      locator: p. 2 — Hallon i växthus, final column
  - id: laterals
    kind: recommendation
    statement: Support long fruiting laterals to limit breakage.
    applicability:
      conditions: Swedish protected raspberry production advisory, 2011; historical regional recommendations,
        not a current cultivar trial or all-climate recipe.
    evidence:
    - source_id: slu-nilsson-2011
      relation: supports
      locator: p. 3 — continuation of Hallon i växthus
---

# Raspberry greenhouse pots: Swedish advisory route

This route concerns [raspberries](../crops/raspberry.md) in substrate-filled pots in a greenhouse. It is distinct from [soil-grown tunnels](in-ground-raspberry-high-tunnel.md) and a named dwarf plant on an outdoor patio. Source date and intended commercial context matter when adapting the layout to a home greenhouse.

## Container decisions

<a id="pot-size"></a>
For repeated harvests from one plant, the advisory gives a minimum pot-size range of 10–15 L.[^slu-nilsson-2011]

<a id="substrate"></a>
Select a moisture-retentive substrate that maintains structure, with pH 5.5–6.5.[^slu-nilsson-2011]

Pot volume does not establish shape, plant count, drainage design or required rootball fit. Obtain healthy labeled stock and its nursery placement instructions. Do not substitute this historical volume range for the RHS compact-pot dimensions or the NR7 supplier route. Substrate pH does not determine fertilizer dose or imply that every raspberry cultivar shares that range.

## Retention and support

<a id="winter-roots"></a>
Potted roots are particularly exposed to winter cold; the Swedish advisory calls for protected winter storage.[^slu-nilsson-2011]

<a id="laterals"></a>
Support long fruiting laterals to limit breakage.[^slu-nilsson-2011]

Editorial planning: identify whether pots move seasonally, how plants enter and leave dormancy, and which canes are retained for fruit. Verify the shelter's actual root-zone conditions, stock chilling requirements and load-bearing supports before attempting a production cycle. This source does not by itself close those decisions for a supplied cultivar.

Use [climate observation](../guides/raspberry-protected-climate-observation.md) to inform operating decisions. Nutrient product, rate, irrigation delivery, pollination plan and pruning density remain missing inputs. General [harvest handling](../procedures/harvest-raspberries.md) is a crop-level editorial transfer. No recirculating hydroponic, aquaponic or aeroponic nutrient settings are supplied.

[Source review](../sources/raspberry-sweden-research.md) distinguishes historical descriptions from current recommendations. A container-system entry is not a completed greenhouse cultivation protocol.


[^slu-nilsson-2011]: [Thilda Nilsson — Odling av hallon under tak, LTJ-fakultetens faktablad 2011:9, SLU](https://pub.epsilon.slu.se/5686/1/nilsson_t_110210_6.pdf).
