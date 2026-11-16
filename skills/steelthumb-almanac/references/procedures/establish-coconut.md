---
type: Procedure
title: 'Establishing Coconut Plantings: Variety Groups, Salt-Tolerant Drainage, Spacing, and Boron Calibration'
description: 'Orchard and homestead establishment procedure for Cocos nucifera: selecting Tall, Dwarf, or Dwarf x Tall cultivars with Lethal Yellowing resistance caveats, coastal drainage siting, 7.5-9.0 m spacing, and balanced NPK-Mg-B fertility.'
status: draft
sources:
- id: chan-elevitch-2006
  title: 'Cocos nucifera (coconut), ver. 2.1 (Chan & Elevitch, Species Profiles for Pacific Island Agroforestry, 2006)'
  resource: https://raskisimani.com/wp-content/uploads/2013/01/cocos-nucifera-coconut.pdf
- id: cpcri-pamphlet
  title: 'Coconut: Cultivation Package and Fertilizer Practices (ICAR-CPCRI Extension Pamphlet 1E)'
  resource: https://cpcri.gov.in/filemgr/webfs/publication/pamphlet1e_feb1986.pdf
- id: cpcri-achievements
  title: 'ICAR-CPCRI Research Achievements: Crop Production (Spacing, Drip Fertility, Boron Diagnostics)'
  resource: https://cpcri.gov.in/page/research_achievements_crop_production/
- id: cdb-package
  title: 'Coconut Cultivation: Package of Practices (Coconut Development Board, India)'
  resource: https://coconutboard.in/images/Packageofpractice.pdf
- id: gurr-2016
  title: 'Coconut Lethal Yellowing Diseases: A Phytoplasma Threat to Palms of Global Economic and Social Significance (Gurr et al., Frontiers in Plant Science, 2016)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5080360/
- id: cahfsa-ly
  title: 'Lethal Yellowing of Palms: Field Symptoms and Quarantine Prevention (CAHFSA Technical Brochure)'
  resource: https://cahfsa.org/wp-content/uploads/2022/09/Lethal-yellowing-of-palms.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: est-coconut-cultivar-ly
    kind: recommendation
    statement: 'Match Tall, Dwarf, or controlled Dwarf x Tall (D x T) seednuts to intended product (copra vs fresh tender water) and overhead safety clearances, quarantine-verify seed origin outside Lethal Yellowing zones, and avoid assuming complete immunity in ''Malayan Dwarf'' or ''Maypan'' plantings where field resistance has failed under heavy phytoplasma pressure.'
    applicability:
      conditions: 'Seednut sourcing, nursery selection, and planting-stock choice across tropical/subtropical sites'
    evidence:
    - source_id: chan-elevitch-2006
      relation: supports
      locator: 'Tall allogamous vs Dwarf autogamous traits, precocity, and pedestrian canopy height considerations'
    - source_id: cdb-package
      relation: supports
      locator: 'Commercial Dwarf, Tall, and D x T hybrid performance roles'
    - source_id: gurr-2016
      relation: supports
      locator: 'Malayan Dwarf and Maypan two-thirds field mortality caveat from Broschat et al. 2002 in Jamaica'
    - source_id: cahfsa-ly
      relation: supports
      locator: 'Quarantine restriction against moving coconut propagules out of LY-affected zones'
  - id: est-coconut-site-spacing
    kind: recommendation
    statement: 'Establish palms in full sun on deep, well-drained sandy, coral, or loamy soils (exploiting salt-spray tolerance while avoiding prolonged waterlogging), dig planting pits backfilled with organic matter/topsoil at 7.5 x 7.5 m to 9.0 x 9.0 m square spacing (or triangular/hedge agroforestry patterns), and keep seedlings clear of roofs and footways.'
    applicability:
      conditions: 'Field layout, pit preparation, and drainage engineering before monsoon or irrigation start'
    quantity:
      property: recommended square orchard spacing
      min: 7.5
      max: 9.0
      unit: m
      basis: 'ICAR-CPCRI and Coconut Development Board square spacing standard'
    evidence:
    - source_id: chan-elevitch-2006
      relation: supports
      locator: 'Full sun, coastal salt tolerance, non-waterlogged rooting depth, and residential setback awareness'
    - source_id: cpcri-pamphlet
      relation: supports
      locator: 'Pit preparation and early moisture-conservation establishment steps'
    - source_id: cdb-package
      relation: supports
      locator: '7.5 x 7.5 m to 9.0 x 9.0 m square spacing and triangular/hedge intercropping options'
  - id: est-coconut-fertility-boron
    kind: recommendation
    statement: 'Ramp palm fertilization across establishment to an adult ICAR-CPCRI/CDB benchmark of 500:320:1200 g N:P2O5:K2O/palm/year alongside magnesium oxide and 160 g borax, applying boron proactively when soil boron falls below 0.87 mg/kg or foliar boron drops below 13.27 mg/kg.'
    applicability:
      conditions: 'Sandy coastal dunes, leached laterites, and high-pH calcareous soils prone to K/Mg/B lockup'
    quantity:
      property: annual adult borax supplement alongside NPK + MgO
      value: 160
      unit: g/palm/year
      basis: 'Coconut Development Board / ICAR-CPCRI adult palm micronutrient schedule'
    evidence:
    - source_id: cdb-package
      relation: supports
      locator: '500:320:1200 g NPK + MgO + 160 g borax adult palm fertility table'
    - source_id: cpcri-achievements
      relation: supports
      locator: '0.87 mg/kg available soil B and 13.27 mg/kg foliar B critical calibration levels'
    - source_id: cpcri-pamphlet
      relation: supports
      locator: 'Split basin application of fertilizers with organic manures around active root zone'
  relations:
  - predicate: applies_to
    target: /crops/coconut.md
