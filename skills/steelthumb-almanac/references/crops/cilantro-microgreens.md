---
type: Crop
title: 'Cilantro Microgreens (Coriandrum sativum)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_id: cilantro-microgreens
  stage: microgreen-stage
  taxonomic_name: Coriandrum sativum L.
  common_names:
    - Cilantro microgreens
    - Coriander microgreens
    - Split-seed cilantro shoots
  variety_type: Aromatic Apiaceae culinary microgreen stage (whole schizocarp or split monogerm seed)
  summary: >-
    Slow-growing (14-28 day) aromatic culinary shoots of Coriandrum sativum
    grown in clean shallow soilless trays under a thin moisture-retaining media
    cap and germination weights to strip tough round mericarp hulls. Strictly
    separated in seed sourcing, media sanitation, and pre-harvest handling from
    mature field cilantro and ripe coriander seed cropping.
  claims:
    - id: cilantro-mg-identity-stage
      kind: descriptive
      statement: >-
        Cilantro microgreens are young shoots of Coriandrum sativum harvested at
        expanded cotyledons or first incipient true leaves from shallow indoor
        trays using untreated seed lots tested or dedicated for microgreen
        production, distinct from field-grown mature leaf cilantro and dried
        coriander seed.
      confidence: high
      evidence:
        - source_id: ars_grin_coriandrum
          relation: supports
          note: Taxonomic authority Coriandrum sativum L. (Apiaceae).
        - source_id: psu_abcs
          relation: supports
          note: Defines microgreens as shoots cut above the growing medium and specifies untreated/dedicated seed.
        - source_id: psu_growing_microgreens
          relation: supports
          note: Classifies cilantro microgreens in short-cycle indoor tray production distinct from field cropping.
    - id: cilantro-mg-schizocarp-monogerm
      kind: recommendation
      statement: >-
        Because dry coriander fruits are globular schizocarps housing two
        indehiscent mericarps inside a hard pericarp, using mechanically split
        (monogerm) seed accelerates emergence by roughly one day and reduces
        retained seed hulls ("helmet heads") compared with whole spherical fruits.
      confidence: high
      evidence:
        - source_id: pmc9864992_alkhayri
          relation: supports
          note: Describes Coriandrum sativum fruit morphology as a globular dry schizocarp dividing into two mericarps.
        - source_id: pmc5736551_fraser
          relation: supports
          note: Demonstrates mechanical splitting of dry schizocarps into single mericarps synchronizes seedling emergence.
        - source_id: johnnys_3446m
          relation: supports
          note: Commercial monogerm split seed lot yields roughly 1 day faster emergence and cleaner hull shedding.
    - id: cilantro-mg-seeding-rate-range
      kind: recommendation
      statement: >-
        Recommended sowing rates span 10-28 g per standard 10x20 inch (1020)
        tray depending on seed form and target airflow, with sparser spacing
        limiting damping-off risk over the long 2-4 week tray residence.
      confidence: medium
      quantity:
        property: seeding_rate
        min: 10
        max: 28
        unit: g/tray_1020
      evidence:
        - source_id: usu_microgreens
          relation: supports
          note: USU Extension Table 1 specifies 28 g per 1020 tray without presoak under weighted cover.
        - source_id: psu_growing_microgreens
          relation: supports
          note: PSU winter greenhouse trial seeded 10-15 g per 12x20 inch tray in 10 rows.
    - id: cilantro-mg-cover-and-weight
      kind: recommendation
      statement: >-
        Covering sown coriander mericarps with a thin (~3-6 mm / 1/8-1/4 inch)
        layer of moist coir, fine soilless mix, or sifted vermiculite under
        2-5 lb (0.9-2.3 kg) tray weights for 4-14 days maintains seed-coat
        hydration and provides mechanical friction so shoots shed round hulls
        cleanly.
      confidence: high
      quantity:
        property: germination_weight
        min: 0.9
        max: 2.3
        unit: kg/tray_1020
      evidence:
        - source_id: usu_microgreens
          relation: supports
          note: Specifies 2-5 lb germination weights over coir trays and 7-14 day covered emergence for cilantro.
        - source_id: johnnys_8079
          relation: supports
          note: Recommends wet paper towel, finely sifted vermiculite, or inverted tray cover to keep seed coats hydrated.
        - source_id: mumms_coriander
          relation: supports
          note: Uses ~4 day weighted stacking with split coriander seed to force hull detachment.
    - id: cilantro-mg-presoak-conflict
      kind: descriptive
      statement: >-
        Presoaking practices legitimately diverge by seed preparation and
        humidity: Fraser et al. and home guides soak whole or hard-coated
        coriander 4-12 hours to soften the pericarp, whereas USU Extension and
        several commercial suppliers dry-sow split or surface-covered seed to
        prevent sticky clumping and rot during slow emergence.
      confidence: high
      evidence:
        - source_id: pmc5736551_fraser
          relation: supports
          note: Split mericarps soaked in water improved uniform emergence.
        - source_id: mumms_coriander
          relation: supports
          note: Recommends 4 h soak for split coriander prior to sowing.
        - source_id: psu_home_microgreens
          relation: supports
          note: Recommends 8-12 h overnight rinse-soak for hard-coated seeds including cilantro.
        - source_id: usu_microgreens
          relation: contradicts
          note: USU Table 1 explicitly lists presoak "no" for cilantro when using pre-moistened coir and covered weights.
        - source_id: sproutpeople_cilantro
          relation: contradicts
          note: Skips presoaking so broadcast seeds do not clump on trays.
    - id: cilantro-mg-cycle-and-temperature
      kind: recommendation
      statement: >-
        Cilantro microgreens require 14-28 days from sowing to harvest depending
        on temperature and cultivar, performing best at moderate indoor
        temperatures of 18-22 C (65-72 F) because ambient heat above 24 C
        (75 F) inhibits germination and accelerates fungal damping-off.
      confidence: high
      quantity:
        property: days_to_harvest
        min: 14
        max: 28
        unit: days
      evidence:
        - source_id: johnnys_chart
          relation: supports
          note: Johnny's Monogerm lot harvests in 16-25 days.
        - source_id: usu_microgreens
          relation: supports
          note: USU Table 1 documents 21-28 days total at 74 F germ / 72 F day / 68 F night.
        - source_id: johnnys_8079
          relation: supports
          note: Warns ambient temperatures above 75 F (24 C) inhibit germination and increase disease.
        - source_id: mumms_coriander
          relation: supports
          note: Notes coriander/cilantro dislikes hot conditions and finishes in 12-21 days.
    - id: cilantro-mg-fresh-yield
      kind: descriptive
      statement: >-
        Cilantro microgreens are a lower-biomass aromatic herb microgreen,
        yielding around 46.8 g per 12x20 inch tray in unlit cool winter
        greenhouse trials compared with 136 g average across heavier brassica
        and shoot crops.
      confidence: medium
      quantity:
        property: fresh_yield
        value: 46.8
        unit: g/tray_12x20
      evidence:
        - source_id: psu_growing_microgreens
          relation: supports
          note: PSU greenhouse trial measured 46.8 g fresh cilantro harvest per 10-row 12x20 tray.
    - id: cilantro-mg-airflow-damping-off
      kind: recommendation
      statement: >-
        Fresh clean soilless media every cycle, bottom watering after root
        anchorage, continuous gentle horizontal airflow, and keeping indoor
        relative humidity near 45-55% prevent pythium/fungal damping-off across
        the prolonged 2-4 week tray duration.
      confidence: high
      evidence:
        - source_id: psu_growing_microgreens
          relation: supports
          note: Advises never reusing potting mix between cycles and bottom watering once established.
        - source_id: johnnys_8079
          relation: supports
          note: Specifies horizontal airflow fans to dry canopy microclimates and prevent damping-off.
        - source_id: purdue_home
          relation: supports
          note: Recommends sanitized trays, <50% RH target, and separating delicate root hairs from mold visually.
    - id: cilantro-mg-harvest-storage-safety
      kind: recommendation
      statement: >-
        Hold overhead watering for 8-12 hours before cutting shoots ~6 mm
        (1/4 inch) above the medium, store dry and unwashed at 2-5 C (36-41 F)
        for 5-14 days, and rinse in clean running potable water strictly
        immediately before eating while keeping prep isolated from raw meat.
      confidence: high
      quantity:
        property: cold_storage_days
        min: 5
        max: 14
        unit: days
      evidence:
        - source_id: sproutpeople_cilantro
          relation: supports
          note: Recommends minimizing water during the final 8-12 h before clipping.
        - source_id: psu_growing_microgreens
          relation: supports
          note: Documents unwashed dark cold storage at 41 F extending shelf life to 10-14 days vs 2-4 days ambient.
        - source_id: johnnys_8079
          relation: supports
          note: Reports 5-10 day commercial cold shelf life for cut microgreens.
        - source_id: purdue_foodlink
          relation: supports
          note: Advises storing unwashed microgreens cool, rinsing just before consumption, and avoiding raw meat cross-contact.
