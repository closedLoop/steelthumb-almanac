---
type: Crop
title: Coconut
description: 'Long-lived coastal tropical palm (Cocos nucifera) comprising cross-pollinated Tall ecotypes, self-pollinated Dwarf selections, and Dwarf x Tall hybrids; tolerant of maritime salt spray on well-drained sandy or atoll soils, harvested at 6-7 months for tender water (requiring intact husk and calyx for storage) or 11-12 months for copra, and constrained by Lethal Yellowing phytoplasma, boron deficiency, rhinoceros beetle, and falling-nut crush hazards.'
status: draft
sources:
- id: grin-coconut
  title: 'USDA ARS GRIN-Global: Cocos nucifera L.'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=11043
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
- id: ufl-palm-diag
  title: 'Palm Nutrition and Diseases (UF/IFAS Florida First Detector Presentation)'
  resource: https://entnemdept.ufl.edu/media/entnemdeptifasufledu/florida-first-detection/images/presentations/Palm-nutrition-and-diseases_web.pdf
- id: ufl-crudus
  title: 'UF/IFAS News: Turning Point on Palm Lethal Decline Vector (Haplaxius crudus) Research'
  resource: https://blogs.ifas.ufl.edu/news/2021/09/07/uf-ifas-scientist-reaches-turning-point-on-palm-disease-research/
- id: cahfsa-ly
  title: 'Lethal Yellowing of Palms: Field Symptoms and Quarantine Prevention (CAHFSA Technical Brochure)'
  resource: https://cahfsa.org/wp-content/uploads/2022/09/Lethal-yellowing-of-palms.pdf
- id: gurr-2016
  title: 'Coconut Lethal Yellowing Diseases: A Phytoplasma Threat to Palms of Global Economic and Social Significance (Gurr et al., Frontiers in Plant Science, 2016)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5080360/
- id: mccoy-1973
  title: 'Effect of Various Antibiotics on Development of Lethal Yellowing in Coconut Palm (McCoy, Proc. Fla. State Hort. Soc., 1973)'
  resource: https://journals.flvc.org/fshs/en/article/download/98893/94879
- id: haseena-2010
  title: 'Post-harvest Quality Changes and Shelf-Life of Tender Coconut (Haseena et al., J. Food Sci. Technol., 2010)'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC3551135/
