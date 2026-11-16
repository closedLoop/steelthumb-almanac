---
type: Crop
title: 'Orange / Sweet Orange (Citrus x sinensis)'
description: 'Clonal subtropical citrus grown on budded rootstocks; requires HLB and Asian citrus psyllid biosecurity, well-drained aerobic root zones, and Brix-acid taste testing rather than rind color alone.'
status: draft
sources:
- id: grin-orange
  title: 'USDA-ARS GRIN-Global Taxonomy — Citrus x sinensis (L.) Osbeck'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10782
- id: uf-hs1308
  title: 'UF/IFAS Extension (HS1308) — 2026–2029 Florida Citrus Production Guide: Rootstock and Scion Selection'
  resource: https://ask.ifas.ufl.edu/publication/HS1308/pdf
- id: uf-hs1260
  title: 'UF/IFAS Extension (HS1260 / SP248) — Florida Citrus Rootstock Selection Guide, 5th Edition'
  resource: https://ask.ifas.ufl.edu/publication/HS1260/pdf
- id: uf-hs132
  title: 'UF/IFAS Extension (HS132 / HS-867) — Citrus Culture in the Home Landscape'
  resource: https://ask.ifas.ufl.edu/publication/HS132/pdf
- id: uf-cg009
  title: 'UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot'
  resource: https://ask.ifas.ufl.edu/publication/CG009/pdf
- id: uc-ipm-culture
  title: 'UC IPM — Cultural Tips for Growing Citrus'
  resource: https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: uc-santa-clara
  title: 'UC Master Gardeners of Santa Clara County — Growing Great Citrus'
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus
- id: ccpp-budwood
  title: 'California Citrus Nursery Board / UC Riverside — Citrus Clonal Protection Program (CCPP)'
  resource: https://www.ccnb.info/page.php?s=2&c=3
- id: uga-b804
  title: 'UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia'
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: morton-orange
  title: 'Purdue NewCROP / Morton (1987) — Orange (Citrus sinensis)'
  resource: https://hort.purdue.edu/newcrop/morton/orange.html