sources:
  - id: ars_grin_coriandrum
    title: 'Coriandrum sativum L. - USDA ARS GRIN-Global Taxonomy'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=11523'
  - id: usu_microgreens
    title: 'Grow Your Own Microgreens - Utah State University Extension'
    resource: 'https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens'
  - id: psu_abcs
    title: 'The ABCs of Microgreens - Penn State Extension'
    resource: 'https://extension.psu.edu/the-abcs-of-microgreens'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens - Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: psu_home_microgreens
    title: 'A Step-By-Step Guide for Growing Microgreens at Home - Penn State Extension'
    resource: 'https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home'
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
  - id: johnnys_3446m
    title: 'Cilantro, Monogerm Microgreen Seed (3446M) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/cilantro-monogerm-microgreen-seed-3446M.html'
  - id: mumms_coriander
    title: 'Coriander (Cilantro) Sprouting & Microgreen Guide - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/coriander-cilantro'
  - id: sproutpeople_cilantro
    title: 'Cilantro Micro-Greens Grow Guide - Sproutpeople'
    resource: 'https://sproutpeople.org/products/cilantro-micro-greens'
  - id: pmc9864992_alkhayri
    title: 'Essential Oil from Coriandrum sativum: Phytochemistry and Biological Activity - Al-Khayri et al. (2023)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC9864992/'
  - id: pmc5736551_fraser
    title: 'UV-B antagonises shade avoidance and increases quercetin in coriander - Fraser et al. (2017)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC5736551/'
