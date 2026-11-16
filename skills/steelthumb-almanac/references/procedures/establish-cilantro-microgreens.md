---
type: Procedure
title: 'Establish Cilantro Microgreens (Trays, Thin Cap & Germination Weights)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/cilantro-microgreens.md
  claims:
    - id: est-cilantro-tray-sanitation
      kind: recommendation
      statement: >-
        Clean and sanitize reuse trays, fill with 2.5-3.8 cm (1-1.5 inch) of
        fresh pre-moistened coconut coir or fine soilless mix (~2 qt per 1020
        tray), and never reuse substrate between cilantro microgreen cycles.
      confidence: high
      quantity:
        property: substrate_depth
        min: 2.5
        max: 3.8
        unit: cm
      evidence:
        - source_id: usu_microgreens
          relation: supports
          note: Recommends 2 qt pre-moistened coir per 1020 tray with solid catch tray underneath.
        - source_id: johnnys_8079
          relation: supports
          note: Specifies 1-1.5 inch sterile potting mix depth in clean 1020 trays.
        - source_id: psu_growing_microgreens
          relation: supports
          note: Explicitly instructs never reusing potting media due to damping-off pathogens.
    - id: est-cilantro-seed-prep-decision
      kind: recommendation
      statement: >-
        Prefer split monogerm untreated coriander seed dry-sown directly onto
        damp coir; if using intact whole schizocarps, apply a brief 4-hour soak
        (or overnight rinse-soak for very dry lots) and drain thoroughly before
        scattering so seeds separate cleanly without rot.
      confidence: high
      quantity:
        property: whole_seed_presoak_hours
        min: 0
        max: 12
        unit: h
      evidence:
        - source_id: johnnys_3446m
          relation: supports
          note: Split monogerm seed improves coat shedding and speeds emergence ~1 day without soak clutter.
        - source_id: usu_microgreens
          relation: supports
          note: Lists presoak "no" when covered and weighted on moist coir.
        - source_id: mumms_coriander
          relation: supports
          note: Uses a 4 h presoak on split seed.
        - source_id: psu_home_microgreens
          relation: supports
          note: Describes 8-12 h overnight rinse-soak for hard-shelled microgreen seeds.
    - id: est-cilantro-sow-cap-weight
      kind: recommendation
      statement: >-
        Sow 10-28 g per 1020 tray evenly across leveled damp media, cover
        thinly with 3-6 mm (1/8-1/4 inch) moist coir or finely sifted
        vermiculite, mist gently, and weight with 0.9-2.3 kg (2-5 lb) over an
        inverted flat for 4-14 days until shoots lift the lid cleanly.
      confidence: high
      quantity:
        property: media_cap_thickness
        min: 3
        max: 6
        unit: mm
      evidence:
        - source_id: usu_microgreens
          relation: supports
          note: Uses 28 g / 1020, 2-5 lb weights, and 7-14 day covered germination on coir.
        - source_id: psu_growing_microgreens
          relation: supports
          note: Uses 10-15 g / 12x20 tray plus thin media/vermiculite top layer for even moisture.
        - source_id: johnnys_8079
          relation: supports
          note: Uses wet paper towel, finely sifted vermiculite, or inverted flat to hold moisture against hulls.
    - id: est-cilantro-uncover-airflow
      kind: recommendation
      statement: >-
        Move trays into 16-18 h/day indoor light once vigorous hooked stems
        push up the weighted tray, maintain 18-22 C (65-72 F) ambient air (never
        above 24 C / 75 F), transition to bottom watering only, and run gentle
        horizontal fan airflow.
      confidence: high
      quantity:
        property: growing_temperature
        min: 18
        max: 22
        unit: degC
      evidence:
        - source_id: johnnys_8079
          relation: supports
          note: Cautions temps >75 F (24 C) depress germination and worsen disease; specifies horizontal fans.
        - source_id: usu_microgreens
          relation: supports
          note: Uses 18/6 h light schedule and 72 F day / 68 F night post-blackout.
        - source_id: psu_growing_microgreens
          relation: supports
          note: Switches to bottom watering once roots establish to keep canopies dry.
    - id: est-cilantro-stuck-hull-diagnostic
      kind: recommendation
      statement: >-
        When cotyledons emerge holding tight spherical mericarp shells, keep
        exposed hulls soft with light humidity or targeted cover weighting for
        1-2 days rather than tearing dry shells off fragile cotyledons; check
        fuzzy white growth carefully to confirm uniform odorless root hairs
        rather than fungal mold before discarding.
      confidence: medium
      evidence:
        - source_id: psu_home_microgreens
          relation: supports
          note: Uses weights/moisture to help detach hard seed coats naturally.
        - source_id: purdue_home
          relation: supports
          note: Distinguishes normal harmless root fuzz from spreading pathogenic tray mold.
sources:
  - id: usu_microgreens
    title: 'Grow Your Own Microgreens - Utah State University Extension'
    resource: 'https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens - Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: psu_home_microgreens
    title: 'A Step-By-Step Guide for Growing Microgreens at Home - Penn State Extension'
    resource: 'https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home'
  - id: purdue_home
    title: 'Grow Microgreens at Home - Purdue Extension'
    resource: 'https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html'
  - id: johnnys_8079
    title: 'Microgreens Production Tech Sheet (8079) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf'
  - id: johnnys_3446m
    title: 'Cilantro, Monogerm Microgreen Seed (3446M) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/cilantro-monogerm-microgreen-seed-3446M.html'
  - id: mumms_coriander
    title: 'Coriander (Cilantro) Sprouting & Microgreen Guide - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/coriander-cilantro'
