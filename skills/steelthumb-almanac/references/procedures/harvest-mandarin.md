---
type: Procedure
title: 'Harvest, clip, prevent rind breakdown, diagnose, and store mandarins'
description: 'Time harvest ahead of puffing and freezes using direct taste rather than peel color alone, prevent cold-wet rind breakdown, clip fruit dry instead of pulling, separate HLB from nutrient or scale disorders, and chill for short-term storage.'
status: draft
sources:
- id: uc-placer-mandarin
  title: 'UC Cooperative Extension Placer-Nevada — Mandarin Fruit Quality and Rind Breakdown'
  resource: https://ucanr.edu/sites/default/files/2010-12/63818.pdf
- id: lsu-pub1234
  title: 'LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana'
  resource: https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf
- id: lsu-cold
  title: 'LSU AgCenter — Protect Your Citrus Trees From the Cold'
  resource: https://apps.lsuagcenter.com/news_archive/2014/January/headline_news/Protect-your-citrus-trees-from-the-cold.htm
- id: uf-ch116
  title: 'UF/IFAS Extension (CH116 / HS195) — The Satsuma Mandarin'
  resource: https://ask.ifas.ufl.edu/publication/CH116/pdf
- id: uf-ss426
  title: 'UF/IFAS Extension (SS426 / SL 207) — Irrigation, Nutrition, and Citrus Fruit Quality'
  resource: https://ask.ifas.ufl.edu/publication/SS426/pdf
- id: uga-b804
  title: 'UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia'
  resource: https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/
- id: morton-mandarin
  title: 'Purdue NewCROP / Morton (1987) — Mandarin Orange (Citrus reticulata)'
  resource: https://hort.purdue.edu/newcrop/morton/mandarin_orange.html
- id: uc-ipm-hlb
  title: 'UC IPM — Huanglongbing (HLB) Pest Management Guidelines'
  resource: https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/
- id: uc-santa-clara
  title: 'UC Master Gardeners of Santa Clara County — Growing Great Citrus'
  resource: https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus
- id: uf-hs261
  title: 'UF/IFAS Extension (HS261 / HS-1015) — Field Diagnosis and Management of Phytophthora Diseases'
  resource: https://ask.ifas.ufl.edu/publication/HS261/pdf
- id: uf-cg009
  title: 'UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot'
  resource: https://ask.ifas.ufl.edu/publication/CG009/pdf