- id: az-1925
  title: 'University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo for Southern Arizona'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-taxon
    kind: descriptive
    statement: 'Sweet orange (Citrus x sinensis (L.) Osbeck) is a cultigen hybrid derived from ancestral pummelo and mandarin parentage that is unknown in the wild; unlike sour orange (Citrus x aurantium), sweet orange has a solid central axis and sweet-tart juice across early (Hamlin, Navel), midseason (Pineapple, Midsweet), blood (Moro), and late (Valencia) cultivar groups.'
    applicability:
      conditions: Subtropical climates with warm growing seasons (55 to 100 °F) and cool nights or dry-heat regimes matched to scion selection; hard freezes in the low to mid 20s °F damage mature wood and 26 to 28 °F freezes fruit.
    evidence:
    - source_id: grin-orange
      relation: supports
      locator: Taxon Detail
    - source_id: morton-orange
      relation: supports
      locator: 'Description / Origin and Distribution / Varieties / Climate'
    - source_id: uf-hs132
      relation: supports
      locator: 'Sweet Orange / Table 1'
    - source_id: uga-b804
      relation: supports
      locator: 'Sweet Oranges / Cold Hardiness'
  - id: clonal-budded-rootstock
    kind: recommendation
    statement: 'Plant vegetatively budded scions on clean pathogen-tested rootstocks from USDA-certified or CCPP-registered nurseries rather than seed or backyard cuttings; although sweet orange produces polyembryonic nucellar seedlings that often come true to type, unbudded seedlings are heavily thorned, slow to bear, and vulnerable to Phytophthora foot rot.'
    applicability:
      conditions: Bud union should sit high (>6 in above finished soil line) on a rootstock matched to soil drainage, salinity, tristeza virus pressure, and desired tree stature.
    evidence:
    - source_id: uc-santa-clara
      relation: supports
      locator: Plant selection
    - source_id: uf-hs1308
      relation: supports
      locator: 'Soil Characteristics / Rootstock-Scion Combination'
    - source_id: uf-hs1260
      relation: supports
      locator: 'How to Use the Rootstock Selection Guide [3]'
    - source_id: ccpp-budwood
      relation: supports
      locator: 'Introduction of Citrus Varieties / Disease Diagnosis'
    - source_id: uga-b804
      relation: supports
      locator: 'Rootstock Selection / Purchasing Trees'
    - source_id: uf-cg009
      relation: supports
      locator: 'Cultural Practices to Manage P. nicotianae'
    - source_id: morton-orange
      relation: supports
      locator: Propagation
  - id: aerobic-root-zone-salinity
    kind: recommendation
    statement: 'Site sweet oranges in full sun on deep, rapidly draining soil at optimum pH 5.5 to 6.5 (tolerating pH 6.0 to 7.0 or higher only on adapted rootstocks) and irrigate deeply without trunk wetting or root saturation; poorly aerated wet soils trigger Phytophthora root and foot rot, whereas Carrizo, C-35, and Swingle rootstocks struggle in high-pH and saline soils.'
    quantity:
      property: soil_ph_optimum
      min: 5.5
      max: 6.5
      unit: pH
    applicability:
      conditions: Mature oranges need roughly 4 to 6 in of water per summer month while keeping grass, organic mulch, and emitters 12 in or more off the trunk.
    evidence:
    - source_id: uf-hs132
      relation: supports
      locator: 'Nutrition / Weed Management'
    - source_id: uf-hs1308
      relation: supports
      locator: Soil Characteristics
    - source_id: uf-cg009
      relation: supports
      locator: Cultural Practices to Manage P. nicotianae
    - source_id: uc-ipm-culture
      relation: supports
      locator: 'Site Selection / Watering'
    - source_id: uga-b804
      relation: supports
      locator: 'Site Selection and Spacing / Care of the Bearing Tree'
    - source_id: morton-orange
      relation: supports
      locator: Soil
  - id: hlb-psyllid-biosecurity
    kind: recommendation
    statement: 'Inspect sweet orange flush routinely for Asian citrus psyllid (Diaphorina citri) and Huanglongbing (HLB, Candidatus Liberibacter asiaticus), respect all state quarantine movement bans on nursery trees, budwood, leaves, and uncleaned fruit, and remove confirmed HLB-positive trees where eradication applies because infected sweet orange has no cure.'
    applicability:
      conditions: Asymmetrical blotchy leaf mottle across the midrib, yellow shoots, lopsided color-inverted fruit, and low Brix-to-acid ratio separate HLB from symmetric micronutrient chlorosis.
    evidence:
    - source_id: uc-ipm-hlb
      relation: supports
      locator: 'Symptoms and Signs / Comments on the Disease / Management'
    - source_id: uc-santa-clara
      relation: supports
      locator: Other citrus pests
    - source_id: uga-b804
      relation: supports
      locator: Purchasing Trees
    - source_id: ccpp-budwood
      relation: supports
      locator: 'Introduction of Citrus Varieties / Registration'
  - id: brix-acid-taste-maturity
    kind: descriptive
    statement: 'Do not judge sweet orange ripeness by peel color alone: orange rind pigments develop in response to cool nights while juice sweetness depends on rising soluble solids (°Brix) and declining citric acid on the tree—so late Valencia fruit regularly regreens in warm summer while still peak-ripe, and no sugar accumulation continues after picking.'
    applicability:
      conditions: Taste-test fruit across cultivar windows (Hamlin and Navels Oct–Jan/May; Valencia Mar–Oct); store ripe fruit on the tree or refrigerated for 4 to 6 weeks in home fridges (3 to 5 months at 36 to 39 °F commercially).
    evidence:
    - source_id: uc-ipm-culture
      relation: supports
      locator: Harvesting and Storing
    - source_id: uc-santa-clara
      relation: supports
      locator: 'Fruit development and harvesting / Oranges'
    - source_id: morton-orange
      relation: supports
      locator: 'Varieties / Keeping Quality'
    - source_id: uf-hs132
      relation: supports
      locator: Table 1
    - source_id: az-1925
      relation: supports
      locator: 'Grapefruit, Pummelo and Drug Interactions'
---

# Orange (*Citrus × sinensis*)

<a id="identity-taxon"></a>
Sweet orange (*Citrus × sinensis* (L.) Osbeck) is an ancient domesticated hybrid of *Citrus maxima* and *Citrus reticulata* ancestry unknown in the wild, physically distinguished from sour orange (*Citrus × aurantium*) by its solid central core and low-bitterness sweet-tart pulp.[^grin-orange][^morton-orange] Cultivars fall into four harvest-and-use groups: seedless eating **navels** (`'Washington Navel'`, `'Cara Cara'` pink-fleshed, `'Southern Frost'` — note navel juice turns bitter after squeezing due to limonin), early **juice types** (`'Hamlin'`, early Valencia somaclones `'EV1'`/`'EV2'`), **midseason** cultivars (`'Pineapple'`, `'Midsweet'`, anthocyanin-rich `'Moro'` blood oranges needing cool nights for full internal color), and **late `'Valencia'`** strains carrying overlapping crops into summer.[^morton-orange][^uf-hs132][^uga-b804][^uc-santa-clara]

