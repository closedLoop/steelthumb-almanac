---
type: Procedure
title: 'Establish Culinary Wheatgrass (Pre-Sprout Tail, Dense Mat & Airflow Mold Control)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/wheatgrass-culinary.md
  claims:
    - id: est-wheatgrass-presoak-tail
      kind: recommendation
      statement: >-
        Soak untreated pathogen-tested hard red winter wheatberries in cool
        15-21 C (60-70 F) potable water for 8-12 hours, then drain and rinse
        every 8-12 hours for 1-2 cycles until uniform 2-3 mm (1/16-1/8 inch)
        sprout tails appear prior to tray spreading.
      confidence: high
      quantity:
        property: soak_duration
        min: 8
        max: 12
        unit: h
      evidence:
        - source_id: sproutpeople_wheatgrass
          relation: supports
          note: Pre-sprouts 8-12 h soak + 1-2 rinse/drain cycles until 1/16-1/8 inch root tails form.
        - source_id: mumms_wheat
          relation: supports
          note: Recommends 8-12 h soak followed by drained sprouting before tray planting.
        - source_id: johnny_8222
          relation: qualifies
          note: Notes 8-24 h presoak ahead of shoot tray seeding.
    - id: est-wheatgrass-dense-tray-spread
      kind: recommendation
      statement: >-
        Spread sprouted wheat evenly one kernel layer deep (~275-550 g dry
        weight equivalent, ~1.5-3 cups per 1020 tray, keeping <=2 cups where
        indoor humidity exceeds 55%) over 2.5-5 cm of fresh damp soilless mix
        or coir in drained propagation trays without overlapping mounds.
      confidence: high
      quantity:
        property: substrate_depth
        min: 2.5
        max: 5.0
        unit: cm
      evidence:
        - source_id: mumms_wheat
          relation: supports
          note: Uses 1.5 cups (~275 g) per 11x21 tray cleanly spaced to limit grain crowding.
        - source_id: sproutpeople_wheatgrass
          relation: qualifies
          note: Covers 2-4 cups per 10x20 tray while warning excessive thickness traps heat and causes mold fuzzies.
        - source_id: johnny_8222
          relation: supports
          note: Uses fresh potting mix in drained 1020 trays nested over solid catch flats.
    - id: est-wheatgrass-vented-blackout-airflow
      kind: recommendation
      statement: >-
        Cover seeded grain trays for 2-5 days using a slotted/perforated cover
        or nested flat (avoiding airtight heat traps), then uncover into
        shaded bright indoor light at 15-21 C (60-70 F) with continuous gentle
        fan airflow, complete tray drainage, and bottom-only watering.
      confidence: high
      quantity:
        property: blackout_duration
        min: 2
        max: 5
        unit: days
      evidence:
        - source_id: sproutpeople_wheatgrass
          relation: supports
          note: Specifies vented/holed lid 3-5 days to 1-2 inches, cool ~60-70 F shade, and strong airflow against mold.
        - source_id: johnny_8222
          relation: supports
          note: Specifies 2-3 days weighted/nested germination followed by horizontal airflow fans and bottom watering.
    - id: est-wheatgrass-mold-triage
      kind: recommendation
      statement: >-
        Inspect exposed tray margins daily to confirm uniform white root fuzz
        originates strictly from roots (normal root hairs) rather than webby,
        musty grey/green mold spanning grain kernels; discard mold-colonized
        trays immediately and thin density on subsequent runs.
      confidence: high
      evidence:
        - source_id: mumms_faqs
          relation: supports
          note: Differentiates normal white root hairs flattening upon misting from foul colored grain mold.
        - source_id: microgreenmanager_root_mold
          relation: supports
          note: Contrasts uniform odorless root hairs against clumping colored mold thriving above 55% RH.
        - source_id: sproutpeople_wheatgrass
          relation: supports
          note: Advises dropping seed rate and raising fan circulation whenever mold fuzzies appear.
sources:
  - id: johnny_8222
    title: 'Instructions for Growing Shoots (8222) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf'
  - id: johnny_2162
    title: 'Wheat, Hard Red Winter Organic Sprout Seed (2162) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/vegetables/sprouts/wheat-hard-red-winter-organic-sprouting-seeds-2162.html'
  - id: sproutpeople_wheatgrass
    title: 'Wheatgrass Grow Guide - Sproutpeople'
    resource: 'https://sproutpeople.org/products/wheatgrass'
  - id: mumms_wheat
    title: 'Wheat, Hard Red Winter Sprouting & Grass Guide - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/wheat-hard-red-winter'
  - id: mumms_faqs
    title: 'Sprouting & Root Hairs vs Mold FAQs - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/pages/faqs'
  - id: microgreenmanager_root_mold
    title: 'Root Hairs vs Mold on Microgreens (Commercial Diagnostic Guide) - Microgreen Manager'
    resource: 'https://microgreenmanager.com/blog/root-hairs-vs-mold-microgreens'
