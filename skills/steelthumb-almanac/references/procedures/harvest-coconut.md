---
type: Procedure
title: 'Coconut Dual-Stage Harvest, Intact-Husk Tender Storage, Crown Diagnostics, and Overhead Safety'
description: 'Harvest and crown-health procedure for Cocos nucifera: picking 6-7 month tender coconuts vs 11-12 month copra nuts, preserving intact husk and perianth for cold storage, separating Lethal Yellowing phytoplasma from Fusarium/nutrient deficiencies, and preventing falling-nut injuries.'
status: draft
sources:
- id: chan-elevitch-2006
  title: 'Cocos nucifera (coconut), ver. 2.1 (Chan & Elevitch, Species Profiles for Pacific Island Agroforestry, 2006)'
  resource: https://raskisimani.com/wp-content/uploads/2013/01/cocos-nucifera-coconut.pdf
- id: cdb-package
  title: 'Coconut Cultivation: Package of Practices (Coconut Development Board, India)'
  resource: https://coconutboard.in/images/Packageofpractice.pdf
- id: cpcri-achievements
  title: 'ICAR-CPCRI Research Achievements: Crop Production (Spacing, Drip Fertility, Boron Diagnostics)'
  resource: https://cpcri.gov.in/page/research_achievements_crop_production/
- id: haseena-2010
  title: 'Post-harvest Quality Changes and Shelf-Life of Tender Coconut (Haseena et al., J. Food Sci. Technol., 2010)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC3551135/
- id: ufl-palm-diag
  title: 'Palm Nutrition and Diseases (UF/IFAS Florida First Detector Presentation)'
  resource: https://entnemdept.ufl.edu/media/entnemdeptifasufledu/florida-first-detection/images/presentations/Palm-nutrition-and-diseases_web.pdf
- id: cahfsa-ly
  title: 'Lethal Yellowing of Palms: Field Symptoms and Quarantine Prevention (CAHFSA Technical Brochure)'
  resource: https://cahfsa.org/wp-content/uploads/2022/09/Lethal-yellowing-of-palms.pdf
- id: gurr-2016
  title: 'Coconut Lethal Yellowing Diseases: A Phytoplasma Threat to Palms of Global Economic and Social Significance (Gurr et al., Frontiers in Plant Science, 2016)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5080360/
- id: mccoy-1973
  title: 'Effect of Various Antibiotics on Development of Lethal Yellowing in Coconut Palm (McCoy, Proc. Fla. State Hort. Soc., 1973)'
  resource: https://journals.flvc.org/fshs/en/article/download/98893/94879