<a id="clonal-budded-rootstock"></a>
Although sweet orange seeds are polyembryonic (often producing maternal nucellar seedlings), growers plant **clonal budwood grafted onto selected rootstocks** from USDA-certified, state-registered, or CCPP-indexed screenhouse nurseries rather than seedling trees or backyard cuttings.[^morton-orange][^uf-hs1260][^ccpp-budwood][^uga-b804] Budded trees fruit within 2 to 4 years with fewer thorns, dwarfing or vigor control, and root-disease protection that seedling sweet orange lacks.[^morton-orange][^uf-cg009][^uga-b804] Rootstock choice alters tree size, freeze survival, disease risk, and Brix: `'Carrizo'` and `'Swingle'` suit well-drained acid-to-neutral loams (`'US-812'`, `'US-942'`, `'SuperSour 1–5'`, and `'UFR-4'`/`'5'` offer stronger HLB/blight performance in Florida), whereas `'Sour orange'` stays restricted to tristeza-free calcareous or heavy soils and `'Poncirus trifoliata'` (`'Rubidoux'`, `'Flying Dragon'`) is reserved for colder freeze-prone sites without high salinity.[^uf-hs1308][^uf-hs1260][^uga-b804]

<a id="aerobic-root-zone-salinity"></a>
Sweet orange trees require full sun and deep, internally well-drained soil (optimal **pH 5.5 to 6.5** per UF/IFAS; tolerating pH 6.0 to 7.0 in Georgia and up to pH 8.0 in Texas where salt/caliche stay low).[^uf-hs132][^uga-b804][^uc-ipm-culture] High water tables (within `30 in` / `78 cm` of the surface in Egyptian orchard trials), low planting mounds, trunk-wetting lawn sprinklers, or organic mulch piled against bark invite *Phytophthora nicotianae* and *P. palmivora* foot rot and fibrous root rot.[^morton-orange][^uf-hs132][^uf-cg009] Match salinity and alkalinity carefully: `'Cleopatra'` mandarin and `'Volkamer'` lemon tolerate high pH/calcareous conditions better than `'Carrizo'`, `'C-35'`, and `'Swingle'` (which develop iron chlorosis and salt decline), yet `'Cleopatra'` is foot-rot-susceptible on wet flatwoods soils.[^uf-hs1308][^uf-cg009]

<a id="hlb-psyllid-biosecurity"></a>
Never move citrus propagation wood, potted trees, or leafy fruit across quarantine boundaries: both Huanglongbing (**HLB**, caused by *Candidatus* Liberibacter asiaticus) and **citrus canker** devastate sweet oranges worldwide with no chemical cure once established.[^uc-ipm-hlb][^uga-b804] Routine monitoring targets the **Asian citrus psyllid** (*Diaphorina citri*), whose nymphs feed on unfolding spring/summer flush and excrete distinctive curly white waxy tubules, alongside PCR confirmation when asymmetrical foliar mottling or misshapen fruit appear.[^uc-ipm-hlb][^uc-santa-clara]

<a id="brix-acid-taste-maturity"></a>
Peel orange color is an unreliable ripeness gauge because cool night temperatures destroy rind chlorophyll regardless of sugar-to-acid ratio: early fruit can look orange while mouth-puckeringly sour, and late `'Valencia'` fruit often **regreens** at the stem end during warm summer weather even at peak sweetness.[^uc-ipm-culture][^uc-santa-clara][^morton-orange] Because oranges gain no sugar off the tree, test sweetness by tasting fruit across the ripening window rather than picking strictly by rind hue.[^uc-ipm-culture][^uc-santa-clara] Note also that unlike [grapefruit](../crops/grapefruit.md) and [pomelo](../crops/pomelo.md), sweet oranges contain little or no furanocoumarins linked to CYP3A4 prescription-drug interactions.[^az-1925]

## Quick reference