---

# Cilantro Microgreens (*Coriandrum sativum*)

> **Scope distinction from mature crops:** This hub documents short-cycle **culinary microgreen shoots** grown in clean indoor trays with untreated, microgreen-labeled seed lots, strictly separated from mature field leaf harvesting ([Cilantro](../crops/cilantro.md)) and ripe spice-seed production ([Coriander Seed](../crops/coriander-seed.md)). Never use fungicide-treated field seed or reused garden soil for indoor microgreen trays.

<a id="cilantro-mg-identity-stage"></a>
Cilantro microgreens are crisp, citrus-herbal seedlings of *Coriandrum sativum* L. (Apiaceae) harvested at full cotyledon expansion to early first lacy true leaf[^ars_grin_coriandrum][^psu_abcs][^psu_growing_microgreens]. Unlike leafy mature harvests cut repeatedly in garden beds, microgreens are grown densely on fresh soilless media in shallow trays and severed just above the substrate surface as a single clean cut[^psu_abcs][^purdue_home].

## Quick Reference

| Topic | Operational guidance & critical numbers | Where to act |
| :--- | :--- | :--- |
| **Material / Seed form** | Untreated culinary microgreen seed; choose mechanically split (**monogerm**) mericarps over whole schizocarps where available to double usable embryo count and improve coat shedding[^johnnys_3446m][^pmc5736551_fraser]. | [Establish procedure](../procedures/establish-cilantro-microgreens.md) |
| **Site / Substrate / Environment** | `1-1.5 in` (`2.5-3.8 cm`) clean pre-moistened coconut coir or fine soilless mix (`~2 qt` per `1020` tray) in drained indoor trays; keep ambient temp **`65-72 F` (`18-22 C`)** and avoid `>75 F` (`24 C`); `16-18 h` light (`DLI <20`)[^usu_microgreens][^johnnys_8079][^psu_growing_microgreens]. | [Indoor trays](../systems/indoor-microgreen-trays.md) |
| **Planting / Cover / Weight** | **`10-28 g` per `1020` tray** (`10-15 g` lower disease density; `28 g` USU standard); lightly bury under **`1/8-1/4 in` (`3-6 mm`)** moist coir or fine vermiculite and weight **`2-5 lb` (`0.9-2.3 kg`)** for `4-14 d`[^usu_microgreens][^psu_growing_microgreens][^johnnys_8079]. | [Establish procedure](../procedures/establish-cilantro-microgreens.md) |
| **Care / Airflow / Sanitation** | Bottom-water only once roots anchor into media; continuous gentle horizontal airflow fan; keep RH near `45-55%`; fresh sanitized tray and new media every cycle[^psu_growing_microgreens][^johnnys_8079][^purdue_home]. | [Water & handling](../guides/microgreen-water-and-handling.md) |
| **Diagnostics / Symptoms** | **Stuck round hulls ("helmet heads")**: keep emerging caps humidified under cover or gentle mist—never rip dry hulls. **Root hairs vs mold**: white uniform translucent root fuzz along roots is normal; irregular grey/green/clumping mycelium on stems or media with musty odor requires discarding affected trays[^psu_home_microgreens][^purdue_home]. | [Water & handling](../guides/microgreen-water-and-handling.md) |
| **Harvest & Yield** | **`14-21 d`** (monogerm/warm) up to **`21-28 d`** (whole/cool); reduce water `8-12 h` ahead; clip `~1/4 in` (`6 mm`) above media at cotyledon to tiny true leaf; low aromatic yield (`~47 g / 12x20"` winter unlit PSU trial)[^johnnys_chart][^usu_microgreens][^psu_growing_microgreens][^sproutpeople_cilantro]. | [Harvest procedure](../procedures/harvest-cilantro-microgreens.md) |
| **Postharvest & Culinary Prep** | Keep shoots dry and **unwashed** in ventilated cold storage at **`36-41 F` (`2-5 C`)** for `5-14 d`; wash in running potable water **just before eating** and isolate from raw meat prep surfaces[^psu_growing_microgreens][^purdue_foodlink][^johnnys_8079]. | [Harvest procedure](../procedures/harvest-cilantro-microgreens.md) |
| **Safety & Lookalikes** | Sow only verified untreated culinary *C. sativum* seed (wild Apiaceae weed lookalikes can carry toxic furocoumarins/alkaloids; trace coumarins also occur natively in Apiaceae leaves); test source water if private well[^psu_abcs][^pmc9864992_alkhayri]. | [Water & handling](../guides/microgreen-water-and-handling.md) |
| **Sources & Gaps** | Strong extension/trial consensus on weights, thin cap, temp ceiling (`<=75 F`), and storage; primary open gaps remain head-to-head soaked vs unsoaked monogerm yield trials under LED spectral mixes. | [Research inventory](../sources/cilantro-microgreens-research.md) |

