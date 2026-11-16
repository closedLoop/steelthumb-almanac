---
type: Procedure
title: 'Harvest & Postharvest Cilantro Microgreens'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/cilantro-microgreens.md
  claims:
    - id: harv-cilantro-stage-window
      kind: recommendation
      statement: >-
        Harvest cilantro microgreens at 14-28 days from sowing (typically 16-21
        days for split monogerm seed at 18-22 C) when cotyledons are fully
        expanded and the first lacy true leaf is either emerging or just open.
      confidence: high
      quantity:
        property: days_to_harvest
        min: 14
        max: 28
        unit: days
      evidence:
        - source_id: johnnys_chart
          relation: supports
          note: Documents 16-25 days to harvest for Monogerm cilantro microgreens.
        - source_id: usu_microgreens
          relation: supports
          note: Table 1 lists 21-28 days at 72/68 F on coir.
        - source_id: mumms_coriander
          relation: supports
          note: Documents 12-21 day range under favorable home conditions.
    - id: harv-cilantro-dry-cut
      kind: recommendation
      statement: >-
        Withhold tray watering during the final 8-12 hours so shoots harvest
        surface-dry, inspect canopies for any mold patches first, and sever
        stems cleanly ~6 mm (1/4 inch) above the growing medium with sanitized
        shears or a harvest knife so grit and loose hulls stay out of the pack.
      confidence: high
      quantity:
        property: cut_height_above_media
        value: 6
        unit: mm
      evidence:
        - source_id: sproutpeople_cilantro
          relation: supports
          note: Recommends minimizing water 8-12 h prior to cutting.
        - source_id: purdue_home
          relation: supports
          note: Advises cutting ~1/4 inch above soil line with sanitized scissors.
        - source_id: psu_growing_microgreens
          relation: supports
          note: Notes clean dry cutting reduces microbial spoilage in storage.
    - id: harv-cilantro-yield-benchmark
      kind: descriptive
      statement: >-
        Expect noticeably lighter tray biomass than fast brassicas: cool winter
        unlit Penn State trials produced 46.8 g per 12x20 inch tray of
        cilantro microgreens compared with higher-density shoot crops.
      confidence: medium
      quantity:
        property: fresh_yield
        value: 46.8
        unit: g/tray_12x20
      evidence:
        - source_id: psu_growing_microgreens
          relation: supports
          note: Directly reports 46.8 g fresh cut yield per 10-row 12x20 cilantro tray.
    - id: harv-cilantro-cold-unwashed-storage
      kind: recommendation
      statement: >-
        Package cut shoots dry and unwashed in clean clamshells or perforated
        bags at 2-5 C (36-41 F) for 5-14 days of cold shelf life; do not
        pre-wash before refrigeration unless using an approved postharvest
        sanitizing and forced-air spin-drying line.
      confidence: high
      quantity:
        property: storage_temperature
        min: 2
        max: 5
        unit: degC
      evidence:
        - source_id: psu_growing_microgreens
          relation: supports
          note: Shows unwashed dark storage at 41 F (5 C) retains marketable quality 10-14 days vs 2-4 days ambient.
        - source_id: johnnys_8079
          relation: supports
          note: Reports 5-10 day commercial cold shelf life.
        - source_id: purdue_home
          relation: supports
          note: Advises refrigerating unwashed for ~1 week and washing just before consumption.
    - id: harv-cilantro-consumer-rinse-hygiene
      kind: recommendation
      statement: >-
        Rinse harvested cilantro microgreens under cold running potable water
        only immediately before serving, keep away from raw meat preparation
        zones, and discard rather than trimming any tray or pack exhibiting mold
        mycelium or sour sliminess.
      confidence: high
      evidence:
        - source_id: purdue_foodlink
          relation: supports
          note: Instructs rinsing microgreens right before eating and keeping apart from raw meats.
        - source_id: psu_growing_microgreens
          relation: supports
          note: Warns against wet pre-washing at home before refrigerated storage.