- id: fao-rhinoceros
  title: 'Integrated Pest Management of Coconut Rhinoceros Beetle and Stem Sanitation (FAO RAP)'
  resource: https://www.fao.org/4/ac126e/ac126e04.htm
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: coconut-tall-vs-dwarf
    kind: descriptive
    statement: 'Cultivated Cocos nucifera divides into predominantly cross-pollinated (allogamous) Tall cultivars—long-lived, hardy, slow to bear, and valued for copra—and predominantly self-pollinated (autogamous) Dwarf selections—compact, precocious, and lower-stature for easier harvest—alongside Dwarf x Tall (D x T) F1 hybrids combining early bearing with higher nut and copra productivity.'
    applicability:
      conditions: 'Global cultivar group selection across plantation, smallholder agroforestry, and homestead plantings'
    evidence:
    - source_id: grin-coconut
      relation: supports
      locator: 'Accepted taxon Cocos nucifera L. (Arecaceae)'
    - source_id: chan-elevitch-2006
      relation: supports
      locator: 'Morphological and pollination divergence across Tall, Dwarf, and D x T hybrid groups'
    - source_id: cdb-package
      relation: supports
      locator: 'Indian commercial Tall, Dwarf, and D x T / T x D hybrid cultivar recommendations'
  - id: coconut-soils-salinity
    kind: recommendation
    statement: 'Site coconut palms in full sun on deep, permeable coastal sands, atoll soils, or well-drained loams where their tolerance of maritime salt spray and saline groundwater holds—while avoiding stagnant waterlogging and hardpan clays—spacing palms 7.5 x 7.5 m to 9.0 x 9.0 m in square (or triangular/hedge) arrangements.'
    applicability:
      conditions: 'Humid tropical and frost-free coastal zones from littoral dunes inland'
    quantity:
      property: standard square planting spacing
      min: 7.5
      max: 9.0
      unit: m
      basis: 'ICAR-CPCRI and Coconut Development Board square spacing range for Tall and hybrid orchards'
    evidence:
    - source_id: chan-elevitch-2006
      relation: supports
      locator: 'Coastal salinity and wind hardiness on well-drained sandy/coral soils vs poor performance in waterlogged sites'
    - source_id: cpcri-pamphlet
      relation: supports
      locator: 'Pit preparation, drainage requirements, and standard orchard layouts'
    - source_id: cdb-package
      relation: supports
      locator: '7.5 x 7.5 m to 9.0 x 9.0 m square, triangular, and hedge spacing options'
  - id: coconut-boron-nutrition
    kind: recommendation
    statement: 'Supply balanced potassium, magnesium, and boron alongside N-P-K (for example, ICAR-CPCRI/CDB 500:320:1200 g NPK/palm/year with MgO and 160 g borax in bearing palms) and verify suspect deformed crowns against CPCRI critical boron thresholds (0.87 mg/kg available soil B and 13.27 mg/kg foliar B) and UF/IFAS palm nutrient-deficiency patterns.'
    applicability:
      conditions: 'Bearing coconut palms on leached tropical sands, laterites, or calcareous soils'
    quantity:
      property: critical foliar boron threshold below which deficiency develops
      value: 13.27
      unit: mg/kg
      basis: 'ICAR-CPCRI diagnostic critical foliar boron level paired with 0.87 mg/kg soil B'
    evidence:
    - source_id: cpcri-achievements
      relation: supports
      locator: 'Critical soil B (0.87 mg/kg) and foliar B (13.27 mg/kg) diagnostic thresholds'
    - source_id: cdb-package
      relation: supports
      locator: 'Bearing fertilizer schedule (500:320:1200 g NPK plus MgO and 160 g borax)'
    - source_id: ufl-palm-diag
      relation: supports
      locator: 'Foliar K, Mg, Mn, and B symptom separation across oldest vs emerging spear fronds'
  - id: coconut-lethal-yellowing-caveat
    kind: descriptive
    statement: 'Lethal Yellowing (LY), caused by ''Candidatus'' Phytoplasma palmae and vectored by the planthopper Haplaxius crudus, induces premature nut fall, blackened inflorescences, ascending lower-frond yellowing, and lethal spear collapse; although ''Malayan Dwarf'' and the ''Maypan'' hybrid provide useful resistance in many Caribbean/Florida plantings, Gurr et al. (2016) highlight serious field resistance breakdown (including two-thirds mortality of both in Jamaican sites reviewed from Broschat et al. 2002), and McCoy (1973) established that oxytetracycline trunk injection only suppresses symptoms while repeated rather than curing infection.'
    applicability:
      conditions: 'Endemic LY zones and regions affected by distinct coconut phytoplasma clades or impure dwarf seed lots'
    evidence:
    - source_id: gurr-2016
      relation: supports
      locator: 'Global phytoplasma epidemiology, H. crudus vector, and Jamaica Malayan Dwarf / Maypan mortality caveat'
    - source_id: cahfsa-ly
      relation: supports
      locator: 'Progressive nut-drop, inflorescence necrosis, and quarantine diagnostic sequence'
    - source_id: ufl-crudus
      relation: supports
      locator: 'Haplaxius crudus vector biology and disease management research'
    - source_id: mccoy-1973
      relation: supports
      locator: 'Oxytetracycline-HCl (OTC) trunk injection suppresses LY progression only under ongoing retreatment'
  - id: coconut-dual-harvest
    kind: descriptive
    statement: 'Harvest timing splits sharply by end use: cut tender coconuts at 6-7 months after pollination (extending 7-8 months on West Coast Tall) on roughly 25-day cycles for drinking water, versus 11-12 months (35-40 day cycles) for mature copra meat and oil; keeping the full fibrous husk and intact calyx/perianth extends tender nut storage to ~5 days at room temperature and >8-11 days at 13 +/- 2 C, whereas minimal dehusking speeds spoilage and discoloration.'
    applicability:
      conditions: 'Fresh tender-water marketing vs mature dry-nut copra and kernel harvesting'
    quantity:
      property: standard tender coconut water harvest maturity
      min: 6
      max: 7
      unit: months
      basis: 'Pollination-to-harvest tender drinking-water window prior to meat hardening'
    evidence:
    - source_id: cdb-package
      relation: supports
      locator: '25-day tender coconut vs 35-40 day mature copra picking cadences'
    - source_id: haseena-2010
      relation: supports
      locator: '7-8 mo West Coast Tall maturity; intact husk + calyx gives 5 d ambient and >8-11 d at 13 +/- 2 C'
    - source_id: chan-elevitch-2006
      relation: supports
      locator: '6-7 mo water stage vs 11-12 mo mature copra kernel composition shift'
  - id: coconut-overhead-safety
    kind: recommendation
    statement: 'Mitigate lethal overhead falling-nut and dry-frond impact hazards in yards, walkways, and recreational zones by harvesting ripening bunches before abscission, pruning senescent fronds safely, siting Dwarf palms or barriers away from foot traffic, and destroying dead palm logs that harbor coconut rhinoceros beetle (Oryctes rhinoceros) grubs.'
    applicability:
      conditions: 'Home compounds, agroforestry paths, parks, and bearing plantations'
    evidence:
    - source_id: chan-elevitch-2006
      relation: supports
      locator: 'Public-area falling-coconut and dead-frond hazard management'
    - source_id: fao-rhinoceros
      relation: supports
      locator: 'Eliminating decaying coconut trunks and organic refuse to break Oryctes rhinoceros breeding cycles'
