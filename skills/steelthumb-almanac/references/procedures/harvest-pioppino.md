---
type: Procedure
title: Fruit, Harvest, and Store Pioppino (Cyclocybe aegerita)
status: draft
sources:
  - id: icar_dmr_black_poplar
    title: 'ICAR-DMR Solan — Black Poplar Mushroom Cultivation Folder'
    resource: https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf
  - id: north_spore_pioppino
    title: 'North Spore — Pioppino Fruiting Parameters & Culinary Safety'
    resource: https://northspore.com/products/pioppino-grain-spawn
  - id: outgrow_pioppino
    title: 'Out-Grow — Fruiting, Harvest, and Flush Reset of Cyclocybe aegerita'
    resource: https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita
  - id: field_forest_pioppino
    title: 'Field & Forest Products — Pioppini Block Fruiting Temperature & Pin Sensitivity'
    resource: https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/
  - id: mycelia_m4101
    title: 'Mycelia — M4101 Cyclocybe aegerita Morphology & Fly Sensitivity'
    resource: https://mycelia.be/m4101-cyclocybe-aegerita/
  - id: kuo_2021_agrocybe
    title: 'MushroomExpert.com (2021) — Agrocybe & Cyclocybe Veil/Spore Traits'
    resource: https://www.mushroomexpert.com/agrocybe.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/pioppino.md
  claims:
    - id: harvest-pioppino-fruiting-trigger
      kind: recommendation
      statement: >-
        Match fruiting temperature to the strain (10-15 C cold drop and 13-18 C
        maturation for temperate strains; 18-22 C for Field & Forest's
        mid-temp strain; 25-28 C for ICAR warm protocols), maintain 95-100% RH
        at pinning then 85-95% RH without misting blocks directly, run 4-8 air
        exchanges/hour (<2,000 ppm CO2) with 12 h/day 500-1,000 lux light, and
        screen out fungus flies.
      quantity:
        property: fruiting_humidity
        min: 85
        max: 95
        unit: '%'
      evidence:
        - source_id: north_spore_pioppino
          relation: supports
          locator: '55-65 F, 95-100% priming / 85-95% RH fruiting, <2,000 ppm CO2'
        - source_id: outgrow_pioppino
          relation: supports
          locator: '50-60 F drop 3-7 days, 500-1,000 lux 12 h/d, 4-8 FAE/hr'
        - source_id: field_forest_pioppino
          relation: qualifies
          locator: '65-72 F strain, pin sensitivity'
        - source_id: icar_dmr_black_poplar
          relation: qualifies
          locator: '25-28 C and 80-85% RH warm Indian system'
        - source_id: mycelia_m4101
          relation: supports
          locator: Fly attraction note
    - id: harvest-pioppino-timing-and-rehydration
      kind: recommendation
      statement: >-
        Cut entire clusters cleanly at the substrate base with a sanitized
        knife when convex brown caps expand to 2.5-5 cm and gills just appear at
        the cap edge near veil rupture—before full flattening and dark-brown
        spore dump; soak blocks in clean cold water for 2-4 hours (under 12
        hours) to attempt 1-2 additional flushes while recognizing second flushes
        can be unreliable.
      quantity:
        property: rehydration_soak_hours
        min: 2
        max: 4
        unit: h
      evidence:
        - source_id: outgrow_pioppino
          relation: supports
          locator: 'Harvest cue 1-2 in caps, clean knife cut, 2-4 h dunk (<12 h max)'
        - source_id: mycelia_m4101
          relation: supports
          locator: '3-5 cm caps on 1 cm cream stems'
        - source_id: kuo_2021_agrocybe
          relation: supports
          locator: Partial veil annulus and brown spores
        - source_id: north_spore_pioppino
          relation: qualifies
          locator: Second flush reliability caveat
    - id: harvest-pioppino-postharvest-safety
      kind: recommendation
      statement: >-
        Brush substrate debris off firm cut stems rather than water-soaking,
        store fresh pioppinos refrigerated for 7-10 days in breathable packaging
        or dehydrate for long storage, and cook thoroughly before eating.
      quantity:
        property: refrigerated_shelf_life
        min: 7
        max: 10
        unit: d
      evidence:
        - source_id: icar_dmr_black_poplar
          relation: supports
          locator: '7-10 days fridge shelf life and drying preservation'
        - source_id: north_spore_pioppino
          relation: supports
          locator: Mandatory thorough cooking and small initial portion
---

# Fruit, Harvest, and Store Pioppino (*Cyclocybe aegerita*)

