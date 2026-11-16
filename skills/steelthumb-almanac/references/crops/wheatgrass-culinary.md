---
type: Crop
title: 'Culinary Wheatgrass (Triticum aestivum, Tray Grass Stage)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_id: wheatgrass-culinary
  stage: microgreen-stage
  taxonomic_name: Triticum aestivum L.
  common_names:
    - Wheatgrass
    - Culinary wheat shoots
    - Hard red winter wheatgrass
  variety_type: Hard red winter wheatberry culinary grass/shoot tray stage (Turkey Red, Scout 66)
  summary: >-
    Dense indoor tray culture of young Triticum aestivum L. hard red winter
    wheat leaf blades harvested cleanly at 6-12 days before stem jointing
    (Feekes 6 / Zadoks 31) for cold-pressed juicing (~6-8 in) or tender early
    shoots (3-5 in). Strictly separated from mature grain bread-wheat cropping,
    pre-sprouted to a short root tail before tray spreading, managed with
    high airflow against grain mold, and handled cautiously regarding celiac
    gluten cross-contact and IgE wheat allergy.
  claims:
    - id: wheatgrass-identity-mature-separation
      kind: descriptive
      statement: >-
        Culinary wheatgrass consists of young vegetative grass blades of hard
        red winter Triticum aestivum grown in clean shallow indoor trays from
        untreated pathogen-tested wheat berries and severed above seeds,
        strictly isolated from mature field grain cropping and whole-eaten
        wheat sprouts.
      confidence: high
      evidence:
        - source_id: ars_grin_wheat
          relation: supports
          note: Taxonomic authority Triticum aestivum L. (Poaceae).
        - source_id: johnny_2162
          relation: supports
          note: Organic hard red winter sprout/shoot lot tested negative for E. coli O157 and Salmonella.
        - source_id: sproutpeople_wheatgrass
          relation: supports
          note: Recommends hard red winter Turkey Red and Scout 66 varieties harvested above media cleanly for juice.
    - id: wheatgrass-soak-and-sprout-tail
      kind: recommendation
      statement: >-
        Hydrate untreated hard red winter wheat berries 8-12 hours in cool
        15-21 C (60-70 F) water (up to 24 h max cooler), then drain and rinse
        1-2 times every 8-12 hours until a 2-3 mm (1/16-1/8 inch) root tail
        emerges before spreading onto clean tray media so viable seeds root
        rapidly and sour dead kernels wash away early.
      confidence: high
      quantity:
        property: presoak_duration
        min: 8
        max: 12
        unit: h
      evidence:
        - source_id: sproutpeople_wheatgrass
          relation: supports
          note: Pre-sprouts via 8-12 h soak plus rinse/drain every 8-12 h until 1/16-1/8 inch sprout tail before tray spreading.
        - source_id: mumms_wheat
          relation: supports
          note: Specifies 8-12 h soak followed by short pre-sprouting before spreading 1.5 cups (~275 g) per 11x21 tray.
        - source_id: johnny_8222
          relation: qualifies
          note: Allows 8-24 h presoak ahead of flat tray seeding for shoots.
    - id: wheatgrass-tray-density-and-airflow
      kind: recommendation
      statement: >-
        Spread pre-sprouted wheat evenly 1-1.5 kernels deep (~275-550 g dry
        weight, or 1.5-4 cups per 1020 tray; favor 1.5-2 cups in humid rooms)
        over fresh damp coir or soilless mix under vented blackout for 2-5
        days, then finish in cool-to-moderate shaded indoor light (15-21 C /
        60-70 F) with continuous airflow and drainage to prevent anaerobic
        grain-mat heating and white/green mold.
      confidence: high
      quantity:
        property: tray_blackout_days
        min: 2
        max: 5
        unit: days
      evidence:
        - source_id: mumms_wheat
          relation: supports
          note: Recommends conservative 1.5 cups (~275 g) per 11x21 tray to avoid dense crowding rot.
        - source_id: sproutpeople_wheatgrass
          relation: qualifies
          note: Lists 2-4 cups per 10x20 tray, vented holed cover 3-5 days to 1-2 inches, cool ~60-70 F shade, and warns high density plus weak airflow invites fungal fuzzies.
        - source_id: johnny_8222
          relation: supports
          note: Specifies nested weighted cover 2-3 days, bottom watering, and fan airflow against mold.
    - id: wheatgrass-root-hair-vs-mold-diagnostic
      kind: recommendation
      statement: >-
        Distinguish harmless fuzzies from grain mold visually and by smell:
        normal root hairs form uniform translucent-white bristles strictly along
        emerging roots that flatten when watered cleanly, whereas true grain
        mold webs chaotically across berries and stem bases with musty odor or
        grey/green/black tints, requiring full tray discard.
      confidence: high
      evidence:
        - source_id: mumms_faqs
          relation: supports
          note: Contrasts fuzzy white root hairs on dry roots against colored/musty tray mold requiring disposal.
        - source_id: microgreenmanager_root_mold
          relation: supports
          note: Summarizes anatomical location, odorlessness, and moisture response distinguishing root hairs from mold at 45-55% RH.
        - source_id: purdue_home
          relation: supports
          note: Advises home growers not to confuse normal root hairs with pathogenic fungal growth.
    - id: wheatgrass-pre-jointing-harvest-split
      kind: recommendation
      statement: >-
        Harvest culinary wheatgrass at 6-12 days cleanly above the berry crown
        strictly BEFORE stem elongation / jointing (Feekes 6 / Zadoks 31),
        selecting ~7.5-12.5 cm (3-5 in) blades for sweet early shoots or
        ~15-20 cm (6-8+ in) crisp blades for masticated juicing yielding
        ~300-600 mL (10-20 oz) per 1020 tray before lignified culms and floral
        nodes rise.
      confidence: high
      quantity:
        property: juicing_blade_height_cm
        min: 15
        max: 20
        unit: cm
      evidence:
        - source_id: sproutpeople_wheatgrass
          relation: supports
          note: Targets 6+ in (15-20+ cm, 6-10 d) crisp blades yielding 10-20 oz juice per 10x20 tray cut cleanly above seeds before over-maturing.
        - source_id: johnny_shoots_chart
          relation: qualifies
          note: Johnny's harvests 2162SG wheat shoots younger at 3-5 inches (7-12 days) for sweeter blade quality, advising juicing due to high fiber.
        - source_id: purdue_id422
          relation: supports
          note: Defines Feekes 6 (Zadoks 31) jointing when the first solid stem node pushes upward inside the wheat sheath.
        - source_id: osu_feekes6
          relation: supports
          note: Establishes Feekes 6 jointing onset where developing spikelet and fibrous stem internodes emerge above soil line.
    - id: wheatgrass-celiac-gluten-kernel-caution
      kind: descriptive
      statement: >-
        Although pure leaf wheatgrass blades cut above soil can test below
        gluten quantification limits (<20 ppm FDA cutoff), attached sprouted
        wheat berries retain intact gluten peptides and late cutting near
        jointing spikelets risks contamination; individuals with celiac disease
        should avoid unverified home wheatgrass and people with IgE wheat
        allergy must exclude all wheatgrass entirely.
      confidence: high
      evidence:
        - source_id: ars_adrianos_2017
          relation: supports
          note: USDA ARS R5/G12 ELISA found <LOD/LOQ immunogenic gluten in pure separated wheatgrass leaf blades.
        - source_id: glutenfreewatchdog_wheatgrass
          relation: qualifies
          note: Explains FDA <20 ppm gluten-free allowance applies only to verified gluten-free pure grass free of seeds.
        - source_id: glutenfreewatchdog_goodgreens
          relation: supports
          note: Product testing alert confirms sprouted wheat grain/seeds retain gluten peptides.
        - source_id: beyondceliac_wheatgrass
          relation: supports
          note: Advises celiac caution over unknown blade vs seed-head contamination and mandates absolute avoidance for IgE wheat allergy.
        - source_id: pmc11547711_gluten
          relation: supports
          note: Reviews celiac pathogenesis and strict <20 ppm threshold discipline against cross-contact.