- id: az-1925
  title: 'University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona'
  resource: https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: taste-timing-and-puffing
    kind: recommendation
    statement: 'Sample fruit flavor before picking rather than relying solely on peel color or the sour 8:1 legal maturity floor (early satsumas in North Florida stabilize near 10 °Brix and pH 3.7), and pick before extended warm-wet overmaturity triggers rind puffing, ahead of 25 °F freezes, and by late January or early February so held fruit does not depress spring bloom.'
    quantity:
      property: fruit_freeze_threshold_f
      value: 25
      unit: °F
    applicability:
      conditions: Non-climacteric mandarins neither sweeten nor drop acid after picking; satsumas hold poorly on the tree compared with Valencia orange.
    evidence:
    - source_id: uc-placer-mandarin
      relation: supports
      locator: 'Harvest Timing / Legal Standard vs Eating Quality'
    - source_id: uf-ch116
      relation: supports
      locator: 'Fruit Quality and Harvest'
    - source_id: uf-ss426
      relation: supports
      locator: 'Table 1 (N/K Puffing Effects)'
    - source_id: lsu-pub1234
      relation: supports
      locator: 'Harvesting and Marketing'
    - source_id: lsu-cold
      relation: supports
      locator: Pre-Freeze Harvest Thresholds
  - id: clip-dry-and-prevent-rind-breakdown
    kind: recommendation
    statement: 'Always harvest mandarins when canopies are dry by clipping stems flush with rounded citrus shears (never pull fruit cleanly off the branch or pack ground-fall fruit), protect tender peel from fingernail punctures and crate sun-heating, and mitigate fall rain-plus-cold rind breakdown (>90 percent reduction in Placer trials using pre-harvest horticultural mineral oil and anti-transpirant sprays).'
    applicability:
      conditions: Pulling tears loose skin flaps around the stem button (plugging), leading directly to blue and green mold decay in storage.
    evidence:
    - source_id: uc-placer-mandarin
      relation: supports
      locator: 'Rind Breakdown Control / Picking Hygiene'
    - source_id: lsu-pub1234
      relation: supports
      locator: Harvesting Satsumas
    - source_id: uga-b804
      relation: supports
      locator: Harvesting
  - id: short-cold-storage
    kind: descriptive
    statement: 'Mandarins are substantially more perishable than sweet orange or grapefruit: keep unwashed fresh fruit chilled (holding up to 31 days at 41 °F in perforated polyethylene vs 10 to 14 days at 69 °F), and rinse surface waxes only immediately prior to eating.'
    quantity:
      property: refrigerated_storage_duration_days
      min: 10
      max: 31
      unit: d
    applicability:
      conditions: Longer storage above 45 °F accelerates shrinkage, off-flavor respiration, and blue/green Penicillium decay.
    evidence:
    - source_id: morton-mandarin
      relation: supports
      locator: Keeping Quality
    - source_id: uc-placer-mandarin
      relation: supports
      locator: Postharvest Handling
  - id: investigate
    kind: recommendation
    statement: 'Differentiate asymmetric HLB leaf mottling and bitter misshapen fruit from winter cold-soil N lockup, post-rain cold rind breakdown, chaff scale and ant-tended sooty mold, Phytophthora trunk gummosis or brown rot (>10 to 20 propagules/cm3 soil), and nutritional/overmature puffing; remember mandarin carries negligible CYP3A4-inhibiting furanocoumarins compared with grapefruit and pomelo.'
    quantity:
      property: phytophthora_soil_threshold
      min: 10
      max: 20
      unit: propagules/cm3
    applicability:
      conditions: Normal May-June fruitlet shed and spring leaf turnover still occur on mandarins, though excessive fruit drop or twig dieback demands drainage and frost checks.
    evidence:
    - source_id: uc-ipm-hlb
      relation: supports
      locator: 'Symptoms and Management'
    - source_id: uc-santa-clara
      relation: supports
      locator: 'Nutrient Deficiencies / Sooty Mold'
    - source_id: uf-hs261
      relation: supports
      locator: 'Trunk, Root, and Fruit Symptoms'
    - source_id: uf-cg009
      relation: supports
      locator: Sampling Thresholds
    - source_id: morton-mandarin
      relation: supports
      locator: 'Pests (Chaff Scale)'
    - source_id: uc-placer-mandarin
      relation: supports
      locator: Rind Breakdown
    - source_id: uf-ss426
      relation: supports
      locator: Puffing Factors
    - source_id: az-1925
      relation: supports
      locator: Furanocoumarins Contrast
  relations:
  - predicate: applies_to
    target: /crops/mandarin.md
---

# Harvest, prevent rind breakdown, diagnose, and store mandarins

Harvest [mandarin](../crops/mandarin.md) fruit by taste ahead of puffing and freezes, clip dry stems cleanly without tearing loose skins, and distinguish weather or pest disorders cleanly.

## Tasting ahead of puffing and freeze limits

<a id="taste-timing-and-puffing"></a>
Test fruit flavor directly across sunlit and shaded canopy zones instead of harvesting strictly on rind orange color: Placer County extension notes the legal `8:1` soluble-solids-to-acid floor often still tastes sour to fresh consumers (settled satsuma trials in Quincy, Florida averaged ~`10 °Brix` and `pH 3.7` once sweet-acid balance peaked).[^uc-placer-mandarin][^uf-ch116] Because mandarins are non-climacteric and shed juice rapidly once overripe, pick satsumas promptly before warm-wet weather or excess late nitrogen triggers **puffing** (peel separating into hollow air pockets), strip fruit ahead of forecasted **`25 °F` freezes**, and clear late fruit by **late January or early February** so lingering crops do not inhibit spring flower initiation.[^lsu-pub1234][^lsu-cold][^uf-ss426][^uf-ch116]

## Dry clipping and rind-breakdown prevention

<a id="clip-dry-and-prevent-rind-breakdown"></a>
Always **clip mandarins with rounded citrus shears flush to the calyx button**—never yank or snap fruit off the limb, which tears fragile peel plugs that rot within days.[^lsu-pub1234][^uga-b804][^uc-placer-mandarin] Harvest only when foliage and rinds are dry, trim fingernails or wear clean picking gloves, never add ground-fall fruit to picking bins, and shade full lugs immediately from direct sun.[^uc-placer-mandarin] In cool autumn districts where rain precedes a sharp temperature drop, apply preventative **horticultural mineral oil + anti-transpirant sprays** before rain events (`>90%` reduction in physiological **rind breakdown** reported in Placer trials).[^uc-placer-mandarin]

## Cold holding & shelf-life limits

<a id="short-cold-storage"></a>
Unlike late oranges or grapefruit that hang months on the tree, picked mandarins lose moisture quickly: hold unwashed fruit chilled (`41 °F` in perforated polyethylene bags holds up to **`31 days`**, vs only **`10–14 days` at `69 °F`**), washing individual fruit right before serving so natural surface wax stays intact.[^morton-mandarin][^uc-placer-mandarin]