---

Coconut (*Cocos nucifera* L.) is a foundational pan-tropical palm of the family Arecaceae grown for tender liquid endosperm, mature kernel and copra oil, sap, coir fiber, and protective coastal windbreaks[^grin-coconut][^chan-elevitch-2006].

## Pollination Biology: Tall, Dwarf, and Hybrids

<a id="coconut-tall-vs-dwarf"></a>
*Cocos nucifera* populations fall into two distinct reproductive and horticultural classes[^chan-elevitch-2006][^cdb-package]:
- **Tall cultivars** are predominantly cross-pollinated (allogamous), reaching up to ~20–30 m over long productive lifespans (60–80+ years), with slower time to first bearing (6–10 years), strong wind and coastal hardiness, and larger nuts prized for copra and oil[^chan-elevitch-2006].
- **Dwarf cultivars** are predominantly self-pollinated (autogamous), slow-growing in trunk height, and early-bearing (often 3–4 years from planting), producing numerous sweet tender water nuts accessible with poles or short ladders, though generally shorter-lived and less drought-resilient[^chan-elevitch-2006][^cdb-package].
- **Dwarf × Tall (D × T) and T × D F1 hybrids** capture heterosis for early flowering alongside high annual nut counts and thick copra endosperm, provided seed gardens enforce controlled hand pollination or emasculation[^cdb-package].

## Coastal Salt Tolerance, Drainage, and Spacing

<a id="coconut-soils-salinity"></a>
Unlike inland salt-sensitive tree crops, coconut endures maritime salt spray, sandy coral atolls, and brackish coastal water tables across broad tropical soils as long as oxygen reaches the root zone; stagnant waterlogging, perched water tables, or compacted clays rot roots and stall growth[^chan-elevitch-2006][^cpcri-pamphlet]. Commercial Indian packages recommend spacing palms **7.5 × 7.5 m to 9.0 × 9.0 m** in square layouts (or triangular/hedge systems where intercropping is planned) on sunny, weed-suppressed basins[^cpcri-pamphlet][^cdb-package].

## Boron, Potassium, Magnesium, and Foliar Nutrition

<a id="coconut-boron-nutrition"></a>
High-yielding coconut palms export substantial potassium and boron in every harvested bunch[^cdb-package][^cpcri-achievements]. ICAR-CPCRI and Coconut Development Board guidelines calibrate adult palms around **500:320:1200 g N:P₂O₅:K₂O/palm/year** supplemented with **MgO** and **160 g borax** (for boron), backed by CPCRI critical B thresholds of **0.87 mg/kg available soil boron** and **13.27 mg/kg foliar boron**[^cpcri-achievements][^cdb-package]. Separating potassium deficiency (older fronds showing translucent orange spotting and leaflet-tip necrosis) from magnesium deficiency (broad yellow outer margins on oldest fronds with a persistent green center stripe), manganese "frizzle-top" on emerging leaves, and boron hook-leaf/accordion-frond distortion prevents costly misdiagnosis[^ufl-palm-diag].

## Lethal Yellowing Caveats and Suppressive Chemotherapy

