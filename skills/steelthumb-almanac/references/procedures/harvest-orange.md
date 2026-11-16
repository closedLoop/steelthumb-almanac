---
type: Procedure
title: 'Harvest, taste-test, diagnose, and store orange fruit'
description: 'Use Brix-acid taste maturity instead of peel color alone, distinguish HLB from winter nitrogen lockup and Phytophthora root or trunk rot, harvest dry, and store fruit on the tree or under cold refrigeration.'
status: draft
sources:
- id: uc-ipm-culture
  title: 'UC IPM — Cultural Tips for Growing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: uc-santa-clara
  title: 'UC Master Gardeners of Santa Clara County — Growing Great Citrus'
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus
- id: uf-ss426
  title: 'UF/IFAS Extension (SS426 / SL 207) — Irrigation, Nutrition, and Citrus Fruit Quality'
  resource: https://ask.ifas.ufl.edu/publication/SS426/pdf
- id: uf-hs261
  title: 'UF/IFAS Extension (HS261 / HS-1015) — Field Diagnosis and Management of Phytophthora Diseases'
  resource: https://ask.ifas.ufl.edu/publication/HS261/pdf
- id: uf-cg009
  title: 'UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot'
  resource: https://ask.ifas.ufl.edu/publication/CG009/pdf
- id: uf-hlb-oj
  title: 'Dagulo et al. 2010 (UF/IFAS SWFREC) — Chemical Characterization of Orange Juice from Trees Infected with Citrus Greening (HLB)'
  resource: https://swfrec.ifas.ufl.edu/hlb/database/pdf/00002046.pdf
- id: uf-citrus-overview
  title: 'UF/IFAS Gardening Solutions — Citrus'
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/
- id: uf-hs132
  title: 'UF/IFAS Extension (HS132 / HS867) — Citrus Culture in the Home Landscape'
  resource: https://ask.ifas.ufl.edu/publication/HS132/pdf