| Decision | Guidance |
| --- | --- |
| Material | Certified clonal scions (`'Washington Navel'`, `'Cara Cara'`, `'Hamlin'`, `'Pineapple'`, `'Midsweet'`, `'Valencia'`, `'Moro'`) budded high (`>6 in`) on site-matched rootstock from USDA/CCPP-inspected indoor nurseries — never backyard budwood or uncertified transplants; see [Establish, space, and protect orange trees](../procedures/establish-orange.md) |
| Site / Soil / pH | Full sun, frost-protected southern/warm wall site (`20–26 °F` wood threshold); deep well-drained sandy loam or loam, optimum `pH 5.5–6.5` (tolerate `6.0–7.0`+ if low salt); avoid high water tables (`<30 in`) and high-pH/saline sites for `'Swingle'`/`'Carrizo'`; see [Establish, space, and protect orange trees](../procedures/establish-orange.md) |
| Planting / Spacing | Standard trees `12–15 ft` minimum apart (`8×8 ft` semi-dwarf, `5–7 ft` `'Flying Dragon'`); set root ball `1 in` proud, wash outer `1 in` potting mix at interface, paint young trunks `50:50` white latex, and soil-bank `15 in` in freeze zones in [Establish, space, and protect orange trees](../procedures/establish-orange.md) |
| Fertility & Irrigation | Apply `4–6 in/month` summer water deeply as top `3–6 in` dries without trunk wetting; supply `~1 lb` actual N/yr (mature tree) split pre-bloom through June; stop N and heavy pruning after July–August to maintain winter hardiness and avoid thick puffy rinds in [Establish, space, and protect orange trees](../procedures/establish-orange.md) |
| Diagnostics / Investigate | Separate HLB asymmetrical blotchy leaf mottle + color-inverted lopsided low-Brix fruit from symmetric `Fe`/`Zn`/`Mn` interveinal chlorosis or winter cold-soil N lockup; inspect below-ground sloughed fibrous root cortex (`Phytophthora` threshold `10–20` propagules/cm³) and rancid brown rot splashes in [Harvest, taste-test, and diagnose orange fruit](../procedures/harvest-orange.md) |
| Harvest & Storage | Taste-test soluble solids vs acid (`°Brix`/acid) rather than peel color alone (mature `'Valencia'` regreens in summer heat); store ripe crop on the tree across the cultivar window (`Oct–Jun`), refrigerate harvested fruit `4–6 wk` (`36–39 °F` up to `3–5 mo` commercial), or freeze juice `4 mo` in [Harvest, taste-test, and diagnose orange fruit](../procedures/harvest-orange.md) |
| Safety / Quality | Respect HLB/ACP quarantine rules on live citrus and clean stems/leaves off harvested fruit; sweet oranges lack furanocoumarins that drive grapefruit-drug interactions, though heavy peel handling can trigger *d*-limonene skin irritation in sensitive pickers |
| Sources & Gaps | [Source inspection](../sources/orange-research.md) records USDA/UF/UC/UGA/CCPP protocols, Brix-acid maturity data, rootstock pH/salinity contrasts, and gaps on cultivar-level HLB Brix benchmarks outside Florida |

No supplied firsthand garden report is attached to this draft profile.

[^grin-orange]: [USDA-ARS GRIN-Global Taxonomy — Citrus x sinensis (L.) Osbeck](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=10782).
[^uf-hs1308]: [UF/IFAS Extension (HS1308) — 2026–2029 Florida Citrus Production Guide: Rootstock and Scion Selection](https://ask.ifas.ufl.edu/publication/HS1308/pdf).
[^uf-hs1260]: [UF/IFAS Extension (HS1260 / SP248) — Florida Citrus Rootstock Selection Guide, 5th Edition](https://ask.ifas.ufl.edu/publication/HS1260/pdf).
[^uf-hs132]: [UF/IFAS Extension (HS132 / HS-867) — Citrus Culture in the Home Landscape](https://ask.ifas.ufl.edu/publication/HS132/pdf).
[^uf-cg009]: [UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot](https://ask.ifas.ufl.edu/publication/CG009/pdf).
[^uc-ipm-culture]: [UC IPM — Cultural Tips for Growing Citrus](https://ipm.ucanr.edu/home-and-landscape/cultural-tips-for-growing-citrus/).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^uc-santa-clara]: [UC Master Gardeners of Santa Clara County — Growing Great Citrus](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus).
[^ccpp-budwood]: [California Citrus Nursery Board / UC Riverside — Citrus Clonal Protection Program (CCPP)](https://www.ccnb.info/page.php?s=2&c=3).
[^uga-b804]: [UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/).
[^morton-orange]: [Purdue NewCROP / Morton (1987) — Orange (Citrus sinensis)](https://hort.purdue.edu/newcrop/morton/orange.html).
[^az-1925]: [University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo for Southern Arizona](https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf).