This fruiting and harvest workflow manages [pioppino](../crops/pioppino.md) (*Cyclocybe aegerita*, fungi fruiting bodies rather than true plants) from pinning through multi-flush reset and postharvest safety.

## 1. Trigger pinning and dial in FAE and light

<a id="harvest-pioppino-fruiting-trigger"></a>Once colonized blocks have sat 20–30 days and look uniformly knitted, open or trim the bag top to expose the surface under conditions matched to your strain:

- **Temperate strain cooling:** Drop room air to 10–15 °C (50–60 °F) for 3–7 days to induce primordia, then hold 13–18 °C (55–65 °F) through cap expansion [^north_spore_pioppino] [^outgrow_pioppino].
- **Warm or mid-temp strains:** Hold mid-temperature commercial block lines around 18–22 °C (65–72 °F) [^field_forest_pioppino] or warm Indian cultivars at 25–28 °C [^icar_dmr_black_poplar].
- **Humidity without wet pins:** Keep ambient RH at 95–100% until pins clearly differentiate, then hold 85–95% RH [^north_spore_pioppino]. Because pioppino primordia abort quickly when wet or drought-stressed, humidify the air/walls rather than spraying pins directly and deflect fans away from blocks [^north_spore_pioppino] [^field_forest_pioppino].
- **Light, CO2, and flies:** Deliver 500–1,000 lux for 12 hours/day and 4–8 fresh air exchanges/hour to hold CO2 < 2,000 ppm (preventing long pencil-thin stems with tiny pinhead caps) [^outgrow_pioppino], while keeping fly-proof mesh on intakes [^mycelia_m4101].

## 2. Harvest before full veil tear and spore dump

<a id="harvest-pioppino-timing-and-rehydration"></a>Clusters develop rapidly—often maturing 4 days after pinning on fast straw blocks [^icar_dmr_black_poplar]:

1. Pick when deep brown caps reach roughly 2.5–5 cm (1–2 inches) across, transition from dome-shaped to mostly convex/nearly plane, and the pale gills just begin peeking out as the partial veil stretches or starts separating—well before caps flatten upward and drop dark tobacco-brown spores across lower mushrooms [^kuo_2021_agrocybe] [^mycelia_m4101] [^outgrow_pioppino].
2. Slice each entire cluster cleanly flush with the block using an alcohol-wiped knife rather than twisting and ripping substrate chunks loose; clear residual stumps and aborted pins [^outgrow_pioppino].
3. To encourage a second flush (typically spaced 7–14 days apart), dunk healthy blocks in cold water for 2–4 hours—never over 12 hours to avoid sour bacteria—and drain well before returning to fruiting air, noting that second flushes on temperate pioppino strains are often sparse or erratic compared with oysters [^north_spore_pioppino] [^outgrow_pioppino].

## 3. Handle, store, and cook safely

<a id="harvest-pioppino-postharvest-safety"></a>Trim substrate grit dry with a soft brush or paring knife, pack cooled clusters loosely in ventilated paper or breathable produce boxes, and refrigerate for **7–10 days** (or slice/separate clusters to dry cleanly) [^icar_dmr_black_poplar]. Always cook pioppinos thoroughly by sautéing, roasting, or simmering, and start with a modest portion on first trial to confirm digestive tolerance [^north_spore_pioppino].

## Sources

[^icar_dmr_black_poplar]: ICAR-DMR Solan, *Black Poplar Mushroom Cultivation Folder* — [https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf](https://www.dmrsolan.res.in/Folder_Black_Poplar.pdf)
[^north_spore_pioppino]: North Spore, *Pioppino Grain Spawn & Cultivation Guide* — [https://northspore.com/products/pioppino-grain-spawn](https://northspore.com/products/pioppino-grain-spawn)
[^outgrow_pioppino]: Out-Grow, *How to Grow Pioppino Mushrooms* — [https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita](https://www.out-grow.com/pages/how-to-grow-pioppino-mushrooms-agrocybe-aegerita)
[^field_forest_pioppino]: Field & Forest Products, *Pioppini Grain Spawn* — [https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/](https://fieldforest.net/pioppini-cyclocybe-aegerita-grain-spawn/)
[^mycelia_m4101]: Mycelia, *M4101 Cyclocybe aegerita* — [https://mycelia.be/m4101-cyclocybe-aegerita/](https://mycelia.be/m4101-cyclocybe-aegerita/)
[^kuo_2021_agrocybe]: Kuo, M. (2021), *MushroomExpert.com — The Genus Agrocybe* — [https://www.mushroomexpert.com/agrocybe.html](https://www.mushroomexpert.com/agrocybe.html)
