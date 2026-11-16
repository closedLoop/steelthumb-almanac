---
type: Procedure
title: 'Establish, graft-match, prop, and thin mandarin trees'
description: 'Select certified cold-hardy or hybrid-compatible rootstocks without crossing HLB quarantines, plant high on warm-draining soil, provide cross-pollenizers for self-incompatible cultivars, prop drooping satsuma scaffolds, and hand-thin alternate-bearing fruit.'
status: draft
sources:
- id: uga-b804
  title: 'UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia'
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: uf-ch116
  title: 'UF/IFAS Extension (CH116 / HS195) — The Satsuma Mandarin'
  resource: https://ask.ifas.ufl.edu/publication/CH116/pdf
- id: uf-hs1308
  title: 'UF/IFAS Extension (HS1308 / HS1334) — Backyard Citrus Rootstocks and Nursery Propagation'
  resource: https://ask.ifas.ufl.edu/publication/HS1308/pdf
- id: uf-hs1260
  title: 'UF/IFAS Extension (HS1260 / HS1261) — Rootstocks for Commercial Citrus Production in Florida'
  resource: https://ask.ifas.ufl.edu/publication/HS1260/pdf
- id: uf-cg009
  title: 'UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot'
  resource: https://ask.ifas.ufl.edu/publication/CG009/pdf
- id: uf-ch082
  title: 'UF/IFAS Extension (CH082 / HS182) — Pollination of Citrus Hybrids'
  resource: https://ask.ifas.ufl.edu/publication/CH082/pdf
- id: tamu-citrus
  title: 'Texas A&M AgriLife Extension — Texas Citrus Home Fruit Production'
  resource: https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/
- id: lsu-satsuma-prune
  title: 'LSU AgCenter — Pruning a Satsuma Tree'
  resource: https://www.lsuagcenter.com/portals/blogs/southerngarden/pruning-satsuma-tree
- id: lsu-pub1234
  title: 'LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana'
  resource: https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf
- id: lsu-cold
  title: 'LSU AgCenter — Protect Your Citrus Trees From the Cold'
  resource: https://apps.lsuagcenter.com/news_archive/2014/January/headline_news/Protect-your-citrus-trees-from-the-cold.htm
- id: nsw-thinning
  title: 'NSW DPI (Primefact 789) — Hand Thinning Citrus'
  resource: https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0003/242814/Hand-thinning-citrus.pdf
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: uc-ipm-culture
  title: 'UC IPM — Cultural Tips for Growing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/
- id: ccpp-budwood
  title: 'UC Citrus Clonal Protection Program (CCPP) — Disease-Tested Budwood Supply'
  resource: https://www.ccnb.info/page.php?s=2&c=3
