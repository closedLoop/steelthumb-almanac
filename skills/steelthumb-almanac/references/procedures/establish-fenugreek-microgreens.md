---
type: Procedure
title: 'Establish Fenugreek Microgreens (Brief Soak, Clean Rinse & Weighted Blackout)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/fenugreek-microgreens.md
  claims:
    - id: est-fenugreek-soak-and-rinse
      kind: recommendation
      statement: >-
        Soak untreated pathogen-tested fenugreek seed in abundant clean cool
        water for 4-8 hours (12 h hard ceiling; or sow dry on very damp
        media), then rinse repeatedly in a clean colander and drain thoroughly
        to strip sticky galactomannan mucilage without inducing soaking hypoxia.
      confidence: high
      quantity:
        property: soak_duration
        min: 4
        max: 8
        unit: h
      evidence:
        - source_id: demirci_2025
          relation: supports
          note: Proves 0-12 h presoak maximizes shoot/root growth while >=24 h cuts germination via anoxia.
        - source_id: mumms_fenugreek
          relation: supports
          note: Instructs 6-12 h soak followed by thorough clean water rinsing before spreading.
        - source_id: seedmart_fenugreek
          relation: supports
          note: Notes optional 4-6 h soak + thorough drain or direct sowing onto uniformly damp mix.
        - source_id: johnnys_2870
          relation: supports
          note: Uses organic seed lots tested negative for E. coli O157 and Salmonella.
    - id: est-fenugreek-media-and-seeding
      kind: recommendation
      statement: >-
        Spread fresh pre-moistened clean unfertilized coco coir or fine seed
        mix 2-3.8 cm deep in sanitized drained trays, sow 15-25 g per 1020 tray
        in a non-overlapping single layer (favoring 15 g in humid spaces), and
        press lightly into damp substrate without burying deeply.
      confidence: medium
      quantity:
        property: seeding_rate
        min: 15
        max: 25
        unit: g/tray_1020
      evidence:
        - source_id: seedmart_fenugreek
          relation: supports
          note: Recommends ~15 g / 1020 tray (7-8 g / 10x10") on 2-3 cm damp coco coir or mix with gentle pressing.
        - source_id: mumms_fenugreek
          relation: supports
          note: Specifies single non-overlapping layer over 3/4-1.5 inch damp potting soil.
        - source_id: urbanharvest_fenugreek
          relation: qualifies
          note: Documents 25 g / 1020 cocopeat trial peak vs 30 g overcrowding and high nitrate on vermicompost.
    - id: est-fenugreek-blackout-protocol
      kind: recommendation
      statement: >-
        Cover trays with an inverted blackout dome or lightly weighted flat for
        2-3 days (up to 4-5 days if cool) at 18-24 C until white taproots peg
        firmly into the coir and hypocotyls stand evenly, avoiding excessive
        crushing weights over swollen mucilaginous seeds.
      confidence: high
      quantity:
        property: blackout_days
        min: 2
        max: 3
        unit: days
      evidence:
        - source_id: seedmart_fenugreek
          relation: supports
          note: Recommends 2-4 day dark cover and explicitly notes heavy weights are not necessary.
        - source_id: pmc12546169_jambor
          relation: supports
          note: Uses 3 days darkness after 6 h soak prior to lighting.
        - source_id: mumms_fenugreek
          relation: supports
          note: Stacks/weights covered trays 3-5 days before exposing to light.
    - id: est-fenugreek-light-airflow-watering
      kind: recommendation
      statement: >-
        Move uncovered trays under 16/8 h indoor grow lights at 18-24 C
        (65-75 F) and 45-55% RH with gentle horizontal airflow; water strictly
        from the bottom catch tray and empty standing runoff so swollen seed
        coats never rot in pools.
      confidence: high
      quantity:
        property: photoperiod_hours
        value: 16
        unit: h/day
      evidence:
        - source_id: pmc12546169_jambor
          relation: supports
          note: Controlled trial ran 22-24 C, 45-50% RH, and 16/8 h photoperiod.
        - source_id: seedmart_fenugreek
          relation: supports
          note: Transitions to bottom watering + airflow at 18-24 C while avoiding standing water.
        - source_id: johnnys_8079
          relation: supports
          note: Recommends horizontal airflow fans and 65-75 F ceiling against fungal damping-off.
sources:
  - id: johnnys_8079
    title: 'Microgreens Production Tech Sheet (8079) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf'
  - id: johnnys_2870
    title: 'Fenugreek Organic Sprouting Seeds (2870) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/vegetables/sprouts/fenugreek-organic-sprouting-seeds-2870.html'
  - id: mumms_fenugreek
    title: 'Fenugreek Sprouting & Microgreen Guide - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/fenugreek'
  - id: seedmart_fenugreek
    title: 'How to Grow Fenugreek Microgreens - Seedmart Australia'
    resource: 'https://seedmart.com.au/how-to-grow-fenugreek-microgreens/'
  - id: urbanharvest_fenugreek
    title: 'Fenugreek Microgreens Research Summary - Urban Harvest Lab'
    resource: 'https://urbanharvestlab.com/blog/microgreens/fenugreek-microgreens/'
  - id: demirci_2025
    title: 'Effect of Different Pre-Soaking Durations on Fenugreek Microgreens - Demirci, Dogan & Emsen (2025)'
    resource: 'https://as-proceeding.com/index.php/ijanser/article/download/2460/2407/4708'
  - id: pmc12546169_jambor
    title: 'Phytonutrients, antioxidant properties and cellular effects of Trigonella foenum-graecum microgreens - Jambor et al. (2025)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12546169/'
---

# Establish Fenugreek Microgreens (Brief Soak, Clean Rinse & Weighted Blackout)

This procedure applies to [Fenugreek Microgreens](../crops/fenugreek-microgreens.md) grown as clean indoor tray shoots ([Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md)) following potable sanitation practices in [Microgreen Water & Handling](../guides/microgreen-water-and-handling.md).

## 1. Hydrate Briefly & Rinse Off Mucilage

<a id="est-fenugreek-soak-and-rinse"></a>
1. Weigh untreated, pathogen-tested culinary sprouting/microgreen fenugreek seed (`~15-25 g` per `1020` tray)[^johnnys_2870][^seedmart_fenugreek].
2. Rinse quickly in cold potable water, then cover generously in clean cool water for **`4-8 hours`** (`12 h` hard upper limit—experimental trials confirm `>=24 h` soaking chokes oxygen and sharply stunts root elongation and germination)[^demirci_2025][^mumms_fenugreek].
   - *Direct-sow option:* If ambient humidity is comfortable and substrate stays reliably damp, dry-sow unsoaked seed directly onto soaked coir to eliminate jar hygiene steps[^seedmart_fenugreek].
3. Drain thoroughly and run **2-3 clean cool rinses** through a mesh strainer immediately before sowing so slick galactomannan gum does not cement adjacent seeds into anaerobic clumps[^mumms_fenugreek].

## 2. Tray Media & Single-Layer Sowing

<a id="est-fenugreek-media-and-seeding"></a>
1. Fill sanitized drained trays with **`2-3.8 cm` (`3/4-1.5 in`)** of fresh pre-moistened coconut coir, fine unfertilized seed-starting mix, or damp hemp fiber mat[^seedmart_fenugreek][^mumms_fenugreek]. Avoid nutrient-dense vermicompost mixes that elevate foliar nitrate on rapid 7-10 day harvests[^urbanharvest_fenugreek].
2. Distribute swollen seeds cleanly in a **single non-overlapping layer** (`~15 g` per `1020` tray for maximum airflow; up to `25 g` only with strong fan circulation)[^seedmart_fenugreek][^urbanharvest_fenugreek]. Gently press seeds flush against the moist bed without burying deeply; mist lightly once.

## 3. Blackout Phase (`2-3 Days`)

<a id="est-fenugreek-blackout-protocol"></a>
1. Cover with a clean inverted blackout dome or lightly weighted flat (`~1-2 lb` light contact at most—do not stack heavy bricks that crush softened cotyledons) for **`2-3 days`** (`up to 4-5 d` in cooler rooms `18-20 C`)[^seedmart_fenugreek][^pmc12546169_jambor][^mumms_fenugreek].
2. Check daily: if seed hulls look dry, give one light misting so softened hulls slip off naturally rather than clamping emerging cotyledons; never leave bottom tray flooded[^seedmart_fenugreek].

## 4. Greening Under Light & Bottom Watering

<a id="est-fenugreek-light-airflow-watering"></a>
1. Remove blackout cover once pale curved shoots reach **`2-3 cm` (`~1 in`)** with taproots firmly anchored into the substrate; place under **`16/8 h` bright LED light** (or bright indirect windowsill rotated daily) at **`18-24 C` (`65-75 F`)** and **`45-55% RH`**[^pmc12546169_jambor][^seedmart_fenugreek].
2. Water exclusively by pouring small measured amounts into the solid bottom tray and draining off unabsorbed excess within `10-15 min`, paired with steady gentle horizontal airflow fans to dry hulls and stem bases[^seedmart_fenugreek][^johnnys_8079].

## Footnotes

[^johnnys_8079]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnnys_2870]: https://www.johnnyseeds.com/vegetables/sprouts/fenugreek-organic-sprouting-seeds-2870.html
[^mumms_fenugreek]: https://sprouting.com/products/fenugreek
[^seedmart_fenugreek]: https://seedmart.com.au/how-to-grow-fenugreek-microgreens/
[^urbanharvest_fenugreek]: https://urbanharvestlab.com/blog/microgreens/fenugreek-microgreens/
[^demirci_2025]: https://as-proceeding.com/index.php/ijanser/article/download/2460/2407/4708
[^pmc12546169_jambor]: https://pmc.ncbi.nlm.nih.gov/articles/PMC12546169/