<a id="coconut-lethal-yellowing-caveat"></a>
**Lethal Yellowing (LY)** is caused by `'Candidatus' Phytoplasma palmae` (and distinct regional phytoplasma groups elsewhere in Africa and Oceania) and transmitted by the planthopper *Haplaxius crudus*[^gurr-2016][^ufl-crudus][^cahfsa-ly]. Classic early symptoms progress from premature shedding of all immature nuts ("shelling") and necrotic blackening of newly opened inflorescences to ascending yellowing of lower fronds and fatal spear-leaf collapse[^cahfsa-ly][^gurr-2016]. Critically:
- While **`'Malayan Dwarf'`** and the **`'Maypan'`** (`Malayan Dwarf × Panama Tall`) hybrid remain cornerstone resistant selections in many regions, Gurr et al. (2016)—reviewing Jamaica outbreak data from Broschat et al. (2002)—emphasize that roughly two-thirds of planted Malayan Dwarf and Maypan palms succumbed under heavy outbreak pressure or genetic outcrossing impurities[^gurr-2016]. Verify strict nursery seed-garden isolation and local phytoplasma strains rather than assuming universal immunity.
- McCoy (1973) established that trunk injections of **oxytetracycline-HCl (OTC)** halt symptom progression only as temporary remission while periodic treatments continue; antibiotic therapy never eradicates the phytoplasma from an infected palm[^mccoy-1973].

## Dual Harvest Windows: Tender Water vs. Copra

<a id="coconut-dual-harvest"></a>
Harvest maturity diverges cleanly by product[^chan-elevitch-2006][^cdb-package]:
- **Tender coconut water (6–7 months after pollination; 7–8 months on West Coast Tall)**: Maximum water sweetness and volume occur on roughly **25-day picking cycles** before solid endosperm thickens[^chan-elevitch-2006][^cdb-package][^haseena-2010]. Leaving the **full green husk and intact calyx/perianth cap** preserves tender quality for ~5 days at ambient temperatures and **>8–11 days refrigerated at 13 ± 2 °C**, whereas partial trimming/dehusking triggers rapid enzymatic browning and decay[^haseena-2010].
- **Mature dry nut and copra (11–12 months; 35–40 day cycles)**: Waiting until endosperm hardens and shakes freely inside the shell maximizes dry kernel oil yield and copra grade[^chan-elevitch-2006][^cdb-package].

## Overhead Crush Hazard and Beetle Sanitation

<a id="coconut-overhead-safety"></a>
A mature falling coconut weighing 1–2+ kg dropping 15–25 m from a Tall crown poses a serious blunt-trauma injury hazard in homesteads, paths, resorts, and streets[^chan-elevitch-2006]. Plant low-stature Dwarf cultivars away from busy walkways or maintain scheduled bunch pruning and drop exclusions, and split/burn or remove dead felled coconut trunks immediately so coconut rhinoceros beetle (*Oryctes rhinoceros*) grubs cannot multiply in rotting stems[^chan-elevitch-2006][^fao-rhinoceros].

## Quick Reference

| Aspect | Specification / Key Action |
| --- | --- |
| Material | Cross-pollinated **Tall** (copra, longevity, 6–10 yr bearing), self-pollinated **Dwarf** (early 3–4 yr bearing, low crown, tender water), and controlled **D × T / T × D hybrids**; source certified disease-free seednuts from LY-free zones. |
| Site / Soil / pH | Full tropical/subtropical sun; coastal sandy/atoll soils and permeable loams tolerant of maritime **salt spray** and moderate salinity, **never waterlogged heavy clays**. |
| Planting / Spacing | Square **7.5 × 7.5 m to 9.0 × 9.0 m** (or triangular / wide hedge intercrop layouts) in deep amended pits with root-collar drainage. |
| Care / Nutrition / Sanitation | Adult CPCRI/CDB schedule **500:320:1200 g N:P₂O₅:K₂O/palm/yr + MgO + 160 g borax**; remove dead trunks/compost breeding sites to suppress ***Oryctes rhinoceros***; monitor *Haplaxius crudus* weed hosts. |
| Diagnostics / Investigate | **Boron deficiency** (`<13.27 mg/kg` foliar B / `<0.87 mg/kg` soil B): hook-leaf/accordion emerging fronds. **K vs Mg**: K causes orange spots/tip death on oldest fronds; Mg leaves a green central band. **LY phytoplasma vs Fusarium**: LY begins with simultaneous premature nut drop + blackened flowers + lower-frond yellowing; Fusarium kills half of rachis leaflets asymmetrically first. |
| Harvest & Postharvest | **6–7 mo** (25-day cycles; 7–8 mo WCT) for **tender water** — store **whole unhusked with intact calyx** at **13 ± 2 °C** (>8–11 days) rather than trimmed; **11–12 mo** (35–40 day cycles) for **copra/oil**. |
| Safety / Hazards | **Falling-nut & dead-frond crush hazard**: harvest bunches before natural abscission or restrict foot traffic under tall crowns; note LY resistance in `'Malayan Dwarf'`/`'Maypan'` is non-absolute under severe phytoplasma outbreak pressure. |
| Sources / Gaps | Anchored in GRIN, Chan & Elevitch 2006, ICAR-CPCRI, CDB India, UF/IFAS, CAHFSA, Gurr et al. 2016, McCoy 1973, Haseena et al. 2010, and FAO; localized cool-subtropical winter survival margins outside Florida and commercial virgin coconut oil cold-press schedules remain light. See [Coconut Research Sources](../sources/coconut-research.md). |