sources:
  - id: ars_grin_wheat
    title: 'Triticum aestivum L. - USDA ARS GRIN-Global Taxonomy'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=410383'
  - id: johnny_2162sg
    title: 'Wheat, Hard Red Winter Organic Shoot Seed (2162SG) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/vegetables/shoots/wheat-hard-red-winter-organic-shoot-seed-2162SG.html'
  - id: johnny_2162
    title: 'Wheat, Hard Red Winter Organic Sprout Seed (2162) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/vegetables/sprouts/wheat-hard-red-winter-organic-sprouting-seeds-2162.html'
  - id: johnny_shoots_chart
    title: 'Shoots Comparison Chart (PDF) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw04f93e41/assets/information/shoots-comparison-chart.pdf'
  - id: johnny_8222
    title: 'Instructions for Growing Shoots (8222) - Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf'
  - id: sproutpeople_wheatgrass
    title: 'Wheatgrass Grow Guide - Sproutpeople'
    resource: 'https://sproutpeople.org/products/wheatgrass'
  - id: mumms_wheat
    title: 'Wheat, Hard Red Winter Sprouting & Grass Guide - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/products/wheat-hard-red-winter'
  - id: mumms_faqs
    title: 'Sprouting & Root Hairs vs Mold FAQs - Mumm''s Sprouting Seeds'
    resource: 'https://sprouting.com/pages/faqs'
  - id: purdue_id422
    title: 'Wheat Growth Stages (ID-422) - Purdue Extension'
    resource: 'https://www.extension.purdue.edu/extmedia/id/id-422.pdf'
  - id: osu_feekes6
    title: 'Wheat Growth Stages Feekes 6.0 through 9.0 - Ohio State University Extension'
    resource: 'https://agcrops.osu.edu/newsletter/corn-newsletter/2021-06/wheat-growth-stages-and-associated-management-feekes-60-through'
  - id: ars_adrianos_2017
    title: 'Immunogenic Gluten Detection in Wheatgrass - USDA ARS (Adrianos et al. 2017)'
    resource: 'https://www.ars.usda.gov/research/publications/publication/?seqNo115=322552'
  - id: glutenfreewatchdog_wheatgrass
    title: 'Wheat Grass Allowed in Gluten-Free Foods Explained - Gluten Free Watchdog'
    resource: 'https://www.glutenfreewatchdog.org/news/wheat-grass-wheat-glucose-syrup-etc-allowed-in-foods-labeled-gluten-free-heres-why/'
  - id: glutenfreewatchdog_goodgreens
    title: 'Sprouted Wheat Kernel Gluten Contamination Alert - Gluten Free Watchdog'
    resource: 'https://www.glutenfreewatchdog.org/news/product-alert-good-greens-bars/'
  - id: beyondceliac_wheatgrass
    title: 'Is Wheatgrass Gluten-Free? Celiac & Wheat Allergy Guidance - Beyond Celiac'
    resource: 'https://www.beyondceliac.org/gluten-free-diet/is-it-gluten-free/wheatgrass/'
  - id: pmc11547711_gluten
    title: 'Gluten Unraveled: Terminology, Diagnosis and Cross-Contact - PMC (2024)'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11547711/'
  - id: microgreenmanager_root_mold
    title: 'Root Hairs vs Mold on Microgreens (Commercial Diagnostic Guide) - Microgreen Manager'
    resource: 'https://microgreenmanager.com/blog/root-hairs-vs-mold-microgreens'
  - id: purdue_home
    title: 'Grow Microgreens at Home - Purdue Extension'
    resource: 'https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html'
