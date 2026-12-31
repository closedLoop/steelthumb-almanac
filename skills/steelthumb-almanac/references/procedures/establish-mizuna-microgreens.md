---
type: Procedure
title: 'Establish mizuna microgreens: tray sowing and early care'
status: draft
sources:
- id: sdsu-microgreens
  title: Growing Microgreens at Home (South Dakota State University Extension)
  resource: https://extension.sdstate.edu/growing-microgreens-home
- id: umd-microgreens
  title: Growing Microgreens and Baby Greens Indoors (University of Maryland Extension)
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: ifas-gs-micro
  title: UF/IFAS Gardening Solutions — Microgreens
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/mizuna-microgreens.md
  claims:
  - id: seed-hygiene
    kind: recommendation
    statement: Use untreated seed, clean hands and new or sanitized trays.
    applicability:
      conditions: General extension home-microgreen guidance applied to mizuna in soilless-mix trays;
        not a cultivar-specific optimum or hydroponic recipe.
    evidence:
    - source_id: sdsu-microgreens
      relation: supports
      locator: Seed Selection and Keeping it Safe
  - id: establish-mizuna-substrate-nitrate-cap
    kind: recommendation
    statement: Use a lightweight soilless growing mix for home microgreen trays; avoid dense garden soil.
    applicability:
      conditions: General UMD home-container guidance applied to mizuna; not a compost nitrate limit or an inert-mat nutrient recipe.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Growing media
  - id: establish-mizuna-dry-density
    kind: recommendation
    statement: Use 1–1½ inches of moist mix; broadcast approximately 10–15 g per 10 × 20-inch flat and
      press seeds onto the surface.
    applicability:
      conditions: General extension home-microgreen guidance applied to mizuna in soilless-mix trays;
        not a cultivar-specific optimum or hydroponic recipe.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Sowing steps, 1–3
  - id: establish-mizuna-short-blackout-airflow
    kind: recommendation
    statement: Remove the cover the day after leaves emerge and expose seedlings to light.
    applicability:
      conditions: General extension home-microgreen guidance applied to mizuna in soilless-mix trays;
        not a cultivar-specific optimum or hydroponic recipe.
    evidence:
    - source_id: ifas-gs-micro
      relation: supports
      locator: Growing, germination and uncovering paragraph
  - id: establish-mizuna-light-schedule
    kind: recommendation
    statement: Provide about 16 hours of light daily and gentle air movement.
    applicability:
      conditions: General extension home-microgreen guidance applied to mizuna in soilless-mix trays;
        not a cultivar-specific optimum or hydroponic recipe.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Light and Airflow
  - id: short-cycle-moisture
    kind: recommendation
    statement: For short-cycle home trays, add no fertilizer and keep the mix moist, not saturated.
    applicability:
      conditions: General extension home-microgreen guidance applied to mizuna in soilless-mix trays;
        not a cultivar-specific optimum or hydroponic recipe.
    evidence:
    - source_id: umd-microgreens
      relation: supports
      locator: Growing media and Moisture
---

# Establish mizuna microgreens: tray sowing and early care

This route applies general extension guidance to [mizuna microgreens](../crops/mizuna-microgreens.md) in home soilless-mix trays. Read the [water and handling guide](../guides/microgreen-water-and-handling.md) first. Have a food-grade draining tray, catch tray, lightweight mix, seed, water, cover and suitable light ready. The [tray-system overview](../systems/indoor-microgreen-trays.md) provides context; the scoped steps below own this route.

<a id="seed-hygiene"></a>
Use untreated seed, clean hands and new or sanitized trays.[^sdsu-microgreens] Check seed treatment information; an organic label is not a substitute for identifying the intended seed use.

<a id="establish-mizuna-substrate-nitrate-cap"></a>
Use lightweight soilless mix rather than dense garden soil.[^umd-microgreens] The [nitrate evidence note](../sources/mizuna-microgreens-research.md#nitrate-scope) explains why a compost percentage is not a safety or compliance guarantee.

<a id="establish-mizuna-dry-density"></a>
1. Fill with 1–1½ inches of moist mix. Broadcast approximately 10–15 g per **10 × 20-inch** flat and press onto the surface.[^umd-microgreens] This is a general starting benchmark, not a mizuna density trial. Dry sowing is the editorial route selected here; a universal prohibition on soaking is not established.

<a id="establish-mizuna-short-blackout-airflow"></a>
2. Cover after misting; check for emergence. Remove the cover the day after leaves emerge and expose seedlings to light.[^ifas-gs-micro] Use the visible event, not a mandatory two-day blackout. Record emergence separately from harvest readiness.

<a id="establish-mizuna-light-schedule"></a>
3. UMD's general indoor conditions are 70–75 °F, about 16 hours of light daily, and gentle airflow. Vent covers periodically.[^umd-microgreens] Choose lamp placement for the fixture; this route specifies no universal PPFD or lamp distance.

<a id="short-cycle-moisture"></a>
4. Add no fertilizer for this short-cycle route. Maintain moist, unsaturated mix; after initial misting, bottom watering through drainage holes is an option.[^umd-microgreens]

## Check progress and hand off

Editorial monitoring checklist: record seed lot, tray area, sowing date, emergence, leaf stage and visible problems. If growth stalls, check moisture, drainage, temperature and light before assuming a feeding deficiency. Persistent wetness under a cover calls for checking venting and watering against the steps above; inspect again after adjustment. Mold, collapse or unidentified decay requires the [handling guidance](../guides/microgreen-water-and-handling.md), not an assumption that feeding will repair the crop.

At the transition to harvest, consult the [harvest task](harvest-mizuna-microgreens.md). Its research-stage comparisons and storage claims still need review; this establishment audit does not validate them. Review crowding and emergence before repeating the same density; no yield guarantee is supplied. For symptom checks and referral, use the [seedling-failure guide](../guides/microgreen-seedling-failure.md). Confirmed pathogen diagnosis and cultivar-specific light/density optimization remain unresolved.

For longer-grown or inert-system crops, obtain a separate applicable growing plan. The [source review](../sources/mizuna-microgreens-research.md#home-tray-review) explains why the former merged research recipe was withdrawn.

[^sdsu-microgreens]: [SDSU — Growing Microgreens at Home, updated October 17, 2022](https://extension.sdstate.edu/growing-microgreens-home).
[^umd-microgreens]: [UMD — Growing Microgreens and Baby Greens Indoors, updated May 8, 2026](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors).
[^ifas-gs-micro]: [UF/IFAS Gardening Solutions — Microgreens, Growing](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/).