- id: fao-rhinoceros
  title: 'Integrated Pest Management of Coconut Rhinoceros Beetle and Stem Sanitation (FAO RAP)'
  resource: https://www.fao.org/4/ac126e/ac126e04.htm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: harv-coconut-water-vs-copra
    kind: recommendation
    statement: 'Harvest tender drinking coconuts on ~25-day picking cycles at 6-7 months after pollination (7-8 months in West Coast Tall), whereas copra and dry kernel harvest waits until 11-12 months on 35-40 day cycles.'
    applicability:
      conditions: 'Scheduled climber, pole-hook, or Dwarf-crown harvests matching end product'
    quantity:
      property: tender coconut harvest interval across successive spathe bunches
      value: 25
      unit: days
      basis: 'Coconut Development Board tender harvesting frequency vs 35-40 days for mature nuts'
    evidence:
    - source_id: chan-elevitch-2006
      relation: supports
      locator: '6-7 mo tender water vs 11-12 mo dry kernel/copra stages'
    - source_id: cdb-package
      relation: supports
      locator: '25-day tender picking cadence vs 35-40 day mature copra harvest interval'
    - source_id: haseena-2010
      relation: supports
      locator: 'West Coast Tall 7-8 month optimum tender water stage'
  - id: harv-coconut-tender-storage
    kind: recommendation
    statement: 'Leave the green fibrous husk and calyx/perianth intact on harvested tender drinking coconuts (lower bunches gently without dropping or cracking) so fruit holds ~5 days at ambient temperatures and >8-11 days under 13 +/- 2 C refrigeration; trim or dehusk only immediately prior to serving because minimal trimming accelerates browning, water spoilage, and fungal decay.'
    applicability:
      conditions: 'Postharvest tender coconut market chain and cold-room holding'
    quantity:
      property: refrigerated storage temperature preserving intact tender coconuts >8-11 days
      min: 11
      max: 15
      unit: '°C'
      basis: 'Haseena et al. (2010) 13 +/- 2 C storage band protecting intact-perianth tender fruit'
    evidence:
    - source_id: haseena-2010
      relation: supports
      locator: 'Intact husk/perianth retention: 5 d ambient vs >8-11 d at 13 +/- 2 C; rapid spoilage after dehusking'
    - source_id: chan-elevitch-2006
      relation: supports
      locator: 'Gentle lowering of tender nuts to avoid internal bruising and spoilage'
  - id: harv-coconut-crown-diagnostics
    kind: recommendation
    statement: 'Separate Lethal Yellowing phytoplasma (premature nut drop + blackened inflorescences + symmetrical ascending yellow leaves + spear death) from Fusarium wilt (one-sided leaflet necrosis along half of the frond) and K, Mg, Mn, or B (<13.27 mg/kg leaf B) deficiencies; recognize oxytetracycline trunk injection only suppresses LY symptoms while retreatment continues, and remove dead stems that breed Oryctes rhinoceros.'
    applicability:
      conditions: 'Field crown decline triage and pest sanitation in bearing coconut stands'
    evidence:
    - source_id: ufl-palm-diag
      relation: supports
      locator: 'Symptom key differentiating LY, Fusarium asymmetric wilt, and K/Mg/Mn/B deficiencies'
    - source_id: cahfsa-ly
      relation: supports
      locator: 'Nut-drop -> spathe necrosis -> ascending yellowing progression of LY'
    - source_id: gurr-2016
      relation: supports
      locator: 'Phytoplasma confirmation, vector suppression, and Malayan Dwarf/Maypan vulnerability limits'
    - source_id: mccoy-1973
      relation: supports
      locator: 'OTC injection produces remission only while repeated rather than permanent cure'
    - source_id: cpcri-achievements
      relation: supports
      locator: '13.27 mg/kg foliar B critical threshold'
    - source_id: fao-rhinoceros
      relation: supports
      locator: 'V-cut emerged fronds and destruction of rotting palm trunks breeding Oryctes rhinoceros'
  - id: harv-coconut-drop-safety
    kind: recommendation
    statement: 'Clear footpaths and workspaces before harvesting, lower cut bunches with ropes where practical, and trim over-mature dry nuts and hanging senescent fronds over inhabited zones to eliminate lethal falling-nut impact injuries.'
    applicability:
      conditions: 'Residential, agroforestry, park, and commercial harvest operations'
    evidence:
    - source_id: chan-elevitch-2006
      relation: supports
      locator: 'Falling-coconut head injury prevention and periodic crown grooming'
  relations:
  - predicate: applies_to
    target: /crops/coconut.md
---

This procedure covers dual-stage bunch harvesting, cold-chain storage for tender coconuts, crown disease/nutrient diagnostics, and overhead falling-nut safety for [coconut](../crops/coconut.md).

## 1. Dual-Stage Harvest Timing

<a id="harv-coconut-water-vs-copra"></a>
1. **Tender drinking water stage (6–7 months; 7–8 months on West Coast Tall)**: Mark flowering spathes monthly so pickers harvest green bunches roughly every **25 days**, when cavity pressure is high, water sugars peak, and soft jelly endosperm is just lining the shell[^chan-elevitch-2006][^cdb-package][^haseena-2010].
2. **Mature copra/milk/oil stage (11–12 months)**: Harvest brown-husked bunches on **35–40 day intervals** when kernels harden completely and splashing liquid indicates mature nut fill ready for husking, copra drying, or coconut milk extraction[^chan-elevitch-2006][^cdb-package].

## 2. Intact-Husk Tender Postharvest Handling

<a id="harv-coconut-tender-storage"></a>
1. Lower tender bunches by rope rather than letting them crash onto hard ground, which splits internal shells and invites fermentation[^chan-elevitch-2006].
2. **Keep the full outer green husk and intact calyx/perianth attached** until the point of sale or consumption: Haseena et al. (2010) showed whole tender nuts keep cleanly for **~5 days at ambient room temperatures** and **>8–11 days in cold storage at 13 ± 2 °C (11–15 °C range)**, whereas partially pared or minimally dehusked nuts brown, leak, and spoil rapidly unless treated and refrigerated immediately[^haseena-2010].

## 3. Crown Diagnostics, LY Management, and Sanitation