---

# Culinary Wheatgrass (*Triticum aestivum*, Tray Grass Stage)

> **Stage & safety isolation:** This crop card defines dense **indoor tray culture of culinary grass blades** (*Triticum aestivum* L., hard red winter wheatberries) cut cleanly *above seeds* before stem jointing. It is strictly separated in seed sanitation, culture, harvest anatomy, and allergen handling from mature field grain production ([Bread Wheat](../crops/bread-wheat.md)) and whole-grain wheat sprouts.

<a id="wheatgrass-identity-mature-separation"></a>
Wheatgrass is the juvenile dark-emerald foliage stage of hard red winter wheat (*Triticum aestivum* L., Poaceae—frequently heritage/selected lots like `Turkey Red` or `Scout 66` tested pathogen-free for sprouting/shoots, `~16,737 seeds/lb`) grown densely on shallow indoor flats and clipped above the grain crown strictly for juice extraction or finely cut shoot garnish[^ars_grin_wheat][^johnny_2162][^sproutpeople_wheatgrass].

## Quick Reference

| Topic | Operational guidance & critical numbers | Where to act |
| :--- | :--- | :--- |
| **Material & Seed Prep** | Untreated pathogen-tested Hard Red Winter wheatberries (`Turkey Red`, `Scout 66`, `2162SG`); **`8-12 h` cool soak (`60-70 F`)** + **`1-2` rinse/drain cycles every `8-12 h`** until a crisp **`1/16-1/8 in` (`2-3 mm`) root tail** shows[^sproutpeople_wheatgrass][^mumms_wheat][^johnny_2162]. | [Establish procedure](../procedures/establish-wheatgrass-culinary.md) |
| **Site / Substrate / Temp** | `1-2 in` (`2.5-5 cm`) pre-moistened clean unfertilized soilless mix or coir in drained `10x20` trays over solid catch pans; grow in bright shade or moderate indoor light at **`60-70 F` (`15-21 C`)** (never hot stifling sun)[^sproutpeople_wheatgrass][^johnny_8222]. | [Indoor trays](../systems/indoor-microgreen-trays.md) |
| **Seeding Mat & Blackout** | Single dense kernel layer (**`~1.5-2 cups` / `~275-375 g`** low-mold indoor rate up to `2-4 cups` high-airflow `10x20`); vented/slotted cover `2-5 d` until shoots stand `1-2 in`[^mumms_wheat][^sproutpeople_wheatgrass][^johnny_8222]. | [Establish procedure](../procedures/establish-wheatgrass-culinary.md) |
| **Care / Airflow & Moisture** | Constant gentle **horizontal airflow fan** across grain mats; **bottom water** once rooted and never leave stagnant puddles in catch trays[^johnny_8222][^sproutpeople_wheatgrass]. | [Water & handling](../guides/microgreen-water-and-handling.md) |
| **Diagnostics / Mold vs Root Hairs** | **Harmless root hairs:** bright-white, uniform translucent bristles strictly on roots, odorless, flatten when wetted. **Grain mold:** chaotic white/grey/green/black cobwebs across kernels/base with musty smell -> **discard tray** and cut density next run[^mumms_faqs][^microgreenmanager_root_mold][^purdue_home]. | [Water & handling](../guides/microgreen-water-and-handling.md) |
| **Harvest Stage (Pre-Jointing!)** | **`6-12 d`** cleanly above seed crown (**`6-8 in` / `15-20 cm`** for juicing, **`3-5 in`** for sweeter tender shoots)—MUST cut strictly **before stem jointing (`Feekes 6 / Zadoks 31`)**; yields `10-20 oz` (`300-600 mL`) juice/`1020` tray[^sproutpeople_wheatgrass][^johnny_shoots_chart][^purdue_id422]. | [Harvest procedure](../procedures/harvest-wheatgrass-culinary.md) |
| **Culinary Prep & Fiber** | Cold-masticate slowly in auger wheatgrass juicer (raw tough grass cellulose exceeds human fiber digestion); chill dry unwashed grass short-term or drink pressed juice fresh[^johnny_2162sg][^sproutpeople_wheatgrass]. | [Harvest procedure](../procedures/harvest-wheatgrass-culinary.md) |
| **CRITICAL Safety (Celiac / Allergy)** | **Pure blade `<LOD/LOQ` gluten ELISA**, YET **sprouted kernels still carry intact gluten** & jointing spikelets risk spike contamination—**celiacs should avoid unverified wheatgrass**, and **IgE wheat-allergic individuals must strictly exclude it**[^ars_adrianos_2017][^glutenfreewatchdog_goodgreens][^beyondceliac_wheatgrass]. | [Harvest procedure](../procedures/harvest-wheatgrass-culinary.md) |
| **Sources & Gaps** | Strong USDA ARS gluten ELISA (`Adrianos 2017`), Purdue/OSU Feekes 6 staging, Johnny's/Sproutpeople/Mumm's protocols; gap in replicated trial comparing pre-sprouted root-tail vs dry sow mold rates. | [Research inventory](../sources/wheatgrass-culinary-research.md) |

