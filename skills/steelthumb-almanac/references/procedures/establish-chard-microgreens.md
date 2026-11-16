---
type: Procedure
title: 'Establish Chard Microgreens (Multigerm Soak, Cover Burial, Weight, and Bottom Watering)'
description: 'Establishment procedure for rainbow and ruby Swiss chard microgreens highlighting decorticated vs unrubbed glomerules, deeper media cover, weighted blackout, and staggered germination timing.'
status: draft
sources:
  - id: umd_microgreens
    title: 'Growing Microgreens and Baby Greens Indoors — University of Maryland Extension'
    resource: 'https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors'
  - id: ufl_microgreens
    title: 'Microgreens — UF/IFAS Gardening Solutions'
    resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/'
  - id: johnny_bright_lights
    title: 'Bright Lights — Swiss Chard Seed (703D) | Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/vegetables/swiss-chard/bright-lights-swiss-chard-seed-703D.html'
  - id: johnny_yield_trial
    title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf'
  - id: johnny_production_pdf
    title: 'Microgreens Production Tech Sheet — Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens — Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: usu_microgreens
    title: 'Grow Your Own Microgreens — Utah State University Extension'
    resource: 'https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf'
  - id: murphy_2006_thesis
    title: 'Greenhouse Production of Microgreens: Growth Media, Fertilization and Seed Treatments (UDel MS Thesis)'
    resource: 'https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content'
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
      statement: 'Select untreated or organic microgreen-grade Swiss chard (avoiding fungicide-treated or inert-clay-pelleted field seed): unrubbed Rainbow mixes average ~25,700 glomerules/lb, while mechanically decorticated (rubbed) Bright Lights seed averages ~30,400 units/lb and strips hulls more uniformly.'
      evidence:
        - source_id: johnny_bright_lights
          relation: supports
          locator: 'Bright Lights decorticated (rubbed) 30,400 seeds/lb vs NOP pelleted note'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Pesticide-treated seed avoidance for microgreens'
    - id: presoak-and-vermiculite-conditioning
      kind: recommendation
      statement: 'Soak corky Swiss chard seed clusters 6–12 hours in cool water and rinse thoroughly to remove soluble phenolic inhibitors prior to sowing (UMD), or use aerated moist vermiculite pre-germination at 20 °C as demonstrated for both beet and chard microgreens (Lee et al. 2004).'
      quantity:
        property: cool_water_presoak_duration
        unit: h
        min: 6
        max: 12
        basis: 'UMD cool-water soak duration for Swiss chard before rinsing'
      evidence:
        - source_id: umd_microgreens
          relation: supports
          locator: '6–12 h pre-soak prescription for beet and Swiss chard'
        - source_id: murphy_2006_thesis
          relation: qualifies
          locator: 'Ch. 1.2 & Ch. 7.3 Lee et al. (2004) chard microgreen vermiculite establishment vs H2O2/water soaks'
    - id: seeding-rate-low-vs-high-density
      kind: recommendation
      statement: 'Sow Swiss chard at 6–8 seed clusters/sq in (~10–15 g per 12x20 in tray in low-light winter greenhouse trials up to 31.5 g per 1020 flat for high-yield Bright Lights trials), recognizing that heavier seeding increases flat yield while compressing individual petiole thickness and leaf expansion.'
      quantity:
        property: seeding_rate_per_1020_tray
        unit: g/tray
        min: 15
        max: 31.5
        basis: 'PSU greenhouse low-end (10–15 g) to Johnny''s Bright Lights yield trial mean (31.5 g)'
      evidence:
        - source_id: johnny_yield_trial
          relation: supports
          locator: '703DM Chard, Bright Lights mean 31.5 g/1020 tray'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: '10–15 g/tray 2-week Ruby Red Chard greenhouse trial rate'
        - source_id: ufl_microgreens
          relation: supports
          locator: '6–8 large seeds/sq in rule'
    - id: cover-burial-and-weighted-cap
      kind: recommendation
      statement: 'Press soaked and drained Swiss chard glomerules firmly into 1–1.5 in of moist soilless mix, cover fully with 3–6 mm (1/8–1/4 in) of fine sifted potting mix or vermiculite (explicitly matching UF/IFAS "cover best" guidance for chard), and stack an inverted tray with 2–5 lb weight during the first half of a 4–5 day blackout to pull off clinging hulls as stems push upward.'
      quantity:
        property: media_cover_depth
        unit: mm
        min: 3
        max: 6
        basis: 'full thin burial cover over corky chard seed balls'
      evidence:
        - source_id: ufl_microgreens
          relation: supports
          locator: 'Swiss chard explicitly designated "cover best" (unlike bare surface sowing)'
        - source_id: johnny_production_pdf
          relation: supports
          locator: 'Multigerm firm press-in and vermiculite/potting-mix/wet towel hull removal'
        - source_id: usu_microgreens
          relation: supports
          locator: 'Weighted upper tray (2–5 lb) blackout straightening and dome transition'
    - id: stagger-management-and-bottom-irrigation
      kind: recommendation
      statement: 'Hold 65–75 °F (UMD 70–75 °F) through staggered germination across multicolor lines, expose to 16–18 h/day grow light (<20 mol/m2/day DLI) with steady fan airflow as hooks straighten, and water strictly from below once emerged without oversaturating; supplement clear water with 50–100 ppm N (20-10-20) on inert mixes or 14–21 day rainbow runs.'
      quantity:
        property: germination_temperature_target
        unit: degF
        min: 65
        max: 75
        basis: 'bench/media target range during germination and emergence'
      evidence:
        - source_id: umd_microgreens
          relation: supports
          locator: '70–75 °F temp, ~16 h LED lighting, bottom watering, and airflow'
        - source_id: johnny_production_pdf
          relation: supports
          locator: '65–75 °F range and warning that >75 °F promotes disease/inhibition'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Sub-irrigation disease suppression and 50–100 ppm N (20-10-20) supplement'