<a id="harv-coconut-crown-diagnostics"></a>
| Observed Symptom | Likely Cause | Distinguishing Check & Required Action |
| --- | --- | --- |
| **Premature drop of all immature nuts** + **blackened new inflorescences** + ascending lower-frond yellowing -> spear rot death | **Lethal Yellowing (LY) phytoplasma** (`'Ca.' Phytoplasma palmae`, *Haplaxius crudus* vector)[^cahfsa-ly][^gurr-2016] | Confirm vector/phytoplasma via extension PCR; quarantine infected blocks, control grass hosts of *H. crudus*, and note **oxytetracycline-HCl (OTC)** trunk injection only suppresses symptoms while repeated—it never cures the palm[^mccoy-1973][^cahfsa-ly][^gurr-2016]. Remove dead palms rapidly before beetles breed. |
| **One-sided (asymmetrical) leaflet browning/death** running up one half of frond rachis, internal vascular streak | **Fusarium wilt** (fungal vascular wilt, unlike symmetrical LY yellowing)[^ufl-palm-diag] | Avoid tool transmission between palms (disinfect pruning saws); do **not** misdiagnose as K deficiency or LY[^ufl-palm-diag]. |
| **Translucent yellow/orange speckles and tip necrosis** on **oldest lower fronds** first | **Potassium (K) deficiency**[^ufl-palm-diag] | Common in leached sands; restore slow-release/split K per soil/CDB norms (e.g., 1,200 g K₂O/adult palm/yr)[^cdb-package][^ufl-palm-diag]. |
| **Broad yellow outer band on oldest fronds** with **persistent dark-green center leaf blade** | **Magnesium (Mg) deficiency**[^ufl-palm-diag] | Unlike K spotting/necrosis; amend with MgO/kieserite/dolomite[^cdb-package][^ufl-palm-diag]. |
| **Withered, frizzled yellow emerging spear leaves** ("frizzle-top") or **hooked/accordion crinkled new leaflets** | **Manganese (Mn)** frizzle-top vs **Boron (B)** deficiency (`<13.27 mg/kg` leaf B)[^ufl-palm-diag][^cpcri-achievements] | Check foliar B against **13.27 mg/kg** threshold and high soil pH; supply **160 g borax** or MnSO₄ per diagnosis rather than blind N-P-K[^cpcri-achievements][^cdb-package][^ufl-palm-diag]. |
| **Clean symmetrical V-shaped wedges cut out of emerged fronds** | **Coconut rhinoceros beetle** (*Oryctes rhinoceros*)[^fao-rhinoceros] | Probe crown bore-holes cleanly; **fell/split/destroy decaying coconut logs, stumps, and soggy sawdust piles** that breed grubs[^fao-rhinoceros]. |

## 4. Falling-Nut Overhead Safety Protocol

<a id="harv-coconut-drop-safety"></a>
Before climbing or pole-cutting coconuts near paths, seating, or structures, rope off drop zones below the crown, remove loose dead petioles and over-ripe dry nuts on regular ~1–2 month de-nutting rounds, and use compact Dwarf cultivars in high-foot-traffic zones so mature nuts cannot strike people from 20 m heights[^chan-elevitch-2006].

[^chan-elevitch-2006]: [Cocos nucifera (coconut), ver. 2.1 (Chan & Elevitch, Species Profiles for Pacific Island Agroforestry, 2006)](https://raskisimani.com/wp-content/uploads/2013/01/cocos-nucifera-coconut.pdf)
[^cdb-package]: [Coconut Cultivation: Package of Practices (Coconut Development Board, India)](https://coconutboard.in/images/Packageofpractice.pdf)
[^cpcri-achievements]: [ICAR-CPCRI Research Achievements: Crop Production (Spacing, Drip Fertility, Boron Diagnostics)](https://cpcri.gov.in/page/research_achievements_crop_production/)
[^haseena-2010]: [Post-harvest Quality Changes and Shelf-Life of Tender Coconut (Haseena et al., J. Food Sci. Technol., 2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3551135/)
[^ufl-palm-diag]: [Palm Nutrition and Diseases (UF/IFAS Florida First Detector Presentation)](https://entnemdept.ufl.edu/media/entnemdeptifasufledu/florida-first-detection/images/presentations/Palm-nutrition-and-diseases_web.pdf)
[^cahfsa-ly]: [Lethal Yellowing of Palms: Field Symptoms and Quarantine Prevention (CAHFSA Technical Brochure)](https://cahfsa.org/wp-content/uploads/2022/09/Lethal-yellowing-of-palms.pdf)
[^gurr-2016]: [Coconut Lethal Yellowing Diseases: A Phytoplasma Threat to Palms of Global Economic and Social Significance (Gurr et al., Frontiers in Plant Science, 2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5080360/)
[^mccoy-1973]: [Effect of Various Antibiotics on Development of Lethal Yellowing in Coconut Palm (McCoy, Proc. Fla. State Hort. Soc., 1973)](https://journals.flvc.org/fshs/en/article/download/98893/94879)
[^fao-rhinoceros]: [Integrated Pest Management of Coconut Rhinoceros Beetle and Stem Sanitation (FAO RAP)](https://www.fao.org/4/ac126e/ac126e04.htm)
