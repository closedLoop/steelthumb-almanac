---
type: Procedure
title: 'Establish, space, rootstock-match, and irrigate grapefruit trees'
description: 'Source certified HLB-free budded grapefruit suited to regional heat units, select rootstocks for salinity, clay, CTV, and Phytophthora pressure, space generously for wide canopies, plant proud with >= 6 in union clearance, and manage irrigation and micronutrients without wetting trunks.'
status: draft
sources:
- id: ccpp-budwood
  title: 'UC Citrus Clonal Protection Program (CCPP) — Disease-Tested Budwood Supply'
  resource: https://www.ccnb.info/page.php?s=2&c=3
- id: cdfa-acp
  title: 'California Department of Food and Agriculture (CDFA) — Asian Citrus Psyllid & HLB Quarantine Advisory'
  resource: https://www.cdfa.ca.gov/plant/factsheets/ACP_FactSheet.pdf
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: az-1925
  title: 'University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf
- id: morton-grapefruit
  title: 'Purdue NewCROP / Morton (1987) — Grapefruit (Citrus paradisi)'
  resource: https://hort.purdue.edu/newcrop/morton/grapefruit.html
- id: tamu-citrus
  title: 'Texas A&M AgriLife Extension — Texas Citrus Home Fruit Production'
  resource: https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/
- id: uf-hs1260
  title: 'UF/IFAS Extension (HS1260 / HS1261) — Rootstocks for Commercial Citrus Production in Florida'
  resource: https://ask.ifas.ufl.edu/publication/HS1260/pdf
- id: uf-cg009
  title: 'UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot'
  resource: https://ask.ifas.ufl.edu/publication/CG009/pdf
- id: lsu-pub1234
  title: 'LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana'
  resource: https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf
- id: uga-b804
  title: 'UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia'
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: uc-santa-clara
  title: 'UC Master Gardeners of Santa Clara County — Growing Great Citrus'
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus
- id: uc-ipm-culture
  title: 'UC IPM — Cultural Tips for Growing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: heat-site-and-rootstock-match
    kind: recommendation
    statement: 'Source certified HLB/CTV-free budded grapefruit matched to climate heat units (true Marsh, Rio Red, or Star Ruby in hot summer interiors vs Oroblanco/Melogold in cool coastal zones), verify 24-to-36-hour posthole drainage, and match rootstocks to local CTV, clay, high-pH salinity, and Phytophthora risks.'
    quantity:
      property: posthole_drainage_limit_hours
      min: 24
      max: 36
      unit: h
    applicability:
      conditions: Swingle citrumelo excels in CTV-positive neutral-to-acid sands with Phytophthora pressure but suffers Fe chlorosis and dwarfing on heavy calcareous clay where tristeza-free sour orange thrives; avoid Cleopatra on Phytophthora reset sites and trifoliate on high-salinity soils; respect ACP/HLB quarantine lines strictly.
    evidence:
    - source_id: ccpp-budwood
      relation: supports
      locator: Pathogen-Tested Budwood
    - source_id: cdfa-acp
      relation: supports
      locator: Quarantine Compliance
    - source_id: uc-ipm-hlb
      relation: supports
      locator: Certified Stock and Prevention
    - source_id: az-1925
      relation: supports
      locator: 'Cultivars / Soil and Rootstocks'
    - source_id: tamu-citrus
      relation: supports
      locator: 'Drainage / Salinity and Rootstocks'
    - source_id: morton-grapefruit
      relation: supports
      locator: 'Soils / Rootstocks'
    - source_id: uf-hs1260
      relation: supports
      locator: Swingle and Cleopatra Adaptation
  - id: wide-spacing-and-high-planting
    kind: recommendation
    statement: 'Space standard grapefruit trees 15 to 20+ ft apart in residences and 20 to 40 ft across fertile Gulf canopies (commercial rows 15 x 24 ft or wider on vigorous stocks), plant slightly proud with the bud union at least 6 inches above soil grade, and paint young bark or mound 15-inch winter soil banks where freeze risk exists.'
    quantity:
      property: minimum_bud_union_height_in
      value: 6
      unit: in
    applicability:
      conditions: Grapefruit crowns reach greater canopy diameter than satsuma mandarins and are less cold hardy than satsumas (wood injury near 20 to 24 °F).
    evidence:
    - source_id: lsu-pub1234
      relation: supports
      locator: 'Spacing (Grapefruit vs Satsuma)'
    - source_id: az-1925
      relation: supports
      locator: 'Spacing and Tree Size'
    - source_id: uf-cg009
      relation: supports
      locator: Bud Union Height
    - source_id: uga-b804
      relation: supports
      locator: 'Planting / Bark Protection / Cold Tolerance'
    - source_id: tamu-citrus
      relation: supports
      locator: Cold Protection Banking
  - id: dry-trunk-irrigation-and-micronutrients
    kind: recommendation
    statement: 'Irrigate deeply to wet the widening root zone without keeping trunks wet or roots waterlogged (4 to 6 inches monthly in summer as top 3 to 6 inches dry), keep turf and mulch 12 inches back from bark, supply balanced split nitrogen plus chelated Zn/Mn/Fe on alkaline soils, and strip rootstock suckers below the bud union.'
    quantity:
      property: clear_trunk_zone_radius_in
      value: 12
      unit: in
    applicability:
      conditions: Limit post-freeze pruning until late spring regrowth stabilizes; lift low limbs 12 to 18 inches above soil to prevent brown-rot splashing while guarding exposed interior bark against desert sunburn.
    evidence:
    - source_id: uc-santa-clara
      relation: supports
      locator: 'Watering / Fertilizing'
    - source_id: uc-ipm-culture
      relation: supports
      locator: 'Irrigation / Weed Control / Sucker Removal'
    - source_id: az-1925
      relation: supports
      locator: 'Micronutrients / Sunburn / Star Ruby Care'
  relations:
  - predicate: applies_to
    target: /crops/grapefruit.md
