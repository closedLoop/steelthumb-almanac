---
type: Procedure
title: 'Establish Culinary Barleygrass (Hull Choice, Sprout-Tail & Cool Airflow vs Fusarium)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/barleygrass-culinary.md
  claims:
    - id: est-barleygrass-seed-selection
      kind: recommendation
      statement: >-
        Choose untreated whole hull-on food-grade barley rather than hulless
        barley for dense grass trays whenever available, because intact outer
        hulls protect embryos against mechanical cracking and damping-off;
        reserve hulless barley only for tested high-germination batches handled
        gently at sparse spacing.
      confidence: high
      evidence:
        - source_id: vce_424_022
          relation: supports
          note: Demonstrates exposed germ cracking and viability loss in threshed hulless barley.
        - source_id: mumms_barley_hulless
          relation: supports
          note: Advises hulless barley for short sprouts rather than dense grass trays.
        - source_id: mumms_barley_hull
          relation: supports
          note: Recommends whole hull-on barley for 8-10 day barleygrass flats.
    - id: est-barleygrass-presoak-tail
      kind: recommendation
      statement: >-
        Soak rinsed barley 6-12 hours in cool water (<=21 C / 70 F), then drain
        and rinse 1-2 times every 8-12 hours until a 2-3 mm (1/16-1/8 inch)
        white root tail breaks free so pre-germinated seeds establish rapidly
        across trays.
      confidence: high
      quantity:
        property: soak_duration
        min: 6
        max: 12
        unit: h
      evidence:
        - source_id: sproutpeople_barley
          relation: supports
          note: Prescribes 8-12 h cool soak + 1-2 rinse/drain cycles every 8-12 h until 1/16-1/8 inch root tails show.
        - source_id: mumms_barley_hull
          relation: supports
          note: Specifies 6-12 h soak followed by drained sprouting prior to sowing flats.
    - id: est-barleygrass-spread-density
      kind: recommendation
      statement: >-
        Spread sprouted barley evenly one kernel deep (~1.5-2.5 cups dry-seed
        equivalent, or up to 3-4 cups per 1020 tray solely under strong fan
        circulation) across 2.5-5 cm of fresh unfertilized damp coir or clean
        soilless mix, never using heavy-metal garden soil or excess-nitrate
        composts.
      confidence: high
      quantity:
        property: substrate_depth
        min: 2.5
        max: 5.0
        unit: cm
      evidence:
        - source_id: mumms_barley_hull
          relation: supports
          note: Uses conservative 1.5 cups per 11x21 tray to keep grain mats aerated.
        - source_id: sproutpeople_barley
          relation: qualifies
          note: Cites 2-4 cups per 10x20 tray while requiring density reduction whenever mold fuzzies develop.
        - source_id: pmc13304514_rzeski
          relation: supports
          note: Cautions barley leaves hyper-accumulate soil heavy metals and nitrate under contaminated or over-fertilized substrates.
        - source_id: johnny_8222
          relation: supports
          note: Uses clean potting mix in drained propagation trays nested over solid catch flats.
    - id: est-barleygrass-cool-ventilation-fusarium
      kind: recommendation
      statement: >-
        Cover seeded barley trays with a holed/slotted dome for 3-5 days to
        1-2 inch height, then keep air cool-to-moderate (<=21 C / 70 F) at
        45-55% RH with steady horizontal fan airflow and bottom-only watering;
        discard any mat exhibiting webby mycelium or musty 3-Octanone mold odor.
      confidence: high
      quantity:
        property: ambient_temp_ceiling
        value: 21
        unit: degC
      evidence:
        - source_id: pmc12312696_kong
          relation: supports
          note: Shows Fusarium cerealis, Alternaria, and 3-Octanone volatile spoilage escalate rapidly under warm 22 C / 85% RH indoor grain incubation.
        - source_id: sproutpeople_barley
          relation: supports
          note: Specifies holed lid 3-5 days, <=70 F temperature ceiling, full drainage, and airflow against fuzzies.
        - source_id: mumms_faqs
          relation: supports
          note: Requires discarding trays with foul colored mold while sparing healthy dry root hairs.
sources:
  - id: vce_424_022
    title: 'Growing Hulless Barley in the Mid-Atlantic (424-022) - Virginia Cooperative Extension'
    resource: 'https://www.pubs.ext.vt.edu/424/424-022/424-022.html'
  - id: mumms_barley_hull
    title: 'Barley, Hulls On Grass & Sprouting Guide - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/barley-hulls-on'
  - id: mumms_barley_hulless
    title: 'Barley, Hulless Guidance - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/barley-hulless'
  - id: mumms_faqs
    title: 'Sprouting & Root Hairs vs Mold FAQs - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/pages/faqs'
  - id: sproutpeople_barley
    title: 'Barley Grass Grow Guide - Sproutpeople'
    resource: 'https://sproutpeople.org/products/barley-grass'
  - id: pmc12312696_kong
    title: 'Tracking and Treating Fungal Contamination in Indoor-Growing Barley Sprouts - Kong et al. (2025)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12312696/'
  - id: pmc13304514_rzeski
    title: 'Young Barley (Hordeum vulgare L.) Preparations: Phytochemistry to Clinical Relevance - Rzeski & Rzeska (2026)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13304514/'
  - id: johnny_8222
    title: 'Instructions for Growing Shoots (8222) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf'