## Diagnostics and field investigation

<a id="investigate"></a>
Inspect symptoms deliberately before intervening:

- **Blotchy yellowing vs mineral chlorosis:** **Huanglongbing (HLB)** shows uneven yellow mottling crossing leaf midribs unevenly alongside stunted upright shoots and small lopsided sour fruit; report suspected cases to county/state agricultural authorities rather than moving plant parts or masking symptoms with foliar nutrients.[^uc-ipm-hlb] Uniform winter yellowing of older leaves reflects cold-soil N lockup, whereas interveinal chlorosis on fresh flushes points to `Zn`, `Fe`, or `Mn` shortage.[^uc-santa-clara]
- **Rain-cold rind pitting vs scale & root rot:** Sunken brownish-tan weather lesions appearing days after cold fall rain signal physiological **rind breakdown** (not fungal rot until secondarily invaded), whereas flat reddish-violet **chaff scale** dots or sooty mold flag sucking pests and ant trails.[^uc-placer-mandarin][^morton-mandarin][^uc-santa-clara] Check trunks above/below the union for gummy dark *Phytophthora* foot-rot cankers and sloughing fibrous roots (`>10–20 propagules/cm³` soil), plus rancid olive-brown lower fruit splashed during rain.[^uf-hs261][^uf-cg009]
- **Puffy dry fruit & dietary caution:** Over-mature hanging, excess K/N imbalance, or delayed satsuma picking loosens rinds into hollow puffiness.[^uf-ss426][^lsu-pub1234] Unlike [grapefruit](../crops/grapefruit.md) and [pomelo](../crops/pomelo.md), edible mandarins carry negligible CYP3A4-inhibiting furanocoumarins; simply wear gloves when hand-clipping large volumes to avoid mild peel-oil skin irritation.[^az-1925]

[^uc-placer-mandarin]: [UC Cooperative Extension Placer-Nevada — Mandarin Fruit Quality and Rind Breakdown](https://ucanr.edu/sites/default/files/2010-12/63818.pdf).
[^lsu-pub1234]: [LSU AgCenter (Pub. 1234) — Citrus Production in Louisiana](https://www.lsuagcenter.com/~/media/system/0/3/0/3/0303c226dfecea46ee66229eb7bf1d7f/pub1234citrus_adapdf.pdf).
[^lsu-cold]: [LSU AgCenter — Protect Your Citrus Trees From the Cold](https://apps.lsuagcenter.com/news_archive/2014/January/headline_news/Protect-your-citrus-trees-from-the-cold.htm).
[^uf-ch116]: [UF/IFAS Extension (CH116 / HS195) — The Satsuma Mandarin](https://ask.ifas.ufl.edu/publication/CH116/pdf).
[^uf-ss426]: [UF/IFAS Extension (SS426 / SL 207) — Irrigation, Nutrition, and Citrus Fruit Quality](https://ask.ifas.ufl.edu/publication/SS426/pdf).
[^uga-b804]: [UGA Cooperative Extension (B 804) — Citrus Fruit for Southern and Coastal Georgia](https://fieldreport.caes.uga.edu/publications/B804/citrus-fruit-for-southern-and-coastal-georgia/).
[^morton-mandarin]: [Purdue NewCROP / Morton (1987) — Mandarin Orange (Citrus reticulata)](https://hort.purdue.edu/newcrop/morton/mandarin_orange.html).
[^uc-ipm-hlb]: [UC IPM — Huanglongbing (HLB) Pest Management Guidelines](https://ipm.ucanr.edu/agriculture/citrus/huanglongbing/).
[^uc-santa-clara]: [UC Master Gardeners of Santa Clara County — Growing Great Citrus](https://ucanr.edu/site/uc-master-gardeners-santa-clara-county/growing-great-citrus).
[^uf-hs261]: [UF/IFAS Extension (HS261 / HS-1015) — Field Diagnosis and Management of Phytophthora Diseases](https://ask.ifas.ufl.edu/publication/HS261/pdf).
[^uf-cg009]: [UF/IFAS Extension (CG009 / PP-156) — Phytophthora Foot Rot, Crown Rot, and Root Rot](https://ask.ifas.ufl.edu/publication/CG009/pdf).
[^az-1925]: [University of Arizona Cooperative Extension (AZ1925) — Grapefruit and Pummelo Production in Arizona](https://extension.arizona.edu/sites/default/files/2024-08/az1925-2021.pdf).