## Pre-Sprout Tail, Mold Control & Pre-Jointing Specifics

<a id="wheatgrass-soak-and-sprout-tail"></a>
**Pre-soak + rinsed sprout tail (`1/16-1/8 in`):** Unlike small brassicas sown dry, dense heavy carpets of whole wheat berries overheat and mold rapidly if dormant unviable seeds rot on damp media. Pre-soak dry wheat berries **`8-12 hours`** in cool `60-70 F` water (`8-24 h` upper range if very cold)[^sproutpeople_wheatgrass][^johnny_8222], then drain and rinse cleanly every `8-12 hours` over `1-2 cycles` until tiny **`2-3 mm` (`1/16-1/8 in`) white root tails** crack the kernel coat[^sproutpeople_wheatgrass][^mumms_wheat]. Rinsing flushes fermentation sugars and unviable hulls before spreading onto clean damp substrate.

<a id="wheatgrass-tray-density-and-airflow"></a>
**Grain-mat density, slotted cover & shaded airflow:** Spread pre-sprouted wheat evenly in a non-mounded single kernel bed: conservative guides like Mumm's use **`1.5 cups` (`~275 g`) per `11x21"` tray** to maximize ventilation[^mumms_wheat], whereas high-airflow juicing guides (`Sproutpeople`) push up to **`2-4 cups` per `10x20"`** while explicitly warning dense thick carpets trap heat and breed mold ("fuzzies") unless fan movement and drainage are strong[^sproutpeople_wheatgrass]. Use a **vented/slotted lid or light nested cover for `2-5 days`** until shoots reach `1-2 in`, then grow in shaded bright indoor light at **`60-70 F` (`15-21 C`)** with steady horizontal airflow fans and zero stagnant bottom runoff[^sproutpeople_wheatgrass][^johnny_8222].