---

Use this protocol to establish [Chard Microgreens](../crops/chard-microgreens.md) in standard draining flats matching [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md). Swiss chard shares *Beta vulgaris*'s corky **multigerm seed-ball** structure with beet microgreens but benefits specifically from fuller thin burial ("cover best") and patient blackout timing so bright multicolor petioles emerge synchronously.

<a id="seed-preparation-rubbed-vs-raw"></a>
## 1. Check Seed Processing Type Before Weighing

- Confirm untreated or certified organic seed (`'Bright Lights'`, `'Ruby Red'`, `'Rainbow Sprinkles Mix'`); never sow chemically treated or clay-pelleted row-crop seed into shallow indoor flats [^psu_growing_microgreens][^johnny_bright_lights].
- **Decorticated (rubbed) vs raw glomerules:** Mechanically rubbed lots such as `'Bright Lights'` (`703D`, `~30,400 seeds/lb`) shed corky outer bracts more evenly than unrubbed lots (`~25,700 seeds/lb`), so note seed processing on tray logs when dialing seeding weights [^johnny_bright_lights].

<a id="presoak-and-vermiculite-conditioning"></a>
## 2. Pre-Soak & Rinse (or Pre-Germinate in Vermiculite)

- **Standard soak (`6–12 hours`):** Submerge weighed chard seed balls in cool potable water for `6–12 h`, then drain and rinse thoroughly with fresh potable water to leach water-soluble germination inhibitors retained inside corky glomerule bracts [^umd_microgreens][^murphy_2006_thesis].
- **Commercial moist-vermiculite alternative:** Lee et al. (2004, cited in Murphy 2006) tested both beet and chard microgreens and confirmed aerated moist fine-vermiculite pre-germination (`~20 °C`) outperforms static hydrogen-peroxide or raw water soaks when synchronizing emergence prior to planting [^murphy_2006_thesis].