## Procedures

- [Establishing Coconut Plantings: Variety Groups, Salt-Tolerant Drainage, Spacing, and Boron Calibration](../procedures/establish-coconut.md)
- [Coconut Dual-Stage Harvest, Intact-Husk Tender Storage, Crown Diagnostics, and Overhead Safety](../procedures/harvest-coconut.md)

[^grin-coconut]: [USDA ARS GRIN-Global: Cocos nucifera L.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=11043)
[^chan-elevitch-2006]: [Cocos nucifera (coconut), ver. 2.1 (Chan & Elevitch, Species Profiles for Pacific Island Agroforestry, 2006)](https://raskisimani.com/wp-content/uploads/2013/01/cocos-nucifera-coconut.pdf)
[^cpcri-pamphlet]: [Coconut: Cultivation Package and Fertilizer Practices (ICAR-CPCRI Extension Pamphlet 1E)](https://cpcri.gov.in/filemgr/webfs/publication/pamphlet1e_feb1986.pdf)
[^cpcri-achievements]: [ICAR-CPCRI Research Achievements: Crop Production (Spacing, Drip Fertility, Boron Diagnostics)](https://cpcri.gov.in/page/research_achievements_crop_production/)
[^cdb-package]: [Coconut Cultivation: Package of Practices (Coconut Development Board, India)](https://coconutboard.in/images/Packageofpractice.pdf)
[^ufl-palm-diag]: [Palm Nutrition and Diseases (UF/IFAS Florida First Detector Presentation)](https://entnemdept.ufl.edu/media/entnemdeptifasufledu/florida-first-detection/images/presentations/Palm-nutrition-and-diseases_web.pdf)
[^ufl-crudus]: [UF/IFAS News: Turning Point on Palm Lethal Decline Vector (Haplaxius crudus) Research](https://blogs.ifas.ufl.edu/news/2021/09/07/uf-ifas-scientist-reaches-turning-point-on-palm-disease-research/)
[^cahfsa-ly]: [Lethal Yellowing of Palms: Field Symptoms and Quarantine Prevention (CAHFSA Technical Brochure)](https://cahfsa.org/wp-content/uploads/2022/09/Lethal-yellowing-of-palms.pdf)
[^gurr-2016]: [Coconut Lethal Yellowing Diseases: A Phytoplasma Threat to Palms of Global Economic and Social Significance (Gurr et al., Frontiers in Plant Science, 2016)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5080360/)
[^mccoy-1973]: [Effect of Various Antibiotics on Development of Lethal Yellowing in Coconut Palm (McCoy, Proc. Fla. State Hort. Soc., 1973)](https://journals.flvc.org/fshs/en/article/download/98893/94879)
[^haseena-2010]: [Post-harvest Quality Changes and Shelf-Life of Tender Coconut (Haseena et al., J. Food Sci. Technol., 2010)](https://pmc.ncbi.nlm.nih.gov/articles/PMC3551135/)
[^fao-rhinoceros]: [Integrated Pest Management of Coconut Rhinoceros Beetle and Stem Sanitation (FAO RAP)](https://www.fao.org/4/ac126e/ac126e04.htm)
