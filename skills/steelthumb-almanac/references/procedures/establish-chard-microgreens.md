---
type: Procedure
title: Establish chard microgreens in a home tray
description: A source-scoped Swiss chard presoak, covered sowing and emergence-care route in soilless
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
  title: Growing Microgreens at Home — SDSU Extension
  resource: https://extension.sdstate.edu/growing-microgreens-home
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/chard-microgreens.md
  - predicate: applies_to
    target: /systems/indoor-microgreen-trays.md
  claims:
  - id: seed-preparation-rubbed-vs-raw
    kind: recommendation
    statement: Use untreated chard seed, washed hands and new or sanitized trays.
    evidence:
    - source_id: sdsu_microgreens
      relation: supports
      locator: Seed Selection and Keeping it Safe
  - id: presoak-and-vermiculite-conditioning
    kind: recommendation
    statement: For this home route, soak Swiss chard seed for 6–12 hours before sowing.
    evidence:
    - source_id: umd_microgreens
      relation: supports
      locator: Seeds
  - id: seeding-rate-low-vs-high-density
    kind: recommendation
    statement: Use IFAS’s general large-seed benchmark of 6–8 planting units per square inch as a starting
      point, not a chard cultivar optimum or a conversion to grams per tray.
    evidence:
    - source_id: ufl_microgreens
      relation: supports
      locator: 'Growing: general sowing density'
  - id: cover-burial-and-weighted-cap
    kind: recommendation
    statement: Press seeds into the moist medium, cover with medium as advised for Swiss chard, mist and
      cover the tray; remove the tray cover the day after leaves emerge.
    evidence:
    - source_id: ufl_microgreens
      relation: supports
      locator: 'Growing: press, cover and emergence instructions'
  - id: stagger-management-and-bottom-irrigation
    kind: recommendation
    statement: 'Use general UMD indoor care: 70–75 F, about 16 hours of light, gentle airflow and moist
      rather than saturated medium; no added fertilizer for the short home cycle.'
    evidence:
    - source_id: umd_microgreens
      relation: supports
      locator: Growing media; Light; Temperature; Moisture; Airflow
---

Use this task for [Swiss chard microgreens](../crops/chard-microgreens.md) in a shallow home tray with lightweight soilless mix. It combines extension guidance; it is not a tested cultivar-specific recipe. Commercial pregermination, inert-mat nutrition and recirculating systems need separate methods.

<a id="seed-preparation-rubbed-vs-raw"></a>
## Prepare materials

Use untreated chard seed, wash hands and use new or sanitized trays.[^sdsu_microgreens] Record the cultivar, lot and supplier’s processing description. A beet-and-chard blend is a mixed crop; do not treat it as evidence about chard alone. Use the [indoor tray arrangement](../systems/indoor-microgreen-trays.md). Have a draining tray, catch tray, water and grow light available; use the shared [water and handling guide](../guides/microgreen-water-and-handling.md).

<a id="presoak-and-vermiculite-conditioning"></a>
## Soak

UMD names Swiss chard among seeds to soak for 6–12 hours.[^umd_microgreens] This route selects that option. It does not specify a germination-inhibitor mechanism or substitute an uninspected vermiculite treatment.

<a id="seeding-rate-low-vs-high-density"></a>
## Fill and sow

Fill the tray with moist lightweight soilless mix to 1–1½ inches deep.[^umd_microgreens] Spread the soaked planting units evenly, starting from IFAS’s general large-seed benchmark of 6–8 per square inch.[^ufl_microgreens] This is not a chard-specific optimum. Record actual growing area and seed amount; do not equate planting-unit counts with supplier grams-per-tray trials.

<a id="cover-burial-and-weighted-cap"></a>
## Cover and observe emergence

Gently press seed onto the medium. IFAS places Swiss chard in its group best covered with medium; it gives no chard-specific millimeter depth. Mist, cover the tray and check emergence. Remove the tray cover the day after leaves emerge.[^ufl_microgreens] No tray weight or fixed hull-stripping schedule is established by this route.

<a id="stagger-management-and-bottom-irrigation"></a>
## Maintain and investigate

UMD’s general indoor conditions are 70–75 °F, about 16 hours of light, gentle airflow and medium kept moist rather than saturated. Initial misting can transition to bottom or top watering; no fixed milliliter dose is established. This short-cycle route follows UMD’s no-added-fertilizer guidance.[^umd_microgreens]

For collapse, discoloration or unexpected fuzz, use the [seedling-failure checks](../guides/microgreen-seedling-failure.md) and [suspect-crop response](../guides/microgreen-water-and-handling.md#mold-disposition). Retained coats alone do not identify a pathogen or prove that missing tray weight caused the problem. Record emergence, moisture and visible changes before choosing a response; recheck the affected area and seek local diagnostic help if the cause remains unclear.

The linked [harvest task](harvest-chard-microgreens.md) remains under review. This establishment repair is not a full collection pass. Cultivar processing effects, density response and longer-cycle feeding need separately inspected evidence.

[^sdsu_microgreens]: [SDSU Extension: Growing Microgreens at Home](https://extension.sdstate.edu/growing-microgreens-home), Seed Selection and Keeping it Safe.
[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors), Seeds, Sowing steps and Caring for microgreens.
[^ufl_microgreens]: [UF/IFAS: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/), Growing.