<a id="wheatgrass-root-hair-vs-mold-diagnostic"></a>
**Diagnosing root hairs vs toxic grain mold:** New growers routinely mistake normal grass **root hairs**—bright-white radial fuzz anchored uniformly to thirsty roots that melts flat with a drop of water and smells faintly grassy—for fungal contamination[^mumms_faqs][^microgreenmanager_root_mold][^purdue_home]. True grain-mat **mold** looks patchy/webby, bridges across seed coats, potting mix, and stem collars, turns greyish, powdery white, bluish-green (*Penicillium*), or pink-purple, and smells distinctly musty[^mumms_faqs][^microgreenmanager_root_mold]. Never scrape or juice moldy trays; discard the batch intact and cut seeding rate by `25-30%` with stronger airflow next cycle[^sproutpeople_wheatgrass].

<a id="wheatgrass-pre-jointing-harvest-split"></a>
**Pre-jointing harvest cutoff (`Feekes 6 / Zadoks 31`) & height divergence:** Commercial shoots guides (`Johnny's 2162SG`) cut young sweet wheat shoots at **`3-5 inches` (`7-12 days`)**[^johnny_shoots_chart], whereas specialty wheatgrass juicing systems grow taller **`6-8+ inch` (`15-20 cm`)** blades (`6-10 days`) to maximize cold-pressed juice output (`~10-20 oz` per `1020` tray)[^sproutpeople_wheatgrass]. Under both goals, harvest strictly **before stem jointing (`Feekes 6 / Zadoks 31`)**—before the first hard swollen stem node rises above the crown pushing woody culm fibers and incipient floral heads upward[^purdue_id422][^osu_feekes6]. Snip crisp blades `~6-12 mm` *above* sprouted berries rather than pulling whole grain clumps.