## Botanical & Method Specifics

<a id="cilantro-mg-schizocarp-monogerm"></a>
**Schizocarp anatomy & split (monogerm) advantage:** What growers call a whole "coriander seed" is actually a globular dry **schizocarp** enclosed by a rigid pericarp containing two fused **mericarps** (half-seeds)[^pmc9864992_alkhayri]. In shallow microgreen trays without deep field soil compaction, whole spheres frequently push upward intact, leaving stubborn two-part hulls pinched over cotyledon tips[^pmc5736551_fraser][^johnnys_3446m]. Mechanically cracked **monogerm** half-seeds separate the two embryos prior to packaging, shorten emergence by roughly a day, improve spatial distribution across the media bed, and drop seed coats much more cleanly[^johnnys_3446m][^pmc5736551_fraser].

<a id="cilantro-mg-seeding-rate-range"></a>
<a id="cilantro-mg-cover-and-weight"></a>
**Thin media cover & germination weighting:** Unlike surface-sown brassicas, cilantro requires physical drag and uniform coat dampness so emerging hooks pull free of the tough pericarp[^usu_microgreens][^johnnys_8079]. After broadcasting **`10-28 g`** per `1020` tray onto damp soilless mix (`10-15 g` for looser, lower-mold spacing per PSU vs `28 g` denser stand per USU)[^psu_growing_microgreens][^usu_microgreens], cover with **`1/8-1/4 in` (`3-6 mm`)** of moist coconut coir or fine vermiculite (or a damp paper towel beneath an inverted lid), and apply **`2-5 lb` (`0.9-2.3 kg`)** of evenly distributed top weight for `4-14 days` until vigorous hypocotyls begin lifting the cover[^usu_microgreens][^johnnys_8079][^mumms_coriander].

<a id="cilantro-mg-presoak-conflict"></a>
**Presoaking divergence (documented disagreement):** Growers split sharply on wet pre-treatments. Fraser et al. combined mechanical pericarp splitting with a water soak to synchronize germination[^pmc5736551_fraser], Mumm's recommends a brief **`4 h` soak** even on split seed[^mumms_coriander], and Penn State's home guide describes an **`8-12 h` overnight rinse-soak** for hard-coated species such as cilantro[^psu_home_microgreens]. By contrast, USU Extension specifies **no presoak** (`presoak: no`) when sowing directly onto wet coir under weighted covers[^usu_microgreens], and Sproutpeople omits soaking so split hulls do not clump unevenly during dry hand-scattering[^sproutpeople_cilantro]. **Operational synthesis:** use **dry sowing plus `1/8-1/4 in` moist coir/vermiculite cap and weights** when sowing split monogerm lots at scale; reserve a brief **`4 h` soak + thorough drain** mainly for older or unsplit whole schizocarp lots that struggle to shed shells.