- id: uga-b804
  title: 'UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia'
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: morton-orange
  title: 'Purdue NewCROP / Morton (1987) — Orange (Citrus sinensis)'
  resource: https://hort.purdue.edu/newcrop/morton/orange.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: taste-maturity-vs-peel-color
    kind: recommendation
    statement: 'Sample fruit flavor and soluble solids-to-acid balance directly before bulk picking because sweet orange is non-climacteric and neither sweetens nor drops acid after harvest, while cool winter nights color immature peels and warm spring weather causes mature Valencia oranges to regreen.'
    applicability:
      conditions: Navel and Hamlin types generally mature fall through winter/spring depending on heat units; Valencia holds into spring and summer; harvest ripe fruit ahead of forecasted 26 to 28 °F freezes.
    evidence:
    - source_id: uc-ipm-culture
      relation: supports
      locator: Harvesting and Storing
    - source_id: uc-santa-clara
      relation: supports
      locator: 'Fruit development and harvesting / Oranges'
    - source_id: uf-citrus-overview
      relation: supports
      locator: Harvesting Your Citrus
    - source_id: morton-orange
      relation: supports
      locator: Varieties (Valencia)
    - source_id: uga-b804
      relation: supports
      locator: Cold Hardiness and Factors Affecting Freeze Damage
  - id: irrigation-nutrition-fruit-quality
    kind: descriptive
    statement: 'Maintain uniform summer soil moisture and moderate nitrogen/potassium rates to protect internal orange quality: excess nitrogen raises acid and thickens/roughens peel, excess or unbalanced irrigation depresses soluble solids (°Brix) concentration, and drought followed by heavy August-to-September rains causes severe fruit splitting.'
    applicability:
      conditions: Phosphorus helps nudge Brix-to-acid ratio upward on low-P soils, whereas excess potassium lowers juice percentage and ratio while enlarging fruit size and reducing peel creasing.
    evidence:
    - source_id: uf-ss426
      relation: supports
      locator: 'Effects of Specific Elements / Table 1'
    - source_id: uga-b804
      relation: supports
      locator: Fruit Splitting
    - source_id: morton-orange
      relation: supports
      locator: 'Culture / Irrigation'
  - id: pick-dry-and-store
    kind: recommendation
    statement: 'Harvest dry oranges cleanly from the tree using pull-snap-twist (or sharp clippers where stems threaten tearing) and hold ripe fruit either on the tree or unwashed under cool refrigeration (4 to 6 weeks in household refrigerators, or up to 3 months at 52 °F and 5 months at 36 to 39 °F commercially); freeze squeezed Valencia juice up to 4 months.'
    quantity:
      property: commercial_cold_storage_temp_f
      min: 36
      max: 39
      unit: °F
    applicability:
      conditions: Do not wash home-picked oranges until ready to use so natural surface waxes slow moisture loss; squeeze navel oranges right before serving because limonin turns juice bitter soon after extraction.
    evidence:
    - source_id: uf-citrus-overview
      relation: supports
      locator: Harvesting Your Citrus
    - source_id: uf-hs132
      relation: supports
      locator: 'Cultivars / Table 1'
    - source_id: uc-ipm-culture
      relation: supports
      locator: Harvesting and Storing
    - source_id: uc-santa-clara
      relation: supports
      locator: Oranges (Navel)
    - source_id: morton-orange
      relation: supports
      locator: Keeping Quality
  - id: investigate
    kind: recommendation
    statement: 'Separate HLB infection (asymmetrical leaf mottle across the midrib, yellow shoots, lopsided color-inverted fruit with up to 62 percent lower Brix-acid ratio and aborted brown seeds) from symmetric Fe/Zn/Mn interveinal chlorosis on new flushes, winter cold-soil N lockup on older leaves, and Phytophthora foot rot (gummy trunk lesions, sloughing white-stele fibrous roots above 10 to 20 propagules/cm³ soil, and rancid olive-brown lower-canopy fruit rot).'
    quantity:
      property: phytophthora_soil_threshold
      min: 10
      max: 20
      unit: propagules/cm3
    applicability:
      conditions: Also note physiological May-June marble-sized drop (<2 percent of blossoms need to set a full crop), 18-to-24-month spring leaf turnover, sooty mold/ant-farmed scale trails, and d-limonene peel dermatitis if peeling or harvesting in bulk.
    evidence:
    - source_id: uc-ipm-hlb
      relation: supports
      locator: 'Symptoms and Signs / Management'
    - source_id: uf-hlb-oj
      relation: supports
      locator: 'Abstract / Introduction'
    - source_id: uc-santa-clara
      relation: supports
      locator: 'Fertilizing / Common citrus pests'
    - source_id: uf-hs261
      relation: supports
      locator: 'Trunk Symptoms / Root Symptoms / Fruit Symptoms'
    - source_id: uf-cg009
      relation: supports
      locator: 'Sampling for Phytophthora Spp.'
    - source_id: uga-b804
      relation: supports
      locator: 'Fruit Shedding / Leaf Drop'
    - source_id: morton-orange
      relation: supports
      locator: Toxicity
  relations:
  - predicate: applies_to
    target: /crops/orange.md
---

# Harvest, taste-test, diagnose, and store orange fruit

Determine maturity by Brix-acid flavor instead of peel color, separate biotic diseases from nutrient or climate signals, and hold [sweet orange](../crops/orange.md) fruit on the tree or in cold storage.

## Taste-testing maturity and avoiding split peel

<a id="taste-maturity-vs-peel-color"></a>
Never pick an entire crop purely because skins turned bright orange or skip picking because warm spring weather turned late fruit green: peel orange coloration responds to cool nights rather than sugar-to-acid ratio, and `'Valencia'` oranges regularly **regreen** around the stem end while sweet and peak-ripe.[^uc-ipm-culture][^uc-santa-clara][^morton-orange] Because oranges do not continue ripening off the tree, pick and taste representative fruits until tartness drops and sweetness balances acidity (`8–12+ °Brix` windows vary by cultivar and climate; extract and freeze `'Valencia'` juice cleanly, whereas `'Washington Navel'` juice bitter-tastes rapidly after squeezing and is best eaten fresh).[^uc-santa-clara][^uf-citrus-overview][^uc-ipm-culture] Strip ripe fruit ahead of forecasted hard freezes (`26–28 °F` for several hours damages fruit).[^uga-b804]

<a id="irrigation-nutrition-fruit-quality"></a>
Balanced soil moisture and moderate fertility safeguard internal Brix-acid quality: excess nitrogen raises acid and yields thicker, greener, puffier peels, while overirrigation or dry-to-wet summer swings reduce soluble solids concentration and trigger late-summer fruit splitting during August–September downpours.[^uf-ss426][^uga-b804]

## Picking, cold holding, and processing