- id: cdfa-acp
  title: 'California Department of Food and Agriculture (CDFA) — Asian Citrus Psyllid & HLB Quarantine Advisory'
  resource: https://www.cdfa.ca.gov/plant/factsheets/ACP_FactSheet.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: certified-stock-and-rootstock-match
    kind: recommendation
    statement: 'Acquire certified disease-free budded trees from indoor screenhouse nurseries (never propagate hobby budwood outside regulated budwood programs or across ACP/HLB quarantines), match mandarin hybrids carefully against graft-incompatible trifoliate or citrange rootstocks, and check soil pH and Phytophthora pressure before choosing Rubidoux, Flying Dragon, Swingle, or Cleopatra.'
    applicability:
      conditions: Hybrids such as Fallglo, Minneola, Murcott, Orlando, Robinson, Sunburst, and Temple exhibit documented rootstock-scion graft incompatibilities; never plant Cleopatra mandarin in Phytophthora-infested reset soils, and avoid trifoliate stocks on alkaline/saline sites.
    evidence:
    - source_id: ccpp-budwood
      relation: supports
      locator: About CCPP Budwood
    - source_id: cdfa-acp
      relation: supports
      locator: Quarantine Compliance
    - source_id: uc-ipm-hlb
      relation: supports
      locator: Prevention and Certified Stock
    - source_id: uf-hs1308
      relation: supports
      locator: Rootstock Compatibility
    - source_id: uf-hs1260
      relation: supports
      locator: 'Trifoliate / Cleopatra Adaptation and Polyembryony'
    - source_id: uf-cg009
      relation: supports
      locator: Rootstock Selection
    - source_id: tamu-citrus
      relation: supports
      locator: Rootstocks and Salinity
  - id: drainage-spacing-and-freeze-site
    kind: recommendation
    statement: 'Plant mandarins on warm south or southeast slopes passing a 24-to-36-hour posthole drainage check (pH 6.0 to 7.0, tolerant to 8.0 on adapted rootstocks), keep the bud union at least 6 inches above soil level, space trees 8 to 15 ft apart (or 15 x 20 ft commercially for satsuma), and mound temporary 15-inch winter soil banks over young unions from Thanksgiving to March.'
    quantity:
      property: minimum_bud_union_height_in
      value: 6
      unit: in
    applicability:
      conditions: Mature satsumas occupy 20 to 30 ft diameters on standard cold-hardy rootstocks vs under 7 ft on Flying Dragon dwarfing stock; keep bare trunks clear of lawn trimmers and mulch.
    evidence:
    - source_id: tamu-citrus
      relation: supports
      locator: 'Site Selection / Soil Drainage / Cold Protection'
    - source_id: uga-b804
      relation: supports
      locator: 'Site Selection / Planting / Freeze Banks'
    - source_id: uf-cg009
      relation: supports
      locator: Prevention
    - source_id: lsu-pub1234
      relation: supports
      locator: 'Spacing / Soil Reaction'
    - source_id: uf-ch116
      relation: supports
      locator: 'Spacing / Tree Size'
  - id: pollination-propping-and-prune-timing
    kind: recommendation
    statement: 'Interplant self-incompatible mandarin hybrids (Clementine, Orlando, Sunburst, Page, Robinson) within three trees of a compatible pollenizer plus honeybees, prop drooping loaded satsuma scaffolds with forked stakes or ropes, and defer freeze-damage pruning until June 1 (light annual pruning only in late February to March).'
    applicability:
      conditions: Self-fruitful satsumas stay nearly seedless only when isolated from cross-compatible seeded pollenizers; maintain 12-to-18-inch soil-to-skirt clearance to stop Phytophthora splashing.
    evidence:
    - source_id: uf-ch082
      relation: supports
      locator: 'Compatibility Groups / Pollenizer Ratio'
    - source_id: uga-b804
      relation: supports
      locator: 'Pollination / Limb Support'
    - source_id: lsu-satsuma-prune
      relation: supports
      locator: Pruning and Cold-Damage Timing
    - source_id: uc-ipm-culture
      relation: supports
      locator: Pruning and Weed Control
  - id: alternate-bearing-thinning
    kind: recommendation
    statement: 'Thin alternate-bearing mandarins (Murcott, Imperial, Dancy) after natural late-spring drop when fruitlets reach 25 to 40 mm by removing 20 to 30 percent of fruitlets — spacing Murcott down to 3 to 4 fruit and Imperial down to 8 to 15 fruit per 0.125 m³ canopy frame.'
    quantity:
      property: hand_thinning_removal_percent
      min: 20
      max: 30
      unit: '%'
    applicability:
      conditions: Leaving overloaded on-year crops exhausts carbohydrate reserves and severely depresses the following spring bloom while crowding small, poorly colored fruit.
    evidence:
    - source_id: nsw-thinning
      relation: supports
      locator: 'When to Thin / Imperial and Murcott Counts / Technique'
    - source_id: lsu-cold
      relation: supports
      locator: Pre-Freeze Watering and Harvest Protection
  relations:
  - predicate: applies_to
    target: /crops/mandarin.md
---

# Establish, graft-match, prop, and thin mandarin trees

Use this procedure to verify HLB quarantine and rootstock graft compatibility, site and plant [mandarin](../crops/mandarin.md) trees for freeze survival, arrange cross-pollenizers, and thin heavy alternate-bearing loads.

## Source certified stock & match rootstocks

<a id="certified-stock-and-rootstock-match"></a>
Purchase budded trees exclusively from state-certified indoor nursery stock (pathogen-tested CCPP or equivalent clean budwood) and never propagate unregistered backyard cuttings or transport citrus plants across ACP/HLB quarantine lines.[^ccpp-budwood][^cdfa-acp][^uc-ipm-hlb] Unlike sweet oranges, several mandarin hybrids (`'Fallglo'`, `'Minneola'`, `'Murcott'`, `'Orlando'`, `'Robinson'`, `'Sunburst'`, `'Temple'`) show direct **graft incompatibility** with trifoliate orange and certain citrange stocks—confirm exact scion/rootstock pairing before buying.[^uf-hs1308]

For cold-hardy satsuma production, `Poncirus trifoliata` selections maximize freeze tolerance (`'Rubidoux'` standard vigorous vs `'Flying Dragon'` `<7 ft` dwarfing), provided soils are low-salt and slightly acid-to-neutral; avoid trifoliate stocks on calcareous/saline sites, use `'Swingle'` only on lower-pH soils with *Phytophthora* tolerance, and never plant `'Cleopatra'` mandarin on wet *Phytophthora* reset sites.[^uf-ch116][^uf-hs1260][^uf-cg009][^tamu-citrus]

## Site, spacing, and winter trunk protection