---

# Establish, space, rootstock-match, and irrigate grapefruit trees

Use this procedure to match [grapefruit](../crops/grapefruit.md) heat-unit and soil chemistry requirements to certified clonal rootstocks, lay out generous wide-canopy spacing, and maintain root-zone moisture without crown saturation.

## Heat site, certified stock, and rootstock checks

<a id="heat-site-and-rootstock-match"></a>
Choose the hottest sunny spot in the yard or orchard (`>= 6–8 hours` full summer sun; reserve cool coastal gardens for `'Oroblanco'` or `'Melogold'`), confirm soil drains within **`24–36 hours`** via a posthole test, and obtain certified HLB/CTV-free trees grown inside regulated screenhouses without moving backyard cuttings or plants across ACP/HLB quarantines.[^ccpp-budwood][^cdfa-acp][^uc-ipm-hlb][^tamu-citrus][^uc-santa-clara] Match rootstock deliberately to chemistry and soil disease history:

- **CTV-free high-pH / calcareous / heavy or saline soils (Texas, Arizona):** **`Sour orange`** handles heavy clay, `pH 6.0–8.0`, and salinity well while delivering thin-peeled fruit, whereas **`Swingle citrumelo`** suffers severe iron chlorosis and stunting on calcareous clays and high salinity.[^az-1925][^tamu-citrus][^morton-grapefruit]
- **CTV-endemic / sandy / *Phytophthora* reset sites (Florida, coastal humid zones):** **`Swingle citrumelo`** (on acidic-to-neutral sands) and *Phytophthora*-tolerant stocks outlast `'Cleopatra'` mandarin, especially for delicate **`'Star Ruby'`** scions.[^uf-hs1260][^uf-cg009][^az-1925]

## Generous spacing, proud planting, and cold protection

<a id="wide-spacing-and-high-planting"></a>
Allow room for vigorous spreading trees: space standard grapefruit **`15–20+ ft`** apart at home (`20–40 ft` spread in humid Gulf loam vs `14–20 ft` managed/semi-dwarf canopies).[^lsu-pub1234][^az-1925] Tease outer circling roots (trim `1 in` of overly tight container media), set the rootball slightly proud of surrounding soil so the bud union stays **at least `6 inches`** above grade, paint young lower trunks with diluted `50:50` white interior latex in hot desert zones to prevent sunscald, and pile clean **`15-inch` soil banks** around young trunks from Thanksgiving to March in marginal freeze belts (`20–24 °F` wood limit).[^uf-cg009][^uga-b804][^tamu-citrus][^az-1925]

## Deep irrigation, micronutrient balance, and canopy clearance

<a id="dry-trunk-irrigation-and-micronutrients"></a>
Soak deeply (`4–6 in/month` summer baseline in semi-arid climates) as the top `3–6 inches` dry rather than running frequent shallow sprinkles against the trunk, and keep mulch, gravel, and turf at least **`12 inches` away from the trunk flare**.[^uc-santa-clara][^uc-ipm-culture] On alkaline soils (`pH > 7.2`), supplement spring flushes with chelated iron (`Fe-EDDHA`), zinc, and manganese alongside split seasonal nitrogen, snap off thorny rootstock suckers below the bud union, skirt low limbs `12–18 inches` clear of soil splash, and leave upper canopy shaded against desert bark sunburn.[^az-1925][^uc-ipm-culture]

[^ccpp-budwood]: [UC Citrus Clonal Protection Program (CCPP) — Disease-Tested Budwood Supply](https://www.ccnb.info/page.php?s=2&c=3).
[^cdfa-acp]: [California Department of Food and Agriculture (CDFA) — Asian Citrus Psyllid & HLB Quarantine Advisory](https://www.cdfa.ca.gov/plant/factsheets/ACP_FactSheet.pdf).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^az-1925]: [University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona](https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf).
[^morton-grapefruit]: [Purdue NewCROP / Morton (1987) — Grapefruit (Citrus paradisi)](https://hort.purdue.edu/newcrop/morton/grapefruit.html).
[^tamu-citrus]: [Texas A&M AgriLife Extension — Texas Citrus Home Fruit Production](https://aggie-horticulture.tamu.edu/fruit-nut/fact-sheets/citrus/).
[^uf-hs1260]: [UF/IFAS Extension (HS1260 / HS1261) — Rootstocks for Commercial Citrus Production in Florida](https://ask.ifas.ufl.edu/publication/HS1260/pdf).
[^uf-cg009]: [UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot](https://ask.ifas.ufl.edu/publication/CG009/pdf).
[^lsu-pub1234]: [LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana](https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf).
[^uga-b804]: [UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/).
[^uc-santa-clara]: [UC Master Gardeners of Santa Clara County — Growing Great Citrus](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus).
[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Citrus](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/).