---

# Establish Culinary Barleygrass (Hull Choice, Sprout-Tail & Cool Airflow vs Fusarium)

This procedure applies to [Culinary Barleygrass](../crops/barleygrass-culinary.md) produced cleanly in [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md) under potable rinse discipline ([Microgreen Water & Handling](../guides/microgreen-water-and-handling.md)), strictly separate from field grain [Barley](../crops/barley.md).

## 1. Select Intact Seed Grade

<a id="est-barleygrass-seed-selection"></a>
1. Purchase **untreated food-grade whole hull-on barley** packaged for sprouting/microgreens whenever possible (`free of field seed treatments`). Outer hulls guard cereal germs from mechanical bruising so stands emerge evenly with minimal dead-seed rot[^vce_424_022][^mumms_barley_hull].
2. Avoid typical hulled-grain mill stock or mechanically scarred **hulless** barley unless germination-tested at `>90%` and rinsed delicately—hulless kernels lack protective lemma/palea armor around their exposed embryos[^vce_424_022][^mumms_barley_hulless].

## 2. Pre-Soak & Rinse to a Sprout Tail (`1/16-1/8 in`)

<a id="est-barleygrass-presoak-tail"></a>
1. Rinse raw barley thoroughly in cool potable running water to clear chaff and dust.
2. Soak in abundant cool water (`<=21 C` / `70 F`) for **`6-12 hours`** (`8-12 h` standard)[^sproutpeople_barley][^mumms_barley_hull].
3. Drain thoroughly and perform **`1-2` cool water rinse-drain cycles every `8-12 h`** (`~16-24 h` total jar phase) until crisp **`2-3 mm` (`1/16-1/8 in`) white sprout tails** appear across kernels[^sproutpeople_barley].

## 3. Spread Pure Substrate Mats at Controlled Density

<a id="est-barleygrass-spread-density"></a>
1. Fill sanitized drained `10x20` trays with **`2.5-5 cm` (`1-2 in`)** of fresh pre-moistened coconut coir or clean unfertilized soilless seed mix over solid catch pans[^johnny_8222]. Avoid uncomposted high-nitrogen fertilizers or urban yard soils that elevate foliage nitrate or trace heavy metals[^pmc13304514_rzeski].
2. Distribute pre-sprouted barley evenly one grain thick (**`~1.5-2.5 cups` dry equivalent / `1020` tray** in standard indoor spaces, up to `2-4 cups` solely where cool active air exchange prevails)[^mumms_barley_hull][^sproutpeople_barley]. Do **not** mound seeds into multi-grain pockets that trap core warmth.

## 4. Vented Blackout, Cool Air & *Fusarium* Mold Prevention

<a id="est-barleygrass-cool-ventilation-fusarium"></a>
1. Top trays for **`3-5 days`** with a **holed/vented blackout lid** until sturdy pale shoots reach **`2.5-5 cm` (`1-2 in`)**; avoid airtight domes that lock grain respiration heat inside[^sproutpeople_barley].
2. Keep uncovered greening trays in shaded moderate indoor light at **cool-to-moderate temperatures `<=21 C` (`70 F`)** and **`45-55% RH`** with steady gentle **horizontal fan airflow** across the blades[^sproutpeople_barley][^pmc12312696_kong]. Controlled trials prove warm `22 C` / `85% RH` stagnant barley trays rapidly multiply seed-borne ***Fusarium cerealis*** and fungal volatiles (`3-Octanone`) by Day 8[^pmc12312696_kong].
3. Bottom-water cleanly into catch trays and dump unabsorbed drainage within `10-15 min`. Visually inspect roots vs kernels daily: clean bright-white hair tufts strictly along thirsty roots flatten upon watering, whereas cobwebby white/pink/grey hull-bridging mycelium with musty odor requires composting the whole tray cleanly and cutting next seed density[^mumms_faqs][^pmc12312696_kong].

## Footnotes

[^vce_424_022]: https://www.pubs.ext.vt.edu/424/424-022/424-022.html
[^mumms_barley_hull]: https://sprouting.com/products/barley-hulls-on
[^mumms_barley_hulless]: https://sprouting.com/products/barley-hulless
[^mumms_faqs]: https://sprouting.com/pages/faqs
[^sproutpeople_barley]: https://sproutpeople.org/products/barley-grass
[^pmc12312696_kong]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12312696/
[^pmc13304514_rzeski]: https://pmc.ncbi.nlm.nih.gov/articles/PMC13304514/
[^johnny_8222]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