<a id="wheatgrass-celiac-gluten-kernel-caution"></a>
**Celiac gluten contamination & IgE wheat allergy boundary:** USDA ARS R5/G12 ELISA testing detected `<LOD/LOQ` gluten peptides in carefully isolated pure leaf wheatgrass[^ars_adrianos_2017], explaining FDA's allowance of verified gluten-free wheatgrass (`<20 ppm`)[^glutenfreewatchdog_wheatgrass]. However, Gluten Free Watchdog product alerts prove **attached sprouted wheat kernels still contain measurable gluten**[^glutenfreewatchdog_goodgreens], and Beyond Celiac emphasizes home/juice-bar harvests cut too close to berries or too late near jointing spikelets risk unacceptable cross-contact for celiac disease (`<20 ppm` standard)[^beyondceliac_wheatgrass][^pmc11547711_gluten]. Consumers with **IgE wheat allergy must avoid wheatgrass altogether**[^beyondceliac_wheatgrass].

## Related Documents

- [Bread Wheat (mature grain crop profile)](../crops/bread-wheat.md)
- [Procedure: Establish Culinary Wheatgrass](../procedures/establish-wheatgrass-culinary.md)
- [Procedure: Harvest & Juice Culinary Wheatgrass](../procedures/harvest-wheatgrass-culinary.md)
- [Indoor Microgreen Trays System](../systems/indoor-microgreen-trays.md)
- [Microgreen Water & Handling Guide](../guides/microgreen-water-and-handling.md)
- [Culinary Wheatgrass Research Sources](../sources/wheatgrass-culinary-research.md)

## Footnotes

[^ars_grin_wheat]: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=410383
[^johnny_2162sg]: https://www.johnnyseeds.com/vegetables/shoots/wheat-hard-red-winter-organic-shoot-seed-2162SG.html
[^johnny_2162]: https://www.johnnyseeds.com/vegetables/sprouts/wheat-hard-red-winter-organic-sprouting-seeds-2162.html
[^johnny_shoots_chart]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dw04f93e41/assets/information/shoots-comparison-chart.pdf
[^johnny_8222]: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
[^sproutpeople_wheatgrass]: https://sproutpeople.org/products/wheatgrass
[^mumms_wheat]: https://sprouting.com/products/wheat-hard-red-winter
[^mumms_faqs]: https://sprouting.com/pages/faqs
[^purdue_id422]: https://www.extension.purdue.edu/extmedia/id/id-422.pdf
[^osu_feekes6]: https://agcrops.osu.edu/newsletter/corn-newsletter/2021-06/wheat-growth-stages-and-associated-management-feekes-60-through
[^ars_adrianos_2017]: https://www.ars.usda.gov/research/publications/publication/?seqNo115=322552
[^glutenfreewatchdog_wheatgrass]: https://www.glutenfreewatchdog.org/news/wheat-grass-wheat-glucose-syrup-etc-allowed-in-foods-labeled-gluten-free-heres-why/
[^glutenfreewatchdog_goodgreens]: https://www.glutenfreewatchdog.org/news/product-alert-good-greens-bars/
[^beyondceliac_wheatgrass]: https://www.beyondceliac.org/gluten-free-diet/is-it-gluten-free/wheatgrass/
[^pmc11547711_gluten]: https://pmc.ncbi.nlm.nih.gov/articles/PMC11547711/
[^microgreenmanager_root_mold]: https://microgreenmanager.com/blog/root-hairs-vs-mold-microgreens
[^purdue_home]: https://extension.purdue.edu/news/county/allen/2022/02/grow-microgreens-at-home.html