---

This procedure details cultivar group selection, quarantine sourcing, well-drained coastal siting, pit layout, and boron-calibrated nutrition for establishing [coconut](../crops/coconut.md).

## 1. Cultivar Group Selection and Lethal Yellowing Quarantine Checks

<a id="est-coconut-cultivar-ly"></a>
1. **Choose cultivar biology by end goal**:
   - Plant cross-pollinated **Tall** types where copra yield, timber, longevity, and storm survival dominate and 6–10 year wait to initial bearing is acceptable[^chan-elevitch-2006].
   - Plant self-pollinated **Dwarf** selections for 3–4 year precocity and safer, lower-height tender water picking, or **D × T / T × D hybrids** from controlled pollination blocks when high dual nut and copra output is required[^chan-elevitch-2006][^cdb-package].
2. **Enforce strict phytosanitary sourcing**: Never import seedlings or seednuts from zones with active Lethal Yellowing (`'Candidatus' Phytoplasma palmae` or allied regional phytoplasmas)[^cahfsa-ly][^gurr-2016]. Even when planting traditionally resistant `'Malayan Dwarf'` or `'Maypan'`, obtain verified true-to-type nursery stock and recognize that heavy outbreak pressure in Jamaica caused ~two-thirds mortality in both varieties (Broschat et al. 2002 reviewed in Gurr et al. 2016)[^gurr-2016].

## 2. Coastal Drainage, Pit Preparation, and Spacing

<a id="est-coconut-site-spacing"></a>
1. **Verify internal drainage before planting**: Coconuts handle sea spray, coastal winds, and brackish sands across littoral shores, yet stagnate rapidly where heavy clay pans or prolonged flooding deprive roots of oxygen[^chan-elevitch-2006][^cpcri-pamphlet]. Mound beds or cut drainage ditches in high-water-table sites.
2. **Maintain residential/pedestrian setbacks**: Avoid planting tall cultivars directly over paths, roofs, parked cars, or children's play areas to eliminate future falling-nut impact risks[^chan-elevitch-2006].
3. **Lay out palms and dig planting pits**: Space standard Tall or hybrid monocrops **7.5 × 7.5 m to 9.0 × 9.0 m** in square layouts (or triangular / wide-alley hedge arrangements when underplanting cacao, pineapple, or forage intercrops)[^cdb-package]. Excavate deep pits per ICAR-CPCRI/CDB guidelines, incorporate topsoil with organic compost/manure (and coarse sand or coir dust in tight soils), and set sprouted seedlings at collar depth without burying the central bud[^cpcri-pamphlet][^cdb-package].

## 3. Basin Nutrition and Boron-Calibrated Feeding

<a id="est-coconut-fertility-boron"></a>
1. **Scale nutrients through bearing**: Young palms start with fractional doses during years 1–2 and build up to the adult **500 g N : 320 g P₂O₅ : 1,200 g K₂O/palm/year** benchmark paired with **MgO** and **160 g borax** split into active rainy-season or drip-fertigation applications in the root basin (~1.8–2.0 m radius)[^cdb-package][^cpcri-pamphlet].
2. **Test soil and frond tissue before boron disorders deform crowns**: Sample when available soil B dips near **0.87 mg/kg** or foliar B nears **13.27 mg/kg** so borax prevents hooked/accordion emerging spear leaves before nut set collapses[^cpcri-achievements][^cdb-package].

[^chan-elevitch-2006]: [Cocos nucifera (coconut), ver. 2.1 (Chan & Elevitch, Species Profiles for Pacific Island Agroforestry, 2006)](https://raskisimani.com/wp-content/uploads/2013/01/cocos-nucifera-coconut.pdf)
[^cpcri-pamphlet]: [Coconut: Cultivation Package and Fertilizer Practices (ICAR-CPCRI Extension Pamphlet 1E)](https://cpcri.gov.in/filemgr/webfs/publication/pamphlet1e_feb1986.pdf)
[^cpcri-achievements]: [ICAR-CPCRI Research Achievements: Crop Production (Spacing, Drip Fertility, Boron Diagnostics)](https://cpcri.gov.in/page/research_achievements_crop_production/)
[^cdb-package]: [Coconut Cultivation: Package of Practices (Coconut Development Board, India)](https://coconutboard.in/images/Packageofpractice.pdf)
[^gurr-2016]: [Coconut Lethal Yellowing Diseases: A Phytoplasma Threat to Palms of Global Economic and Social Significance (Gurr et al., Frontiers in Plant Science, 2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5080360/)
[^cahfsa-ly]: [Lethal Yellowing of Palms: Field Symptoms and Quarantine Prevention (CAHFSA Technical Brochure)](https://cahfsa.org/wp-content/uploads/2022/09/Lethal-yellowing-of-palms.pdf)