---

# Establish Culinary Wheatgrass (Pre-Sprout Tail, Dense Mat & Airflow Mold Control)

This procedure applies to [Culinary Wheatgrass](../crops/wheatgrass-culinary.md) cultivated indoors in clean shallow trays ([Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md)) using potable rinse standards ([Microgreen Water & Handling](../guides/microgreen-water-and-handling.md)), strictly distinct from mature grain [Bread Wheat](../crops/bread-wheat.md).

## 1. Pre-Soak & Rinse to a Short Sprout Tail

<a id="est-wheatgrass-presoak-tail"></a>
1. Measure untreated, pathogen-tested hard red winter wheatberries (`2162`/`Turkey Red`/`Scout 66`; `~275-400 g` per `1020` tray) and rinse dust/chaff in cold running potable water[^johnny_2162][^sproutpeople_wheatgrass].
2. Submerge berries cleanly in cool `15-21 C` (`60-70 F`) water for **`8-12 hours`** (`never stagnant >24 h` warm water)[^sproutpeople_wheatgrass][^mumms_wheat][^johnny_8222].
3. Drain thoroughly into a clean jar or mesh sprouter, then rinse and drain cleanly **every `8-12 h` for `1-2 cycles`** until crisp **`2-3 mm` (`1/16-1/8 in`) white root tails** crack out across `>90%` of kernels[^sproutpeople_wheatgrass][^mumms_wheat]. Discard any split sour or floating ungerminated kernels during the final rinse.

## 2. Spread Pre-Sprouted Mats on Clean Moist Media

<a id="est-wheatgrass-dense-tray-spread"></a>
1. Fill sanitized drained `10x20` propagation trays with **`2.5-5 cm` (`1-2 in`)** of fresh pre-moistened, unfertilized coconut coir or clean potting mix nested over a solid catch tray[^johnny_8222][^sproutpeople_wheatgrass]. Never reuse previous grass root mats.
2. Broadcast pre-sprouted wheat evenly in a tight **single-berry carpet** (`~1.5-2 cups` / `~275-375 g` dry-equivalent in damp kitchens; up to `2-4 cups` only with brisk continuous fan circulation)—avoid piling kernels two or three layers deep, which generates core fermentation heat and mold[^mumms_wheat][^sproutpeople_wheatgrass]. Gently press kernels into the surface coir.

## 3. Vented Blackout, Cool Shade & Fan Airflow

<a id="est-wheatgrass-vented-blackout-airflow"></a>
1. Cover with a **holed/slotted cover dome or light nested tray for `2-5 days`** (`2-3 d` nested weighted contact per Johnny's shoots; `3-5 d` holed tented cover until blades reach `1-2 in` per Sproutpeople) so roots lock firmly into the coir without suffocating warm respiration heat[^johnny_8222][^sproutpeople_wheatgrass]. Keep trays away from hot direct sunlight or stagnant warm shelves (`target 15-21 C / 60-70 F`).
2. Remove covers as blades green up, switch exclusively to **bottom watering** (draining unabsorbed tray runoff cleanly after `10-15 min`), and aim a gentle **horizontal airflow fan** continuously across the grain carpet (`~45-55% RH`)[^johnny_8222][^sproutpeople_wheatgrass].

## 4. Daily Grain-Mat Diagnostic Check

<a id="est-wheatgrass-mold-triage"></a>
1. Inspect kernel interfaces and bottom margins before each watering:
   - **Normal root hairs:** Fine bright-white bristle fuzz radiating symmetrically off clean emerging roots along dry coir gaps; odorless; vanishes smoothly under misting[^mumms_faqs][^microgreenmanager_root_mold].
   - **Grain mold ("fuzzies"/webbing):** Patchy off-white, grey, powdery green, or bluish mycelium bridging *between kernels and stem collars* accompanied by damp earthy/musty odor -> **do not rinse and serve**; compost the entire contaminated mat, sanitize trays, and reduce next sowing density by `25-30%` while boosting fan flow[^mumms_faqs][^sproutpeople_wheatgrass][^microgreenmanager_root_mold].

## Footnotes

[^johnny_8222]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
[^johnny_2162]: https://www.johnnyseeds.com/vegetables/sprouts/wheat-hard-red-winter-organic-sprouting-seeds-2162.html
[^sproutpeople_wheatgrass]: https://sproutpeople.org/products/wheatgrass
[^mumms_wheat]: https://sprouting.com/products/wheat-hard-red-winter
[^mumms_faqs]: https://sprouting.com/pages/faqs
[^microgreenmanager_root_mold]: https://microgreenmanager.com/blog/root-hairs-vs-mold-microgreens
