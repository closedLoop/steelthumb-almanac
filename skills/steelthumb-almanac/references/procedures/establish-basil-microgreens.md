---
type: Procedure
title: Establish Basil Microgreens (Dry Sowing, Mucilage Misting, Warm Root Zone, and Airflow)
description: Dry-sowing and tray establishment guidance for basil microgreens; seed-treatment scope reviewed,
  growing settings remain under audit.
status: draft
sources:
- id: vt_basil_mucilage
  title: The Production and Function of Mucilage by Sweet Basil (Ocimum basilicum L.) Seed — VTechWorks
  resource: https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361
- id: usu_microgreens
  title: Grow Your Own Microgreens — Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
- id: cornell_downy_mildew
  title: Managing Basil Downy Mildew in the Greenhouse — Cornell Vegetables
  resource: https://www.vegetables.cornell.edu/pest-management/disease-factsheets/basil-downy-mildew/managing-basil-downy-mildew-in-the-greenhouse/
- id: uconn_downy_mildew
  title: Downy Mildew on Basil in the Greenhouse (EXT034) — UConn Extension
  resource: https://extension.uconn.edu/publication/downy-mildew-on-basil-in-the-greenhouse/
- id: ncsu_fusarium_basil
  title: Fusarium Wilt of Basil — NC State Extension Growing Small Farms
  resource: https://growingsmallfarms.ces.ncsu.edu/growingsmallfarms-fusariumbasil/
- id: johnny_yield_trial
  title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf
- id: johnny_genovese_basil
  title: Basil, Genovese — Microgreen Seed (3303M)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-genovese-microgreen-seed-3303M.html
- id: johnny_italian_basil
  title: Basil, Italian Large Leaf Organic Microgreen Seed (944MG)
  resource: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-italian-large-leaf-organic-microgreen-seed-944MG.html
- id: johnny_production_pdf
  title: Microgreens Production Tech Sheet — Johnny's Selected Seeds
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
- id: ufl_microgreens
  title: Microgreens — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/
- id: psu_growing_microgreens
  title: Growing Microgreens — Penn State Extension
  resource: https://extension.psu.edu/growing-microgreens
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/basil-microgreens.md
  - predicate: applies_to
    target: /systems/indoor-microgreen-trays.md
  claims:
  - id: steam-treated-and-clean-seed-selection
    kind: recommendation
    statement: Choose seed labeled for microgreens and ask the supplier about pathogen testing and any
      steam treatment. Neither organic status nor a treatment name establishes a pathogen-free lot.
    evidence:
    - source_id: usu_microgreens
      relation: supports
      locator: 'Seeds: choose seeds labeled for microgreens'
    - source_id: uconn_downy_mildew
      relation: supports
      locator: 'Management: trusted source; ask supplier about steam treatment'
    - source_id: ncsu_fusarium_basil
      relation: qualifies
      locator: 'Fusarium Wilt: tested seed reduces risk but does not guarantee freedom from infection'
    applicability:
      conditions: USU home-microgreen material selection with UConn greenhouse basil and historical NC
        State Fusarium seed-health context; not a validated microgreen seed-disinfection protocol.
  - id: never-presoak-dry-sow-on-premoistened-media
    kind: recommendation
    statement: For this sowing route, omit the seed presoak and distribute dry basil seed onto premoistened
      medium.
    evidence:
    - source_id: usu_microgreens
      relation: supports
      locator: 'Table 1, Basil row: no presoak; Prepare to Grow and Plant Seeds'
    applicability:
      conditions: USU home microgreen route. This is a sowing instruction, not a claim that every seed-treatment
        process is impossible.
  - id: seeding-density-options
    kind: recommendation
    statement: 'Choose seeding density for target air circulation and maturity: sow 5–6.5 g per 1020 flat
      (~10–12 small seeds/sq in; Johnny''s Genovese/Italian recommendation, or ~5–6 g for slower purple
      basils), 10–15 g per flat (PSU unlit greenhouse rate), or up to 28 g/flat (USU high-airflow coir
      protocol), taking care not to stack overlapping gel sheets.'
    quantity:
      property: seeding_rate_per_1020_tray
      unit: g/tray
      min: 5
      max: 28
      basis: Johnny's Dark Opal/Genovese (5–6.5 g) up to USU maximum density (28 g)
    evidence:
    - source_id: johnny_yield_trial
      relation: supports
      locator: 944M (6.5 g/tray), 924MG (6 g/tray), 902M (5 g/tray)
    - source_id: johnny_genovese_basil
      relation: supports
      locator: 3303M recommendation (~6.5 g/1020 flat)
    - source_id: johnny_italian_basil
      relation: supports
      locator: 944MG recommendation (~6.5 g/1020 flat, ~290,100 seeds/lb)
    - source_id: psu_growing_microgreens
      relation: qualifies
      locator: 10–15 g/12x20 tray greenhouse rate
    - source_id: usu_microgreens
      relation: qualifies
      locator: 28 g/1020 tray dense protocol
  - id: warm-root-zone-and-dome-cover
    kind: recommendation
    statement: Hold media and air warm (70–75 °F+ on heat mats if ambient drops below 70 °F; USU targets
      74 °F germination and 72/68 °F day/night) under an inverted dome or light blackout cover for 4–7
      days (with or without ultra-thin vermiculite dust per UF/IFAS "light cover"), refraining from re-flooding
      saturated gel capsules.
    quantity:
      property: germination_temperature_target
      unit: degF
      min: 70
      max: 75
      basis: warm root-zone requirement to avoid cold-wet Pythium damping-off
    evidence:
    - source_id: usu_microgreens
      relation: supports
      locator: 74 °F germ temperature, 4–7 day covered period, 72/68 °F lights-on/off
    - source_id: johnny_production_pdf
      relation: supports
      locator: Heating mat use for heat-loving herbs like basil and dome venting warning
    - source_id: ufl_microgreens
      relation: qualifies
      locator: Lists "light cover" for basil (vs deep burial for chard)
  - id: post-anchoring-bottom-water-and-airflow
    kind: recommendation
    statement: Once anchored seedlings emerge and uncover under 16–18 h/day lighting (<20 mol/m2/day DLI),
      eliminate overhead spray entirely in favor of gentle bottom/sub-irrigation and continuous horizontal
      airflow fans so canopy relative humidity stays below 85% against Peronospora belbahrii downy mildew
      and damping-off.
    evidence:
    - source_id: cornell_downy_mildew
      relation: supports
      locator: Base watering, <85% canopy RH, and horizontal fan circulation against downy mildew
    - source_id: uconn_downy_mildew
      relation: supports
      locator: Avoid >=4 h leaf wetness and >85% RH spore infection threshold
    - source_id: usu_microgreens
      relation: supports
      locator: Bottom watering (200 mL/day catch flat) and continuous airflow fan post-uncover
