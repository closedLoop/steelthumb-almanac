---
type: Crop
title: 'Buckwheat microgreens: crispy tart cotyledons, hull management, and fagopyrin caution'
status: draft
sources:
- id: grin-esculentum
  title: 'USDA GRIN-Global Taxonomy: Fagopyrum esculentum Moench'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=16528
- id: cornell-buckwheat
  title: 'Fagopyrum esculentum (Buckwheat): Photosensitization and Allergy Profile (Cornell Poisonous
    Plants)'
  resource: https://poisonousplants.ansci.cornell.edu/buckwheat.html
- id: johnny-buckwheat-2151
  title: Buckwheat Organic Shoot Seed (Johnny's Selected Seeds 2151SG)
  resource: https://www.johnnyseeds.com/vegetables/shoots/buckwheat-organic-shoot-seed-2151SG.html
- id: johnny-shoots-8222
  title: 'Shoots Growing Instructions: Sunflower, Pea, Buckwheat (Johnny''s Selected Seeds 8222)'
  resource: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
- id: umd-microgreens
  title: Growing Microgreens and Baby Greens Indoors (University of Maryland Extension)
  resource: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
- id: ifas-edis-hs1164
  title: 'Microgreens: A New Specialty Crop (UF/IFAS Extension EDIS HS1164)'
  resource: https://journals.flvc.org/edis/en/article/download/123356/124773
- id: psu-food-safety
  title: Ensuring Food Safety in Microgreens Production (Penn State Extension)
  resource: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
- id: park-2022
  title: Hull stripping with double-layer steel net vs dehulled groats in buckwheat sprout/shoot trays
    (Park et al., 2022)
  resource: https://ojs.sazu.si/fagopyrum/article/download/8014/7499
- id: kalinova-2023
  title: Comparison of bitterness and phenolics across unsoaked Jana buckwheat sprouts and microgreens
    (Pexova Kalinova & Mayowa Nojeem, 2023)
  resource: https://ojs.sazu.si/fagopyrum/article/download/8045/7523
- id: janovska-2010
  title: Antioxidants, carotene, and lutein in common vs Tartary buckwheat shoots (Janovska et al., 2010)
  resource: https://journals.uni-lj.si/aas/article/download/14779/12931
- id: pmc-9689458
  title: Yan et al. (2022) — Effects of Storage Temperature, Packaging Material and Wash Treatment on
    Quality and Shelf Life of Tartary Buckwheat Microgreens
  resource: https://www.mdpi.com/2304-8158/11/22/3630
- id: kreft-2013
  title: Kreft, Janeš and Kreft (2013) — The content of fagopyrin and polyphenols in common and tartary
    buckwheat sprouts
  resource: https://hrcak.srce.hr/en/file/162748
- id: eguchi-2009
  title: Tissue distribution of fagopyrin and light conversion of protofagopyrin in common buckwheat (Eguchi
    et al., 2009)
  resource: https://www.jstage.jst.go.jp/article/pps/12/4/12_4_475/_pdf
- id: pmc-13606827
  title: Fagopyrin F quantification, thermal reduction, and fagopyrism evidence review (PMC13606827, 2026)
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13606827
- id: pmc-4869006
  title: 'Buckwheat sprouts and microgreens: nutritional profile, heavy-metal uptake, and fagopyrin safety
    (Sytar et al., 2016)'
  resource: https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4869006
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: buckwheat-microgreens-taxonomy-stage
    kind: descriptive
    statement: Buckwheat microgreens are crisp, lemony-tart raw shoots of Fagopyrum esculentum Moench
      grown from large triangular achenes (~16,100 seeds/lb) and harvested above the roots at full cotyledon
      expansion within 7 to 12 days, distinct from mature grain cropping.
    applicability:
      conditions: Protected indoor tray shoots harvested for fresh raw culinary garnish or juice rather
        than field achene production.
    quantity:
      property: days_to_harvest
      unit: d
      min: 7
      max: 12
    evidence:
    - source_id: grin-esculentum
      relation: supports
      locator: Taxon record 16528 for Fagopyrum esculentum Moench
    - source_id: johnny-buckwheat-2151
      relation: supports
      locator: 16,100 seeds/lb and 7 to 12 day product harvest at 3 to 4 inches
    - source_id: janovska-2010
      relation: qualifies
      locator: First true leaves by 10 days with >100x carotene vs dry seed
  - id: buckwheat-microgreens-soak-split
    kind: recommendation
    statement: Hydrate tough triangular achenes for about 6 to 8 hours in clean cool water (up to 12 h
      in extension guides), or bypass soaking by pre-misting undamaged dehulled groats for 6 h or direct-sowing
      unsoaked seed onto soaked hemp mats under 5-day cover; avoid prolonged >12 h warm soaks that turn
      mucilaginous and moldy.
    applicability:
      conditions: Seed preparation options balancing rapid uniform push against microbial fermentation
        risk in large hulled achenes.
    quantity:
      property: recommended_cool_soak
      unit: h
      min: 6
      max: 8
    evidence:
    - source_id: johnny-buckwheat-2151
      relation: supports
      locator: 8 hour clean-water soak guidance for whole organic shoot achenes
    - source_id: umd-microgreens
      relation: supports
      locator: 6 to 12 hour large-seed soak option
    - source_id: ifas-edis-hs1164
      relation: qualifies
      locator: 12 h soak followed by 2 d damp rinse before tray transfer
    - source_id: park-2022
      relation: qualifies
      locator: 6 h soak using undamaged dehulled groats eliminates hull shedding
    - source_id: kalinova-2023
      relation: qualifies
      locator: Unsoaked Jana achenes germinated directly under 5 d opaque lid on hemp mat
    - source_id: psu-food-safety
      relation: supports
      locator: Extended warm soaking heightens microbial and mold risks in raw-eaten greens
  - id: buckwheat-microgreens-weight-and-hull-shed
    kind: recommendation
    statement: Weight newly sown trays with a nested weighted flat for 2 to 3 days until shoots lift the
      top roughly 1 inch so roots anchor and triangular seed coats push free; assist stubborn hull shedding
      with gentle water spray, light brushing, or a 2 cm double steel net, and always shear shoots cleanly
      ABOVE remaining hulls.
    applicability:
      conditions: Hulled whole Fagopyrum esculentum achenes prone to clinging hard pericarps.
    quantity:
      property: weighted_push_days
      unit: d
      min: 2
      max: 3
    evidence:
    - source_id: johnny-shoots-8222
      relation: supports
      locator: 2 to 3 d weighted stack (~1 in. lift), mist/brush hulls, cut above seed coats
    - source_id: park-2022
      relation: qualifies
      locator: Double-layer steel net 2 cm above germination bed physically strips triangular hulls
  - id: buckwheat-microgreens-cotyledon-before-bitterness
    kind: recommendation
    statement: Harvest buckwheat shoots at full cotyledon expansion (roughly 7 to 12 days, 3 to 6 inches
      tall) rather than waiting past true-leaf onset because true-leaf maturity intensifies unpleasant
      astringent bitterness and stem toughness.
    applicability:
      conditions: Fresh salad and juicing quality window separating tender tart cotyledons from bitter
        older microgreens.
    quantity:
      property: cut_height_inches
      unit: in
      min: 3
      max: 6
    evidence:
    - source_id: kalinova-2023
      relation: supports
      locator: Sensory/bitter comparison noting sharpest unpleasant bitterness in older microgreens vs
        sprouts
    - source_id: johnny-shoots-8222
      relation: supports
      locator: Harvest at 3 to 6 inches cleanly above hulls
    - source_id: johnny-buckwheat-2151
      relation: supports
      locator: Optimal tender juicy harvest at 3 to 4 inches (7 to 12 d)
  - id: buckwheat-microgreens-fagopyrin-photosensitivity
    kind: descriptive
    statement: Kreft and colleagues estimated intake by analogy with hypericin toxicity; their study did
      not establish a clinically validated safe daily portion of buckwheat microgreens or juice.
    applicability:
      conditions: Interpretation of the 2013 analytical sprout study and its toxicological extrapolation;
        no serving-size or cooking safety guarantee.
    evidence:
    - source_id: kreft-2013
      relation: supports
      locator: Analytical sprout study; intake estimate extrapolated from hypericin, Conclusions pp. 558–559
---
Buckwheat microgreens (*Fagopyrum esculentum* Moench) deliver juicy pink-to-reddish-green stems topped by crisp, bright-green cotyledons with a refreshing lemony-tart flavor completely unlike the dry flour of mature field [buckwheat](../crops/buckwheat.md).[^grin-esculentum][^johnny-buckwheat-2151] <a id="buckwheat-microgreens-taxonomy-stage"></a>Grown inside [indoor microgreen trays](../systems/indoor-microgreen-trays.md) from large triangular achenes (`~16,100 seeds/lb`) and eaten uncooked, shoots reach harvest in just 7 to 12 days under hygienic raw-produce workflows aligned with the [microgreen water and handling guide](../guides/microgreen-water-and-handling.md).[^johnny-buckwheat-2151][^psu-food-safety]

<a id="buckwheat-microgreens-soak-split"></a>Sources offer distinct seed-hydration strategies detailed in [establishing buckwheat microgreens](../procedures/establish-buckwheat-microgreens.md): Johnny's shoot specs recommend a clean 8-hour cool soak (`6–12 h` in UMD guidance, or `12 h + 2 d` rinse in older UF/IFAS practice), whereas Korean trials show a 6-hour soak with undamaged *dehulled groats* eliminates sticky pericarp hulls altogether, and Czech `'Jana'` trials achieved uniform germination from unsoaked whole achenes under a 5-day opaque lid at 25 °C on wet hemp mats.[^johnny-buckwheat-2151][^umd-microgreens][^ifas-edis-hs1164][^park-2022][^kalinova-2023] Because wet whole hulls readily harbor mold and bacterial slime in warm stagnant baths, cap pre-soaking near 6 to 8 hours with clean cold rinses rather than extended warm soaks.[^psu-food-safety][^johnny-shoots-8222]

<a id="buckwheat-microgreens-weight-and-hull-shed"></a>Because triangular seed coats grip tightly, weighting newly sown trays with a nested top tray for 2 to 3 days (until sturdy shoots lift the weight about 1 inch) drives roots firmly downward while friction clears most hulls; leftover hulls are loosened via gentle water misting and light hand-brushing or scraped off through a double steel mesh `2 cm` above the bed, with shears cutting cleanly ABOVE any clinging hulls.[^johnny-shoots-8222][^park-2022] <a id="buckwheat-microgreens-cotyledon-before-bitterness"></a>Cut at full cotyledon expansion (`3–6 inches` tall, `7–12 d`) before true leaves dominate—as documented in [harvesting buckwheat microgreens](../procedures/harvest-buckwheat-microgreens.md)—because older buckwheat shoots shift sharply toward unpleasant astringency despite retaining strong lutein, DPPH antioxidants, and `>100x` seed carotene.[^kalinova-2023][^johnny-buckwheat-2151][^johnny-shoots-8222][^janovska-2010]

<a id="buckwheat-microgreens-fagopyrin-photosensitivity"></a>Kreft and colleagues estimated intake by analogy with hypericin toxicity; their study did not establish a clinically validated safe daily portion of buckwheat microgreens or juice.[^kreft-2013] Do not use the former numerical intake cap as a guarantee against photosensitivity. A validated serving limit and preparation-specific risk assessment remain unresolved. <a id="buckwheat-microgreens-cold-shelf-life"></a>The previously listed storage duration is withdrawn. The [storage evidence guide](../guides/buckwheat-microgreen-storage-evidence.md) distinguishes inspected common- and Tartary-buckwheat experiments and their packaging limits. Follow the [general handling guidance](../guides/microgreen-water-and-handling.md); no shelf-life guarantee is established here.

## Quick Reference

| Field | Summary |
| :--- | :--- |
| **Material** | Untreated organic whole triangular achenes of *Fagopyrum esculentum* (`~16,100 seeds/lb`) or undamaged dehulled buckwheat groats (`park-2022` hull-free option). |
| **Site/Soil/pH or Substrate** | Sterile damp peat/coir mix or clean hemp/paper mat (~`25 °C` optimal dark germ; `70–75 °F`); **never reuse heavy contaminated or acid field soil** due to Al/Pb accumulation risk. |
| **Planting/Spacing/Propagules** | Cool `6–8 h` soak (up to `12 h`, rinse crisp; avoid warm slimy extended soak) or unsoaked direct sow on saturated mats (`5 d` cover `'Jana'`); single flat layer of achenes covered `2–3 d` under nested tray weight (`~1 in.` lift). |
| **Care/Pruning/Training or Sanitation** | Remove weighted cover once upright stems reach `~1 in.`; mist/lightly brush damp seed coats off under strong airflow (`psu-food-safety`) or grow through `2 cm` double steel net (`park-2022`); bottom-water thereafter. |
| **Diagnostics/Investigate** | Separate sour/slimy soaked hulls (stagnant water or over-soak mold requiring tray discard) from normal pinkish stem blush; distinguish tough persistent pericarps needing mist/brush loosening from damping-off collapse at media line. |
| **Harvest & Postharvest/Preparation** | Shear cleanly **ABOVE any un-shed hulls** at full cotyledons (`7–12 d`, `3–4"` / `3–6"` tall) *before* true leaves introduce harsh bitterness; [species-specific storage duration unresolved](#buckwheat-microgreens-cold-shelf-life). |
| **Safety/Toxins/Lookalikes** | [Intake evidence boundary](#buckwheat-microgreens-fagopyrin-photosensitivity): no validated daily portion established here; distinct from mature [buckwheat](../crops/buckwheat.md). |
| **Sources/Gaps** | Grounded in USDA GRIN, Cornell Poisonous Plants, UMD, UF/IFAS, Penn State, Johnny's `2151SG`/`8222`, Park 2022, Kalinová 2023, Janovská 2010, Eguchi 2009, Kreft 2013, PMC9689458/4869006/13606827; human fagopyrin dose-response curves remain limited. |

[^grin-esculentum]: USDA GRIN-Global Taxonomy, *Fagopyrum esculentum* Moench: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=16528
[^cornell-buckwheat]: Cornell University Poisonous Plants, *Fagopyrum esculentum (Buckwheat)*: https://poisonousplants.ansci.cornell.edu/buckwheat.html
[^johnny-buckwheat-2151]: Johnny's Selected Seeds, *Buckwheat Organic Shoot Seed (2151SG)*: https://www.johnnyseeds.com/vegetables/shoots/buckwheat-organic-shoot-seed-2151SG.html
[^johnny-shoots-8222]: Johnny's Selected Seeds, *Shoots Growing Instructions (8222)*: https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd50f0f7f/assets/information/8222-shoots-growing-instructions.pdf
[^umd-microgreens]: University of Maryland Extension, *Growing Microgreens and Baby Greens Indoors*: https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors
[^ifas-edis-hs1164]: UF/IFAS EDIS HS1164, *Microgreens: A New Specialty Crop*: https://journals.flvc.org/edis/en/article/download/123356/124773
[^psu-food-safety]: Penn State Extension, *Ensuring Food Safety in Microgreens Production*: https://extension.psu.edu/ensuring-food-safety-in-microgreens-production
[^park-2022]: Park et al. (2022), *Fagopyrum* (double-layer steel net & groat sprouts): https://ojs.sazu.si/fagopyrum/article/download/8014/7499
[^kalinova-2023]: Pexová Kalinová & Mayowa Nojeem (2023), *Fagopyrum* ('Jana' buckwheat microgreens & bitterness): https://ojs.sazu.si/fagopyrum/article/download/8045/7523
[^janovska-2010]: Janovská et al. (2010), *Acta Agriculturae Slovenica* (common vs Tartary buckwheat shoots): https://journals.uni-lj.si/aas/article/download/14779/12931
[^pmc-9689458]: [Yan et al. (2022) — Effects of Storage Temperature, Packaging Material and Wash Treatment on Quality and Shelf Life of Tartary Buckwheat Microgreens](https://www.mdpi.com/2304-8158/11/22/3630).
[^kreft-2013]: [Kreft, Janeš and Kreft (2013), analytical sprout study and intake extrapolation](https://hrcak.srce.hr/en/file/162748).
[^eguchi-2009]: Eguchi et al. (2009), *Plant Production Science* 12(4):475 (protofagopyrin light conversion): https://www.jstage.jst.go.jp/article/pps/12/4/12_4_475/_pdf
[^pmc-13606827]: Fagopyrin F quantification and fagopyrism evidence review (2026, PMC13606827): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=13606827
[^pmc-4869006]: Sytar et al. (2016), *Molecules* (PMC4869006, buckwheat sprout nutrition & safety): https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi?db=pmc&id=4869006