---

# Establish Cilantro Microgreens (Trays, Thin Cap & Germination Weights)

This procedure applies to [Cilantro Microgreens](../crops/cilantro-microgreens.md) grown as short-cycle indoor shoots in [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md), under potable sanitation standards in the [Microgreen Water & Handling Guide](../guides/microgreen-water-and-handling.md).

## 1. Prepare Clean Trays & Fresh Substrate

<a id="est-cilantro-tray-sanitation"></a>
1. Wash and sanitize one drained propagation tray (`10x20` or `10x10`) and one solid bottom catch tray; discard all debris from previous crops[^psu_growing_microgreens].
2. Fill the drained tray with **`2.5-3.8 cm` (`1-1.5 in`)** of fresh, fine-textured soilless media such as pre-moistened coconut coir (`~2 qt` per `1020` tray) or peat-vermiculite seed-starting mix[^usu_microgreens][^johnnys_8079]. Never reuse potting mix between cilantro runs because its `14-28 day` tray cycle heightens *Pythium* damping-off risk[^psu_growing_microgreens].
3. Level and gently tamp the damp substrate so seed sits evenly without sinking into deep pockets.

## 2. Choose Seed Form & Optional Presoak

<a id="est-cilantro-seed-prep-decision"></a>
1. **Preferred — Split (Monogerm) dry-sow:** Select untreated split/monogerm *Coriandrum sativum* seed so each unit holds one embryo with cracked pericarp seams; scatter dry directly onto moistened coir (`presoak: no`) to avoid sticky clumping[^johnnys_3446m][^usu_microgreens].
2. **Optional — Whole schizocarp presoak:** If using unsplit whole coriander seed with stubborn round coats, soak `4 h` (`8-12 h` maximum in cool clean water with an intermediate rinse) and drain until surface-free of pooling water right before sowing[^mumms_coriander][^psu_home_microgreens].

## 3. Sow, Apply Thin Media Cap & Weight Trays

<a id="est-cilantro-sow-cap-weight"></a>
1. Broadcast **`10-28 g` per `1020` tray** uniformly across the tray surface (`10-15 g` where humidity runs high and airflow is limited; up to `28 g` in dry low-RH indoor setups with brisk horizontal fans)[^psu_growing_microgreens][^usu_microgreens]. Press seeds lightly into the moist bed.
2. Sprinkle a thin **`3-6 mm` (`1/8-1/4 in`)** top cap of moist coir, fine soilless mix, or finely sifted vermiculite over the seeds (alternatively lay damp paper towel under an inverted tray lid) so tough spherical seed coats stay continuously pliable[^psu_growing_microgreens][^johnnys_8079].
3. Mist gently with potable water, nest an empty solid flat on top of the tray, and set **`0.9-2.3 kg` (`2-5 lb`)** of clean evenly distributed weight on top for **`4-14 days`** (`~4-7 d` for warm monogerm lots; up to `10-14 d` cool whole seed)[^usu_microgreens][^mumms_coriander]. Keep surface media damp without waterlogging.

## 4. Uncover, Light, Bottom-Water & Ventilate

<a id="est-cilantro-uncover-airflow"></a>
1. Remove weights and flip off the cover tray as soon as vigorous pale hooked shoots push against the lid across most of the tray[^usu_microgreens][^johnnys_8079]. Keep trays sheltered from hot sun (`18-22 C` / `65-72 F`; avoid ambient air `>24 C` / `75 F`)[^johnnys_8079].
2. Place under bright overhead LEDs (`16-18 h/day`, `DLI <20 mol/m^2/d`) within hours of uncovering so stems green up compactly instead of stretching leggy[^usu_microgreens][^psu_growing_microgreens].
3. Switch to **bottom watering** by pouring clean water into the solid bottom tray and draining off excess after `10-15 min` so roots stay aerated and stems remain dry[^psu_growing_microgreens]. Run gentle horizontal airflow across canopies to hold relative humidity near `45-55%`[^johnnys_8079][^purdue_home].

## 5. Early Diagnostic Checks (Days 4-14)

<a id="est-cilantro-stuck-hull-diagnostic"></a>
- **Trapped round hulls ("helmet heads"):** If cotyledons rise clamped inside dry round mericarp shells, lightly mist hulls at morning light-on and loosely rest an un-weighted blackout dome for `12-24 h` to soften pericarp hinges rather than pulling by hand[^psu_home_microgreens].
- **Root fuzz vs mold:** Uniform bright-white translucent filaments radiating directly along exposed root tips near tray edges are normal absorbent **root hairs** that flatten when watered; webby, musty-smelling grey/white/olive mycelium climbing stems or blanketing floating hulls is true **mold**, requiring tray removal and tighter density/airflow on the next batch[^purdue_home].

## Footnotes

[^usu_microgreens]: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
[^psu_growing_microgreens]: https://extension.psu.edu/growing-microgreens
[^psu_home_microgreens]: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^purdue_home]: https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html
[^johnnys_8079]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnnys_3446m]: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/cilantro-monogerm-microgreen-seed-3446M.html
[^mumms_coriander]: https://sprouting.com/products/coriander-cilantro