sources:
  - id: usu_microgreens
    title: 'Grow Your Own Microgreens - Utah State University Extension'
    resource: 'https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens - Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: purdue_home
    title: 'Grow Microgreens at Home - Purdue Extension'
    resource: 'https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html'
  - id: purdue_foodlink
    title: 'Microgreens FoodLink Safety & Handling - Purdue Extension'
    resource: 'https://extension.purdue.edu/foodlink/food.php?food=microgreens'
  - id: johnnys_8079
    title: 'Microgreens Production Tech Sheet (8079) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf'
  - id: johnnys_chart
    title: 'Microgreens Comparison Chart - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw82bb95b4/assets/information/microgreens-comparison-chart-pdf.pdf'
  - id: mumms_coriander
    title: 'Coriander (Cilantro) Sprouting & Microgreen Guide - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/coriander-cilantro'
  - id: sproutpeople_cilantro
    title: 'Cilantro Micro-Greens Grow Guide - Sproutpeople'
    resource: 'https://sproutpeople.org/products/cilantro-micro-greens'
---

# Harvest & Postharvest Cilantro Microgreens

This harvest and handling procedure applies to [Cilantro Microgreens](../crops/cilantro-microgreens.md) grown cleanly indoors rather than mature field [Cilantro](../crops/cilantro.md). Cross-check water quality and food-contact rules in the [Microgreen Water & Handling Guide](../guides/microgreen-water-and-handling.md).

## 1. Confirm Harvest Readiness (`14-28 Days`)

<a id="harv-cilantro-stage-window"></a>
1. Inspect the tray between **Day 14 and Day 28** after sowing (`~16-21 d` for warm indoor split-monogerm stands; up to `28 d` for cooler whole-seed lots)[^johnnys_chart][^usu_microgreens][^mumms_coriander].
2. Harvest when bright green cotyledons are fully spread and most stems are showing emerging or newly unfolded lacy first true leaves—giving stronger classic cilantro aroma than bare hypocotyls without losing tender stem crunch.
3. Shake or gently brush off any remaining loose dry half-hulls prior to cutting; avoid tearing attached hulls off live shoots.

## 2. Pre-Cut Drying & Clean Severing

<a id="harv-cilantro-dry-cut"></a>
<a id="harv-cilantro-yield-benchmark"></a>
1. Hold off bottom watering during the final **`8-12 hours`** so foliage is completely dry on the surface at cutting[^sproutpeople_cilantro].
2. Visually inspect soil edges and stems first: if localized white/grey/olive cobwebby mold or wet soft-rot damping-off pockets appear, do **not** harvest into food packs—discard compromised patches or the whole tray cleanly.
3. Sanitize sharp scissors or a stainless harvest knife. Hold stems gently upright by the top canopy and clip **`~6 mm` (`1/4 in`) above the coir/media line** so growing medium and fallen seed coats stay in the tray[^purdue_home][^psu_growing_microgreens].
4. Weigh fresh output per tray to track lot vigor (`~46.8 g` recorded in cool unlit PSU `12x20` winter trials; brighter lighted monogerm runs vary with spacing)[^psu_growing_microgreens].

## 3. Unwashed Cold Storage & Pre-Serving Wash

<a id="harv-cilantro-cold-unwashed-storage"></a>
<a id="harv-cilantro-consumer-rinse-hygiene"></a>
1. Pack dry cut cilantro shoots loosely into clean vented clamshells or perforated food-grade bags lined lightly with dry towel if needed; chill promptly to **`2-5 C` (`36-41 F`)** in the dark[^psu_growing_microgreens][^johnnys_8079].
2. **Do not wash prior to storage** in home or small-scale workflows: surface moisture accelerates mushy bacterial breakdown (`2-4 d` ambient vs **`5-14 d`** cool dark unwashed shelf life)[^psu_growing_microgreens][^purdue_home].
3. Immediately before raw culinary plating (tacos, garnishes, salsas, finishing warm dishes after cooking), rinse shoots in a clean colander under cold running potable water and drain gently; keep microgreen harvest shears, totes, and wash colanders strictly separated from raw meat surfaces[^purdue_foodlink].

## 4. End-of-Cycle Cleanup

Dump spent coir/vermiculite roots immediately onto outdoor compost—never back onto indoor seed trays—and wash and sanitize propagation trays before starting the next crop[^psu_growing_microgreens].

## Footnotes

[^usu_microgreens]: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
[^psu_growing_microgreens]: https://extension.psu.edu/growing-microgreens
[^purdue_home]: https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html
[^purdue_foodlink]: https://extension.purdue.edu/foodlink/food.php?food=microgreens
[^johnnys_8079]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnnys_chart]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw82bb95b4/assets/information/microgreens-comparison-chart-pdf.pdf
[^mumms_coriander]: https://sprouting.com/products/coriander-cilantro
[^sproutpeople_cilantro]: https://sproutpeople.org/products/cilantro-micro-greens
