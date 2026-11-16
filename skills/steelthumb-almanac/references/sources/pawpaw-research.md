---
type: Source
title: Pawpaw Research Sources
status: draft
sources:
  - id: grin_pawpaw
    title: 'USDA ARS GRIN-Global Taxon: Asimina triloba (L.) Dunal'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=4485
  - id: kysu_garden
    title: 'Kentucky State University / PawPaw Foundation: Pawpaws in the Garden'
    resource: https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/Pawpaws-in-the-Garden.pdf
  - id: kysu_organic
    title: 'Kentucky State University Extension: Organic Pawpaw Production'
    resource: https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/pawpaw_organicproduction_2019.pdf
  - id: purdue_pawpaw
    title: 'Purdue University Extension HO-220: Growing Pawpaws'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-220-w.html
  - id: cornell_pawpaw
    title: 'Cornell Small Farms / NCAT: Pawpaw - A Tropical Fruit for Temperate Climates'
    resource: https://smallfarms.cornell.edu/2018/01/pawpaw-a-tropical-fruit/
  - id: osu_pawpaw
    title: 'Ohio State University Extension ANR-0187: Pawpaws - An Alternative Fruit Crop for the Midwest'
    resource: https://cfaes.osu.edu/fact-sheet/pawpaws-alternative-fruit-crop-midwest
  - id: ncsu_asimina
    title: 'NC State Extension Gardener Plant Toolbox: Asimina triloba'
    resource: https://plants.ces.ncsu.edu/plants/asimina-triloba/
  - id: ekosfop_acetogenin
    title: 'Nam et al. (2025): Acetogenin content of Asimina triloba extracts (Food Science and Preservation)'
    resource: https://www.ekosfop.or.kr/journal/kjfp/kjfp-32-3/pdf/kjfp-32-3-509.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: pawpaw-source-synthesis
      kind: descriptive
      statement: Verified HTTP 200 germplasm, university extension, organic orchard, and peer-reviewed phytochemical sources document pawpaw juvenile shading, protogynous hand pollination, custard-stage harvest limits, contact dermatitis risk, and annonaceous acetogenin neurotoxicity cautions.
      evidence:
        - source_id: grin_pawpaw
          relation: supports
          locator: GRIN 4485
        - source_id: kysu_garden
          relation: supports
          locator: KSU Pawpaws in the Garden
        - source_id: kysu_organic
          relation: supports
          locator: KSU Organic Pawpaw Production
        - source_id: purdue_pawpaw
          relation: supports
          locator: Purdue HO-220
        - source_id: cornell_pawpaw
          relation: supports
          locator: Cornell Small Farms / NCAT
        - source_id: osu_pawpaw
          relation: supports
          locator: OSU ANR-0187
        - source_id: ncsu_asimina
          relation: supports
          locator: NCSU Asimina triloba
        - source_id: ekosfop_acetogenin
          relation: supports
          locator: Nam et al. 2025
---

# Pawpaw Research Sources

<a id="pawpaw-source-synthesis"></a>Verified source catalog supporting [Pawpaw](../crops/pawpaw.md), [Establish Pawpaw](../procedures/establish-pawpaw.md), [Pollinate Pawpaw](../procedures/pollinate-pawpaw.md), and [Harvest Pawpaw](../procedures/harvest-pawpaw.md).

## Source inventory

| Source ID | Focus | Type |
| :--- | :--- | :--- |
| `grin_pawpaw` | *Asimina triloba* nomenclature and Annonaceae family taxonomy | Germplasm database[^grin_pawpaw] |
| `kysu_garden` | Zone 5, seedling sun sensitivity, spring transplanting, sucker failure, brush pollination, seed stratification | Land-grant breeding program[^kysu_garden] |
| `kysu_organic` | KSU cultivars, 8 x 12–18 ft spacing, tree-tubes <=45 cm (>35°C cutoff), 6–8 in mulch, ambrosia beetle woodpile warning | Land-grant organic guide[^kysu_organic] |
| `purdue_pawpaw` | HO-220: -15°F, 160 frost-free d, 2,600 GDD, hypogeal germination, overcropping warning, peduncle borer, <40°F cold injury | University extension[^purdue_pawpaw] |
| `cornell_pawpaw` | Zones 5–8, grafted 3–4 yr vs seedling 5–7 yr bearing, webworm & *Phyllosticta*, <=2 deep stack, 2–4 d / 3 wk storage | Extension / NCAT review[^cornell_pawpaw] |
| `osu_pawpaw` | 400 chill hours <45°F, 6–15 seeds, 3–5 d shelf life, annonacin/asimicin & Potts et al. 2012 neurotoxicity warning | University extension (2025)[^osu_pawpaw] |
| `ncsu_asimina` | `Causes Contact Dermatitis: Yes`, GI distress from skin and seeds | University plant toolbox[^ncsu_asimina] |
| `ekosfop_acetogenin` | HPLC quantification of annonacin & acetogenins in *A. triloba* roots, twigs, leaves and Complex I bioactivity | Peer-reviewed journal (2025)[^ekosfop_acetogenin] |

## Nuances & disagreements preserved

- **Ambient and chilled storage span:** Purdue notes ~2 days at room temperature for dead-ripe fruit and 40–45°F as the safe cold cutoff (1 wk ripe, 2 wks slightly under-ripe); Cornell reports 2–4 days room temp / up to 3 wks chilled; OSU cites 3–5 days; KSU cites 5–7 days / up to 3 wks chilled[^purdue_pawpaw][^cornell_pawpaw][^osu_pawpaw][^kysu_organic]. Likely reflects stage-at-pick differences; all sources stay scoped.
- **Shade implementation:** KSU organic trials specify translucent tree-tubes (for <=45 cm saplings, vented/removed >35°C), while Purdue and Cornell refer broadly to first 1–2 yr partial shade structures rather than a universal cloth percentage[^kysu_organic][^purdue_pawpaw][^cornell_pawpaw].

## References

[^grin_pawpaw]: USDA ARS GRIN-Global Taxon: *Asimina triloba* (L.) Dunal, https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=4485
[^kysu_garden]: Kentucky State University / PawPaw Foundation: *Pawpaws in the Garden*, https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/Pawpaws-in-the-Garden.pdf
[^kysu_organic]: Kentucky State University Extension: *Organic Pawpaw Production* (2019), https://www.kysu.edu/documents/college-of-agriculture-communities-the-sciences/pawpaw_organicproduction_2019.pdf
[^purdue_pawpaw]: Purdue University Extension HO-220: *Growing Pawpaws*, https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-220-w.html
[^cornell_pawpaw]: Cornell Small Farms / NCAT: *Pawpaw – A "Tropical" Fruit for Temperate Climates*, https://smallfarms.cornell.edu/2018/01/pawpaw-a-tropical-fruit/
[^osu_pawpaw]: Ohio State University Extension ANR-0187 (2025): *Pawpaws: An Alternative Fruit Crop for the Midwest*, https://cfaes.osu.edu/fact-sheet/pawpaws-alternative-fruit-crop-midwest
[^ncsu_asimina]: NC State Extension Gardener Plant Toolbox: *Asimina triloba*, https://plants.ces.ncsu.edu/plants/asimina-triloba/
[^ekosfop_acetogenin]: Nam et al. (2025), *Food Science and Preservation*, 32(3):509–519, https://www.ekosfop.or.kr/journal/kjfp/kjfp-32-3/pdf/kjfp-32-3-509.pdf