---
Use this task with [Basil Microgreens](../crops/basil-microgreens.md) and [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md). Seed selection and dry sowing are scoped below; the numerical growing settings in later sections remain under audit.

<a id="steam-treated-and-clean-seed-selection"></a>
## 1. Select seed for the intended food use

Choose seed labeled for microgreens.[^usu_microgreens] Ask the supplier about pathogen testing and any steam treatment.[^uconn_downy_mildew] Organic certification is not a pathogen test, and tested seed is not guaranteed free of infection.[^ncsu_fusarium_basil] Record the lot, intended use and supplier's treatment information; do not infer suitability from a treatment name alone.

This task supplies no home disinfection recipe. UConn describes gelatinous exudate as a difficulty for hot-water treatment; NC State's older Fusarium page nevertheless describes such treatment with reduced-germination and handling cautions. These are different scopes, not proof that treatment is universally impossible. See the [source comparison](../sources/basil-microgreens-research.md#seed-treatment-scope).

<a id="never-presoak-dry-sow-on-premoistened-media"></a>
## 2. Sow without a presoak

For this route, sow dry seed onto premoistened medium: USU's basil row specifies no presoak.[^usu_microgreens] Mucilage formation explains part of the seed's hydration behavior, but does not supply an irrigation volume or an appearance-based contamination test. See the [mucilage evidence boundary](../sources/basil-microgreens-research.md#mucilage-scope).

<a id="seeding-density-options"></a>
## 3. Select Seeding Density & Note Purple/Green Split

Match dry weight per 1020 tray to airflow and target leaf size:
- **Standard aromatic true-leaf spacing (`5–6.5 g/1020 flat`):** Johnny's recommends `~6.5 g/tray` (~`5 flats/oz`) for `'Genovese'` and `'Italian Large Leaf'` (`~290,100 seeds/lb`), `6 g/tray` for `'Red Rubin'`, and `5 g/tray` (`~358,700 seeds/lb`) for `'Dark Opal'` (`~10–12 small seeds/sq in`) [^johnny_yield_trial][^johnny_genovese_basil][^johnny_italian_basil]. Wider spacing keeps gel beads separate, speeds drying, and develops fuller true-leaf aroma.
- **Moderate greenhouse rate (`10–15 g/flat`):** Penn State greenhouse runs averaged `164.5 g` (`0.36 lb`) cut yield in 2 weeks [^psu_growing_microgreens].
- **High-density home/shelf rate (`28 g/flat`):** USU Extension lists `28 g/tray` for dense 12–16 day trays (`requires strong constant airflow fan`) [^usu_microgreens].
- **Do not co-sow purple & green lines in one flat:** Purple cultivars (`'Dark Opal'`, `'Red Rubin'`) averaged `25.5 days` vs `19 days` for `'Italian Large Leaf'` in identical trials — grow each color in dedicated flats [^johnny_yield_trial].

<a id="warm-root-zone-and-dome-cover"></a>
## 4. Gentle Mist to Anchor Gel, Cover & Keep Warm (`70–75 °F+`)

1. Mist the sown surface as described in UF/IFAS Growing guidance [^ufl_microgreens]; a visible gel halo is not a validated watering endpoint. UF/IFAS lists an optional `"light cover"` (a whisper-thin pinch of fine vermiculite), while USU leaves surface-sown gel beads bare under an inverted blackout dome/tray — **never bury basil seeds deep under wet potting soil** [^ufl_microgreens][^usu_microgreens].
2. **Hold warm temperatures (`70–75 °F+`; USU targets `74 °F`):** Place flats on a thermostatically controlled propagation heat mat in cool basements/greenhouses (`<68 °F` cold wet media triggers rapid *Pythium* damping-off and patchy rotting gel!). Keep covered `4–7 days` (`2–5 lb` light upper tray weight only during the initial `2–3 days` per USU if hypocotyl straightening is desired, then flip to an inverted humidity dome and watch daily so temperatures under clear domes don't overheat `>80 °F`) [^usu_microgreens][^johnny_production_pdf].
3. **Watering evidence gap:** The mucilage study does not establish irrigation frequency, a daily volume or a gel-appearance trigger. Do not calculate watering from the earlier fourfold water-content comparison; see the [source boundary](../sources/basil-microgreens-research.md#mucilage-scope). The complete maintenance schedule still needs review.

<a id="post-anchoring-bottom-water-and-airflow"></a>
## 5. Uncover into Light, Dry-Canopy Sub-Irrigation & Airflow

- Once cotyledons emerge uniformly and shed their seed coats, immediately remove humidity domes under `16–18 h/day` grow lights (`<20 mol/m²/day` DLI, `72 °F` day / `68 °F` night per USU) [^usu_microgreens][^psu_growing_microgreens].
- **Shift strictly to bottom watering** once roots anchor into the media (`~150–200 mL` in catch tray per USU, draining residual standing pools) and run **continuous horizontal airflow fans** (`target <85% canopy RH`, preventing `≥4 h` evening leaf wetness needed by *Peronospora belbahrii* downy mildew) [^cornell_downy_mildew][^uconn_downy_mildew][^usu_microgreens].
- On inert coir mats/blends showing pale cotyledons past day 10, feed `50–100 ppm N` (`20-10-20`) through the bottom catch tray only [^psu_growing_microgreens][^johnny_production_pdf].

[^vt_basil_mucilage]: [Virginia Tech VTechWorks: Production and Function of Mucilage by Sweet Basil Seed](https://vtechworks.lib.vt.edu/items/ec766826-ac8a-4d95-8051-111228b80361)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens)
[^cornell_downy_mildew]: [Cornell Vegetables: Managing Basil Downy Mildew in the Greenhouse](https://www.vegetables.cornell.edu/pest-management/disease-factsheets/basil-downy-mildew/managing-basil-downy-mildew-in-the-greenhouse/)
[^uconn_downy_mildew]: [UConn Extension: Downy Mildew on Basil in the Greenhouse (EXT034)](https://extension.uconn.edu/publication/downy-mildew-on-basil-in-the-greenhouse/)
[^ncsu_fusarium_basil]: [NC State Extension: Fusarium Wilt of Basil](https://growingsmallfarms.ces.ncsu.edu/growingsmallfarms-fusariumbasil/)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_genovese_basil]: [Johnny's Selected Seeds: Basil, Genovese Microgreen Seed (3303M)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-genovese-microgreen-seed-3303M.html)
[^johnny_italian_basil]: [Johnny's Selected Seeds: Basil, Italian Large Leaf Organic Microgreen Seed (944MG)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/basil-italian-large-leaf-organic-microgreen-seed-944MG.html)
[^johnny_production_pdf]: [Johnny's Selected Seeds: Microgreens Production Tech Sheet](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