<a id="drainage-spacing-and-freeze-site"></a>
Choose a sunny south- or southeast-facing location whose posthole drains completely within **24–36 hours** (`pH 6.0–7.0` ideal, up to `8.0` only with non-trifoliate stock).[^tamu-citrus][^lsu-pub1234] Set the rootball flush or slightly mounded so the graft union stands **at least `6 inches`** above finished soil grade, keep a `3–4 ft` weed-free bare ring clear of mulch contact on the trunk, and space trees `8–15 ft` apart (`15 × 20 ft` commercial satsuma; mature standard trees reach `20–30 ft` span vs `<7 ft` on `'Flying Dragon'`).[^uga-b804][^uf-cg009][^uf-ch116][^lsu-pub1234] Water young trees deeply without saturating roots (`1.0–1.5 in/week` baseline when dry) and mound temporary **`15-inch` clean soil banks** (Thanksgiving to March, no organic mulch inside the bank) over tender young graft unions where hard freezes occur.[^tamu-citrus][^uga-b804][^lsu-cold]

## Pollination, canopy propping, and freeze pruning

<a id="pollination-propping-and-prune-timing"></a>
Plant self-incompatible cultivars (`'Clementine'`, `'Orlando'`, `'Sunburst'`, `'Page'`, `'Robinson'`, `'Minneola'`) within **3 trees** of a cross-compatible pollenizer (`'Murcott'`, `'Temple'`, or compatible mandarin — plus `1 honeybee colony per 2 acres` in commercial blocks), while keeping satsumas isolated if you want seedless fruit.[^uf-ch082][^uga-b804] Because satsuma has a naturally drooping habit, support heavily loaded limbs with forked stakes, ropes, or T-posts before branches split or drag on the soil.[^uf-ch116][^lsu-satsuma-prune][^uga-b804] Prune minimally after late-winter freeze threat passes (late February–March) to keep skirts `12–18 inches` clear of soil; wait until **June 1** before cutting freeze-injured trees so true live-wood regrowth demarcates clearly.[^lsu-satsuma-prune][^uc-ipm-culture]

## Thinning to break alternate bearing

<a id="alternate-bearing-thinning"></a>
For biennial cultivars (`'Murcott'`, `'Imperial'`, `'Dancy'`), thin immediately after late-spring/early-summer physiological drop when remaining fruitlets measure **25–40 mm** (`25–35 mm` on `'Murcott'`): twist or snap out **`20–30%`** of the crop—removing blemished, sunburned, undersized, and inner-cluster fruit down to **`3–4` fruit per `0.125 m³` (`50 cm` cube) frame** on `'Murcott'` or **`8–15` fruit per frame** on `'Imperial'`—so carbohydrate reserves recharge for next season bloom and remaining fruit sizes up cleanly.[^nsw-thinning][^lsu-cold]

[^uga-b804]: [UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/).
[^uf-ch116]: [UF/IFAS Extension (CH116 / HS195) — The Satsuma Mandarin](https://ask.ifas.ufl.edu/publication/CH116/pdf).
[^uf-hs1308]: [UF/IFAS Extension (HS1308 / HS1334) — Backyard Citrus Rootstocks and Nursery Propagation](https://ask.ifas.ufl.edu/publication/HS1308/pdf).
[^uf-hs1260]: [UF/IFAS Extension (HS1260 / HS1261) — Rootstocks for Commercial Citrus Production in Florida](https://ask.ifas.ufl.edu/publication/HS1260/pdf).
[^uf-cg009]: [UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot](https://ask.ifas.ufl.edu/publication/CG009/pdf).
[^uf-ch082]: [UF/IFAS Extension (CH082 / HS182) — Pollination of Citrus Hybrids](https://ask.ifas.ufl.edu/publication/CH082/pdf).
[^tamu-citrus]: [Texas A&M AgriLife Extension — Texas Citrus Home Fruit Production](https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/).
[^lsu-satsuma-prune]: [LSU AgCenter — Pruning a Satsuma Tree](https://www.lsuagcenter.com/portals/blogs/southerngarden/pruning-satsuma-tree).
[^lsu-pub1234]: [LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana](https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf).
[^lsu-cold]: [LSU AgCenter — Protect Your Citrus Trees From the Cold](https://apps.lsuagcenter.com/news_archive/2014/January/headline_news/Protect-your-citrus-trees-from-the-cold.htm).
[^nsw-thinning]: [NSW DPI (Primefact 789) — Hand Thinning Citrus](https://www.dpi.nsw.gov.au/__data/assets/pdf_file/0003/242814/Hand-thinning-citrus.pdf).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Citrus](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/).
[^ccpp-budwood]: [UC Citrus Clonal Protection Program (CCPP) — Disease-Tested Budwood Supply](https://www.ccnb.info/page.php?s=2&c=3).
[^cdfa-acp]: [California Department of Food and Agriculture (CDFA) — Asian Citrus Psyllid & HLB Quarantine Advisory](https://www.cdfa.ca.gov/plant/factsheets/ACP_FactSheet.pdf).
