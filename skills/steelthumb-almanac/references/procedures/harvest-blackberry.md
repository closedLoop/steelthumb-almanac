---
type: Procedure
title: 'Harvest and Postharvest Handling for Blackberry'
description: 'Identify shiny-black vs dull-black ripeness, pick gently with receptacle intact, precool without water contact, and hold at 31-32 degF and 90-95% RH to avoid red drupelet reversion and Botrytis.'
status: draft
sources:
- id: osu_ec1303
  title: 'Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden'
  resource: https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden
- id: uga_c1282
  title: 'UGA Cooperative Extension (Circular 1282) — Blackberry Harvesting and Postharvest Handling'
  resource: https://fieldreport.caes.uga.edu/wp-content/uploads/2025/08/C-1282_1.pdf
- id: vt_423_701
  title: 'Virginia Cooperative Extension (423-701 / SPES-813P) — A Longer Marketing Life for Blackberry and Raspberry Fruit'
  resource: https://www.pubs.ext.vt.edu/423/423-701/423-701.html
- id: umaine_4135
  title: 'University of Maine Extension (Bulletin #4135) — Storage Conditions: Fruits & Vegetables'
  resource: https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2015/04/4135.pdf
- id: uky_ho15
  title: 'University of Kentucky Extension (HO-15) — Growing Blackberries & Raspberries in Kentucky'
  resource: https://publications.mgcafe.uky.edu/files/ho15.pdf
- id: ucipm_swd
  title: 'UC IPM — Spotted Wing Drosophila on Caneberries'
  resource: https://ipm.ucanr.edu/agriculture/caneberries/spotted-wing-drosophila/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/blackberry.md
  claims:
  - id: harvest-blackberry-dull-black-ripeness
    kind: recommendation
    statement: 'Wait until black-fruited cultivars change from shiny jet-black to a plump, dull black finish and part with a gentle turning motion keeping the white core inside; blackberries are non-climacteric and do not sweeten off the plant.'
    evidence:
    - source_id: osu_ec1303
      relation: supports
      locator: 'Harvesting — shiny black vs dull black stage'
    - source_id: uky_ho15
      relation: supports
      locator: 'Blackberries ripening progression'
    - source_id: uga_c1282
      relation: supports
      locator: 'Harvest Guidelines — non-climacteric core retention'
  - id: harvest-blackberry-temperature-and-depth
    kind: recommendation
    statement: 'Harvest early morning while fruit surfaces are dry and berry core temperatures stay below 73 degF, picking once-touched berries directly into vented shallow containers no deeper than 3 to 4 berries to prevent leakiness and red drupelet reversion.'
    quantity:
      property: pack_depth
      min: 3
      max: 4
      unit: berries
      basis: 'Maximum berry layers in clamshell or shallow harvest flat'
    evidence:
    - source_id: uga_c1282
      relation: supports
      locator: 'Packaging and Red Drupelet Reversion (>73 degF)'
    - source_id: vt_423_701
      relation: supports
      locator: 'Minimizing Physical Damage — 3-4 berries deep'
  - id: harvest-blackberry-precool-no-water
    kind: recommendation
    statement: 'Never hydro-cool, ice-cool, or wash fresh blackberries prior to refrigerated storage; use forced-air precooling toward 32 degF (7/8 excess heat removal takes three times 1/2-cooling time).'
    evidence:
    - source_id: uga_c1282
      relation: supports
      locator: 'Overview and Cooling and Cold-Storage Guidelines'
    - source_id: vt_423_701
      relation: supports
      locator: 'Minimizing Water Loss — 7/8 precooling calculation'
  - id: harvest-blackberry-shelf-life-window
    kind: descriptive
    statement: 'Held at 31 to 32 degF (above 30.5 degF freezing point) and 90 to 95% RH, fresh blackberry shelf life spans 2 to 3 days for soft/delicate handling up to 7 to 14 days for firm, rapidly forced-air-cooled fresh-market cultivars.'
    quantity:
      property: storage_life
      min: 2
      max: 14
      unit: days
      basis: '2-3 days minimum baseline vs 1-2 weeks with firm cultivars and rapid forced-air precooling'
    evidence:
    - source_id: umaine_4135
      relation: supports
      locator: 'Table 1 — Blackberries 31-32 degF, 90-95% RH, 2-3 days, freezing point 30.5 degF'
    - source_id: uga_c1282
      relation: supports
      locator: '1-2 weeks shelf life with rapid 32 degF cooling'
    - source_id: vt_423_701
      relation: supports
      locator: '2 to 14 days at 31-32 degF depending on variety and ripeness'
---

Applies to [Blackberry](../crops/blackberry.md).

## 1. Visual and Tactile Ripeness Cues