<a id="cilantro-mg-cycle-and-temperature"></a>
<a id="cilantro-mg-fresh-yield"></a>
**Slow cycle, light quality, and yield reality:** Cilantro sits on propagation benches longer than nearly every other common culinary microgreen: `16-25 days` for commercial monogerm lots under greenhouse conditions[^johnnys_chart], `12-21 days` in warm Mumm's trials[^mumms_coriander], and `21-28 days` under cooler USU tray schedules (`74 F` germ / `72 F` day / `68 F` night)[^usu_microgreens]. Johnny's cautions that ambient air above **`75 F` (`24 C`)** simultaneously depresses germination and increases microbial rot[^johnnys_8079], while Mumm's warns cilantro bolts or fails under heat[^mumms_coriander]. Under `18/6 h` LED or bright greenhouse lighting (`DLI <20`), blue/UV-B fractions suppress leggy shade-avoidance stretch and lift foliar quercetin accumulation[^usu_microgreens][^psu_growing_microgreens][^pmc5736551_fraser]. Even in healthy dense stands, fresh biomass remains modest (`~46.8 g` per `12x20` tray in PSU's cool unlit winter trial) because slender aromatic stems weigh far less than succulent radish or sunflower shoots[^psu_growing_microgreens].

<a id="cilantro-mg-airflow-damping-off"></a>
**Airflow & damping-off defense:** Holding moist organic media indoors for three weeks creates prime conditions for *Pythium* damping-off and secondary stem molds[^psu_growing_microgreens][^johnnys_8079]. Never reuse media across cycles[^psu_growing_microgreens]; switch exclusively to **bottom watering** once white taproots anchor into the coir; keep horizontal airflow gently ruffling canopy tops (`<50% RH` target where dehumidification exists)[^johnnys_8079][^purdue_home]; and avoid late-evening top misting.

<a id="cilantro-mg-harvest-storage-safety"></a>
**Harvest dry, store unwashed:** Withhold water for the final `8-12 h` so stems cut dry and crisp[^sproutpeople_cilantro], snip **`~1/4 in` (`6 mm`) above the media** with sanitized blades[^purdue_home], chill **unwashed** in covered or perforated containers at **`36-41 F` (`2-5 C`)** (`5-10 d` standard retail, up to `10-14 d` in dark PSU cold trials)[^johnnys_8079][^psu_growing_microgreens], and rinse only under cold running potable water immediately before plating[^purdue_foodlink][^psu_growing_microgreens].

## Related Documents

- [Cilantro (mature leaf herb profile)](../crops/cilantro.md) & [Coriander Seed (mature spice profile)](../crops/coriander-seed.md)
- [Procedure: Establish Cilantro Microgreens](../procedures/establish-cilantro-microgreens.md)
- [Procedure: Harvest & Postharvest Cilantro Microgreens](../procedures/harvest-cilantro-microgreens.md)
- [Indoor Microgreen Trays System](../systems/indoor-microgreen-trays.md)
- [Microgreen Water & Handling Guide](../guides/microgreen-water-and-handling.md)
- [Cilantro Microgreens Research Sources](../sources/cilantro-microgreens-research.md)

## Footnotes

[^ars_grin_coriandrum]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=11523
[^usu_microgreens]: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens
[^psu_abcs]: https://extension.psu.edu/the-abcs-of-microgreens
[^psu_growing_microgreens]: https://extension.psu.edu/growing-microgreens
[^psu_home_microgreens]: https://extension.psu.edu/a-step-by-step-guide-for-growing-microgreens-at-home
[^purdue_home]: https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html
[^purdue_foodlink]: https://extension.purdue.edu/foodlink/food.php?food=microgreens
[^johnnys_8079]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf
[^johnnys_chart]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw82bb95b4/assets/information/microgreens-comparison-chart-pdf.pdf
[^johnnys_3446m]: https://www.johnnyseeds.com/vegetables/microgreens/microgreen-herbs/cilantro-monogerm-microgreen-seed-3446M.html
[^mumms_coriander]: https://sprouting.com/products/coriander-cilantro
[^sproutpeople_cilantro]: https://sproutpeople.org/products/cilantro-micro-greens
[^pmc9864992_alkhayri]: https://pmc.ncbi.nlm.nih.gov/articles/PMC9864992/
[^pmc5736551_fraser]: https://pmc.ncbi.nlm.nih.gov/articles/PMC5736551/