<a id="pick-dry-and-store"></a>
Pick oranges dry when possible using a firm pull-snap-twist motion (or clip stems flush when thin skin or wet foliage risks tearing).[^uf-citrus-overview] Store mature fruit on the tree across the harvest season without quality loss (`Oct–Jan` `'Hamlin'`, winter–spring Navels, `Mar–Oct` `'Valencia'`), and once harvested leave natural surface wax unwashed until eating.[^uf-citrus-overview][^uc-ipm-culture][^uf-hs132] Refrigerate fresh fruit for **4 to 6 weeks** at home (commercial cold storage reaches ~`3 months` at `52 °F` or up to **`5 months` at `36–39 °F`**), and freeze strained orange juice up to **`4 months`** in sealed containers.[^uc-ipm-culture][^morton-orange]

## Diagnostics and field investigation

<a id="investigate"></a>
Verify symptoms closely before spraying or fertilizing:

- **Yellow shoots & asymmetrical blotchy leaves:** Check both leaf halves across the midrib. **Huanglongbing (HLB)** shows blotchy yellow-green mottling that does *not* mirror across the midrib, corky veins, upright zinc-like flush, and small lopsided fruit with inverted stem-end greening, brown aborted seeds, and up to `62%` lower juice Brix/acid ratio (`1320%` spikes in undesirable γ-terpinene); contact state agricultural hotlines/Extension for PCR testing and quarantine compliance rather than mistaking HLB for fertilizer deficiency.[^uc-ipm-hlb][^uf-hlb-oj][^uc-santa-clara]
- **Uniform foliar chlorosis vs seasonal leaf drop:** General yellowing of older leaves during chilly wet winters commonly reflects cold-soil nitrogen lockup (resolving as soil warms), whereas interveinal yellowing on *new* flushes indicates `Fe`, `Zn`, or `Mn` deficiency (chelated foliar spray or soil iron chelates on calcareous sites).[^uc-santa-clara][^uga-b804] Heavy spring leaf shed of 18-to-24-month-old leaves or marble-sized May–June fruitlet drop (`<2%` of blossoms needed for a full crop) is normal unless accompanied by root stress.[^uga-b804]
- **Gummosis & root decline:** Scrape lower bark for gum-soaked brown cambium above or below the bud union (**foot rot**) and inspect feeder roots for soft, sloughing outer cortex leaving white threadlike steles (`>10–20` *Phytophthora* propagules/cm³ soil warrant management), plus olive-brown, rancid-smelling lower fruit splashed with *P. palmivora* (**brown rot**).[^uf-hs261][^uf-cg009]
- **Black soot & skin irritation:** Black sooty mold flags ant-protected honeydew insects (scales, whiteflies, mealybugs, aphids) — band trunks over protective wrap and trim ground-touching branches first.[^uc-santa-clara] Wear gloves when bulk-peeling or harvesting because peel oils (`~90%` *d*-limonene) can trigger contact dermatitis.[^morton-orange]

[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Citrus](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^uc-santa-clara]: [UC Master Gardeners of Santa Clara County — Growing Great Citrus](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus).
[^uf-ss426]: [UF/IFAS Extension (SS426 / SL 207) — Irrigation, Nutrition, and Citrus Fruit Quality](https://ask.ifas.ufl.edu/publication/SS426/pdf).
[^uf-hs261]: [UF/IFAS Extension (HS261 / HS-1015) — Field Diagnosis and Management of Phytophthora Diseases](https://ask.ifas.ufl.edu/publication/HS261/pdf).
[^uf-cg009]: [UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot](https://ask.ifas.ufl.edu/publication/CG009/pdf).
[^uf-hlb-oj]: [Dagulo et al. 2010 (UF/IFAS SWFREC) — Chemical Characterization of Orange Juice from Trees Infected with Citrus Greening (HLB)](https://swfrec.ifas.ufl.edu/hlb/database/pdf/00002046.pdf).
[^uf-citrus-overview]: [UF/IFAS Gardening Solutions — Citrus](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/citrus/).
[^uf-hs132]: [UF/IFAS Extension (HS132 / HS867) — Citrus Culture in the Home Landscape](https://ask.ifas.ufl.edu/publication/HS132/pdf).
[^uga-b804]: [UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/).
[^morton-orange]: [Purdue NewCROP / Morton (1987) — Orange (Citrus sinensis)](https://hort.purdue.edu/newcrop/morton/orange.html).