- <a id="harvest-blackberry-dull-black-ripeness"></a>**Shiny black vs Dull black**: During maturation, green blackberries redden, turn **shiny jet-black** (still tart and firmly attached), and finally swell into a **plump, dull-black** stage at peak sugar and flavor (minimum `>=7%` soluble solids and `<=0.8%` titratable acidity in fresh-market checks).[^osu_ec1303][^uky_ho15][^uga_c1282]
- **Never generalize this cue to raspberries or red hybrids**: Red and black [raspberries](../crops/raspberry.md) slip hollow off the plant receptacle, whereas blackberry **retains its white receptacle core inside the berry** and drops in quality if pulled unripe — blackberries will **not** sweeten or finish ripening off the cane.[^osu_ec1303][^uga_c1282]
- **Picking interval**: Harvest every **2 to 7 days** (VCE notes `1–5` times weekly commercially; OSU notes `4–7 days` home gardens; SWD-active seasons need every `2–3 days` plus culling dropped/overripe fruit).[^osu_ec1303][^vt_423_701][^ucipm_swd]

## 2. Field Picking, Shading, and Depth Limits

- <a id="harvest-blackberry-temperature-and-depth"></a>**Pick cool and dry**: Start near sunrise while berry internal temperatures remain below **`73 °F` (`23 °C`)** and wait until morning dew or rain dries off fruit surfaces.[^uga_c1282][^vt_423_701] Berries picked hot suffer rapid respiration (`78 mL CO2/kg·h` at `68 °F` vs `11 mL` at `32 °F`), compression leakiness, and **red drupelet reversion** (black drupelets turning soft red after cold storage/vibration).[^uga_c1282]
- **Single-touch turning motion**: Cradle berries gently with thumb, index, and middle fingers palm-up and **turn/break sideways rather than squeezing or pulling**, working from outside the canopy inward.[^vt_423_701][^osu_ec1303] Sort, cull moldy/damaged fruit, and pack directly in one pass so each berry is touched only once.[^uga_c1282][^vt_423_701]
- **Shallow vented containers (`<=3–4` berries deep)**: Never pile fruit deep into buckets; pack wide, shallow vented clamshells or flats **no more than 3 to 4 layers deep**, shaded immediately in the field.[^uga_c1282][^vt_423_701]

## 3. Precooling and Cold-Chain Storage

- <a id="harvest-blackberry-precool-no-water"></a>**No water contact before storage**: Blackberries lack a thick protective cuticle, so **never hydro-cool, ice-cool, or rinse before refrigerating** — surface water drives *Botrytis* gray mold, *Rhizopus*, and *Mucor* soft rots.[^uga_c1282] Rinse only immediately prior to eating or processing.
- **Forced-air precooling**: Move flats quickly to forced-air cooling toward **`32 °F` (`0 °C`)** (not high-velocity blast directly onto bruised berries, which worsens red drupelet reversion).[^uga_c1282] Remove **7/8 of excess field heat** (taking three times as long as cooling halfway between field pulp temperature and `32 °F`) before moving fruit into static cold storage.[^vt_423_701]
- <a id="harvest-blackberry-shelf-life-window"></a>**Storage environment and realistic life**: Maintain **`31–32 °F`** (highest freezing point **`30.5 °F`**) and **`90–95% RH`** with gentle air circulation and no temperature cycling.[^uga_c1282][^umaine_4135] Expected fresh shelf life runs **2–3 days** for soft/trailing cultivars or delayed home refrigeration, extending to **7–14 days** for firm fresh-market erect cultivars rapidly forced-air-cooled and held continuously at `32 °F` (or preserved promptly via IQF freezing).[^umaine_4135][^uga_c1282][^vt_423_701]
- **Prevent condensation ("sweating")**: Seal cold flats/pallets in moisture-proof overwrap before removing from `32 °F` storage until produce warms slightly above ambient dew point; conversely, unwrap warm produce before returning it to cold rooms.[^vt_423_701]

## 4. Yield Benchmarks

- Established, well-tended plants average **`6–10 lb/plant`** (erect), **`10–15 lb/plant`** (trailing), and **`15–25+ lb/plant`** (semi-erect thornless).[^osu_ec1303]

[^osu_ec1303]: [Oregon State University Extension (EC 1303) — Growing Blackberries in Your Home Garden](https://extension.oregonstate.edu/catalog/ec-1303-growing-blackberries-your-home-garden)
[^uga_c1282]: [UGA Cooperative Extension (Circular 1282) — Blackberry Harvesting and Postharvest Handling](https://fieldreport.caes.uga.edu/wp-content/uploads/2025/08/C-1282_1.pdf)
[^vt_423_701]: [Virginia Cooperative Extension (423-701 / SPES-813P) — A Longer Marketing Life for Blackberry and Raspberry Fruit](https://www.pubs.ext.vt.edu/423/423-701/423-701.html)
[^umaine_4135]: [University of Maine Extension (Bulletin #4135) — Storage Conditions: Fruits & Vegetables](https://extension.umaine.edu/publications/wp-content/uploads/sites/52/2015/04/4135.pdf)
[^uky_ho15]: [University of Kentucky Extension (HO-15) — Growing Blackberries & Raspberries in Kentucky](https://publications.mgcafe.uky.edu/files/ho15.pdf)
[^ucipm_swd]: [UC IPM — Spotted Wing Drosophila on Caneberries](https://ipm.ucanr.edu/agriculture/caneberries/spotted-wing-drosophila/)
