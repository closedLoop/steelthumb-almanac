---
type: Procedure
title: Establish beet microgreens in a home tray
description: Seed selection, scoped presoak, light covering and emergence-led care in lightweight soilless
  mix.
status: draft
sources:
- id: umd_microgreens
  title: Growing Microgreens and Baby Greens Indoors — University of Maryland Extension
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: ufl_microgreens
  title: Microgreens — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: sdsu_microgreens
  title: Growing Microgreens at Home — SDSU (updated October 17, 2022)
  resource: https://extension.sdstate.edu/growing-microgreens-home
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/beet-microgreens.md
  - predicate: applies_to
    target: /systems/indoor-microgreen-trays.md
  claims:
  - id: seed-lot-and-untreated-requirement
    kind: recommendation
    statement: Use untreated seed, clean hands and new or sanitized trays.
    applicability:
      conditions: Home table-beet microgreens in lightweight soilless mix; editorial application of extension
        guidance, not a cultivar optimum or tested integrated protocol.
    evidence:
    - source_id: sdsu_microgreens
      relation: supports
      locator: Seed Selection; Keeping it Safe
  - id: presoak-and-pregermination-options
    kind: recommendation
    statement: For this route, soak beet seed for 6–12 hours before sowing; IFAS separately gives a 24-hour
      option.
    applicability:
      conditions: Home table-beet microgreens in lightweight soilless mix; editorial application of extension
        guidance, not a cultivar optimum or tested integrated protocol.
    evidence:
    - source_id: umd_microgreens
      relation: supports
      locator: Seeds
    - source_id: ufl_microgreens
      relation: qualifies
      locator: 'Growing: beet presoak'
  - id: peat-lite-media-depth
    kind: recommendation
    statement: Fill a tray with moist lightweight soilless mix to a depth of 1–1½ inches.
    applicability:
      conditions: Home table-beet microgreens in lightweight soilless mix; editorial application of extension
        guidance, not a cultivar optimum or tested integrated protocol.
    evidence:
    - source_id: umd_microgreens
      relation: supports
      locator: Growing media; Sowing steps
  - id: seeding-rate-density
    kind: recommendation
    statement: Use IFAS’s 6–8 seeds per square inch as a general large-seed starting density, not a conversion
      from a cultivar trial’s grams per tray.
    applicability:
      conditions: Home table-beet microgreens in lightweight soilless mix; editorial application of extension
        guidance, not a cultivar optimum or tested integrated protocol.
    evidence:
    - source_id: ufl_microgreens
      relation: supports
      locator: 'Growing: large-seed density'
  - id: thin-cover-and-weighted-blackout
    kind: recommendation
    statement: Press seed onto the medium, give beet seed a light medium covering, mist and cover the
      tray; remove the tray cover the day after leaves emerge.
    applicability:
      conditions: Home table-beet microgreens in lightweight soilless mix; editorial application of extension
        guidance, not a cultivar optimum or tested integrated protocol.
    evidence:
    - source_id: ufl_microgreens
      relation: supports
      locator: 'Growing: pressing, beet light cover and uncovering'
  - id: emergence-temperature-lighting-and-fertigation
    kind: recommendation
    statement: For the short-cycle home route in lightweight soilless mix, use general indoor conditions
      of 70–75 °F, about 16 hours of daily light and gentle airflow. Keep mix moist, not saturated, without
      added fertilizer.
    evidence:
    - source_id: umd_microgreens
      relation: supports
      locator: Growing media; Light; Temperature; Moisture; Airflow
    applicability:
      conditions: UMD general home-microgreen advice applied to beet; not a commercial yield optimum or
        inert-system nutrient plan.
---

# Establish beet microgreens in a home tray

This route applies extension guidance to [beet microgreens](../crops/beet-microgreens.md). Prepare seed identified for edible microgreen use, a food-grade draining tray and catch tray, lightweight soilless mix, water, cover and light. Consult the [tray arrangement](../systems/indoor-microgreen-trays.md) and [water and handling guide](../guides/microgreen-water-and-handling.md).

<a id="seed-lot-and-untreated-requirement"></a>
1. **Prepare clean materials:** Use untreated seed, wash hands and use new or sanitized trays.[^sdsu_microgreens] An organic label alone does not establish seed health or replace checking applied treatments. Record cultivar and seed lot.

<a id="presoak-and-pregermination-options"></a>
2. **Soak:** This route selects UMD's 6–12-hour beet presoak.[^umd_microgreens] IFAS separately specifies 24 hours; the two pages do not establish an optimum by direct comparison.[^ufl_microgreens] Use the water guide above, drain and sow. This is not a disinfection treatment or the commercial vermiculite pregermination experiment.

<a id="peat-lite-media-depth"></a>
3. **Prepare the bed:** Use 1–1½ inches of moist lightweight soilless mix.[^umd_microgreens] Substrate depth is separate from the covering placed over the seed.

<a id="seeding-rate-density"></a>
4. **Spread seed:** Use 6–8 planting units per square inch as IFAS's general large-seed starting benchmark.[^ufl_microgreens] Count the units being sown, not the eventual seedlings. Record area and actual count or dry seed weight; do not equate this benchmark to a named cultivar's mass-based trial rate. Review crowding before repeating it.

<a id="thin-cover-and-weighted-blackout"></a>
5. **Cover and observe:** Press into the surface, lightly cover beet seed with medium, mist and cover the tray. Remove the tray cover the day after leaves emerge and move into light.[^ufl_microgreens] The two covers serve different purposes. No exact top-dressing depth, tray weight or fixed blackout schedule is prescribed here.

<a id="emergence-temperature-lighting-and-fertigation"></a>
6. **Maintain:** General indoor conditions are 70–75 °F, about 16 hours of daily light and gentle airflow. Vent covers periodically; keep mix moist, not saturated. After initial misting, bottom watering is an option; add no fertilizer for this short-cycle route.[^umd_microgreens] Fixture distance depends on its intensity, not a universal lamp height.

## Follow-up and limits

Record emergence, crowding, leaf stage and visible losses. For stalled or pale growth, check moisture, drainage and light before assuming nutrient deficiency. Use the [seedling-failure guide](../guides/microgreen-seedling-failure.md) and [suspect-crop response](../guides/microgreen-water-and-handling.md#mold-disposition) for persistent abnormalities, then record subsequent development. Retained seed coats do not by themselves establish a cause or food safety.

Continue with the scoped [home harvest task](harvest-beet-microgreens.md). This establishment task is not a complete collection-wide pass. The [commercial pregermination study](../sources/beet-microgreens-research.md#commercial-pregermination-scope) has unresolved reproduction details; inert substrates and longer cycles need separately supported routes. The [fertilizer trial](../sources/beet-microgreens-research.md#fertility-response-tradeoff) is not a mixing recipe.

[^umd_microgreens]: [Growing Microgreens and Baby Greens Indoors — University of Maryland Extension](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors).

[^ufl_microgreens]: [Microgreens — UF/IFAS Gardening Solutions](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/).

[^sdsu_microgreens]: [Growing Microgreens at Home — SDSU (updated October 17, 2022)](https://extension.sdstate.edu/growing-microgreens-home).