<a id="seeding-rate-low-vs-high-density"></a>
## 3. Fill Mix & Broadcast Across Matched Flats

- Fill sanitized draining 1020 flats evenly to `1–1.5 in` (`2.5–3.8 cm`) with fresh, dampened peat-lite or buffered coir-vermiculite mix (`pH ~5.7`), tamping corners flat so multicolor seed balls do not pool along tray margins [^umd_microgreens][^psu_growing_microgreens][^murphy_2006_thesis].
- **Seeding rate selection (`15–31.5 g/1020 flat`):** Use `~25–31.5 g/1020 tray` (`~6–8 glomerules/sq in`, matching Johnny's `703DM` `'Bright Lights'` yield trial mean `31.5 g/tray`) under bright lighting and forced-air fans; drop closer to `10–15 g/tray` in unlit cool winter greenhouses (`Penn State` Ruby Red rate) or whenever taller rainbow true leaves need extra airflow [^johnny_yield_trial][^psu_growing_microgreens][^ufl_microgreens].

<a id="cover-burial-and-weighted-cap"></a>
## 4. Burial Cover & Weighted Blackout to Strip Coats

1. Press seeded clusters firmly into damp media with a clean flat block [^johnny_production_pdf].
2. **Cover completely (`3–6 mm` / `1/8–1/4 in`):** Unlike tiny brassicas or mucilaginous herbs sown bare on the surface, UF/IFAS specifically classifies Swiss chard as **"cover best"** — sift a clean `3–6 mm` cap of fine potting mix or fine vermiculite evenly over the clusters and mist gently until damp [^ufl_microgreens][^johnny_production_pdf]. (Wet paper towels can also be draped smoothly and peeled up at day 3–4 to pull loose husks away [^johnny_production_pdf].)
3. **Weighted blackout (`4–5 days`):** Stack a sanitized inverted 1020 flat weighted cleanly with `2–5 lb` (`~1–2 kg`) atop the covered seeds for the first `2–3 days` at `65–75 °F`, then flip/prop to a vented dome for days `3–5` as colorful hypocotyls push evenly through the top-dressing and anchor their roots downward [^usu_microgreens][^johnny_production_pdf]. Multicolor mixes like `'Bright Lights'` may stagger slightly by pigment line — wait until most trays show uniform emerging loops before exposing to light.

<a id="stagger-management-and-bottom-irrigation"></a>
## 5. Lights, Airflow, Bottom Watering & Optional Feed

- Uncover under `16–18 h/day` grow lighting (`<20 mol/m²/day` DLI) with steady horizontal airflow fans once seedlings straighten [^umd_microgreens][^psu_growing_microgreens][^johnny_production_pdf]. Keep temperatures around `65–75 °F` (`UMD 70–75 °F`); avoid sustained heat `>75 °F` (`24 °C`) that invites damping-off [^johnny_production_pdf][^umd_microgreens].
- **Bottom-water strictly** via catch tray (`~150–200 mL` soak, draining excess) whenever trays lighten, keeping leaves and cotyledons dry to suppress damping-off and seed-borne *Cercospora* [^umd_microgreens][^psu_growing_microgreens].
- If using nutrient-free coir or growing slow multicolor trays past day `14` showing pale chlorosis, apply `50–100 ppm N` (`20-10-20` or hydroponic solution) via sub-irrigation rather than foliar misting [^psu_growing_microgreens][^johnny_production_pdf].

[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^johnny_bright_lights]: [Johnny's Selected Seeds: Bright Lights Swiss Chard Seed (703D)](https://www.johnnyseeds.com/vegetables/swiss-chard/bright-lights-swiss-chard-seed-703D.html)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_production_pdf]: [Johnny's Selected Seeds: Microgreens Production Tech Sheet](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf)
[^murphy_2006_thesis]: [Murphy (2006): Greenhouse Production of Microgreens (UDel MS Thesis)](https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content)
