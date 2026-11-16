---
type: Source
title: 'Atemoya (Annona x atemoya Mabb.): Primary Source Verification and Research Notes'
description: 'Verified botanical, UF/IFAS extension, Queensland DPI interstock, postharvest ethylene/cracking, and phytochemistry references informing the Atemoya OKF collection.'
status: draft
sources:
  - id: grin-atemoya
    title: 'USDA-ARS GRIN-Global: Annona x atemoya Mabb. Taxonomy'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=454936
  - id: ifas-hs64
    title: 'UF/IFAS EDIS HS64: Atemoya Growing in the Florida Home Landscape'
    resource: https://journals.flvc.org/edis/en/article/download/116069/114252
  - id: ifas-hs1372
    title: 'UF/IFAS EDIS HS1372: Hand Pruning Tropical and Subtropical Fruit Trees'
    resource: https://journals.flvc.org/edis/en/article/download/121890/124437
  - id: ifas-hs1499
    title: 'UF/IFAS EDIS HS1499 (2026): Tropical Fruit Environmental Stress Matrix'
    resource: https://journals.flvc.org/edis/en/article/download/139202/146093
  - id: ifas-eny834
    title: 'UF/IFAS EDIS ENY-834: Insect and Mite Management in Annona spp.'
    resource: https://journals.flvc.org/edis/en/article/download/116101/114280/167090
  - id: ifas-garden-annona
    title: 'UF/IFAS Gardening Solutions: Atemoya'
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/
  - id: qld-african-pride
    title: 'George & Nissen (2002) Queensland DPI / CSIRO: Tree Size and Vigour Control in Custard Apple cv. African Pride'
    resource: https://era.dpi.qld.gov.au/id/eprint/10148/1/Control%20of%20tree%20size%20and%20vigour%20in%20custard%20apple%20%28Annona%20spp.%20hybrid%29%20cv.%20African%20Pride%20in%20subtropical%20Australia.pdf
  - id: morton-atemoya
    title: 'Morton (1987) Fruits of Warm Climates: Atemoya'
    resource: https://hort.purdue.edu/newcrop/morton/atemoya.html
  - id: ctahr-fn38
    title: 'Paull & Chen (2014) UH-CTAHR F_N-38: Atemoya Postharvest Handling and Chilling Limits'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-38.pdf
  - id: pmc-atemoya-crack
    title: 'Chen et al. (2019): Postharvest Fruit Splitting and Maturation Chemistry in African Pride Atemoya'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6537181/
  - id: pmc-atemoya-chem
    title: 'Al Kazman et al. (2020): Phytochemistry, Esters, and Toxicity of Annona atemoya'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7598603/
  - id: pmc-cap-dose
    title: 'Cleret de Langavant et al. (2022): Cumulative Annonaceae Acetogenin Exposure and Atypical Parkinsonism'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: atemoya-source-audit-baseline
      kind: descriptive
      statement: 'All twelve cited URLs returned direct HTTP 200 content via fetch_source.py across USDA GRIN-Global taxonomy, UF/IFAS extension PDFs, Queensland DPI orchard trials, UH-CTAHR postharvest data, and peer-reviewed splitting and phytochemistry articles.'
      applicability:
        conditions: 'Repository bibliographic audit baseline.'
      evidence:
        - source_id: grin-atemoya
          relation: supports
          locator: 'Hybrid taxonomic entry'
        - source_id: ifas-hs64
          relation: supports
          locator: 'Comprehensive Florida extension monograph'
        - source_id: qld-african-pride
          relation: supports
          locator: 'Australian commercial vigor & interstock research'
    - id: atemoya-editorial-and-regional-conflicts
      kind: descriptive
      statement: 'Inspected sources contain an editorial dichogamy typo in UF/IFAS HS64 (printing "protandry" beside Table 3''s female-first schedule), a 25-30 ft metric conversion slip in HS64, major Florida vs Queensland pruning contradictions on vigorous African Pride, and CTAHR 10-13 C vs Morton 15-25 C storage recommendations.'
      applicability:
        conditions: 'Cross-regional synthesis between South Florida, Queensland, and Hawaii.'
      evidence:
        - source_id: ifas-hs64
          relation: qualifies
          locator: 'March 1/3-1/2 prune, Gefner self-set, 25-30 ft conversion slip, p. 6 protandry slip'
        - source_id: qld-african-pride
          relation: contradicts
          locator: 'Severe pruning raising woodiness/brown pulp vs Florida heading practice'
        - source_id: ctahr-fn38
          relation: qualifies
          locator: '10-13 C unripe refrigeration vs 15-25 C ambient holding'
---
# Atemoya Primary Source Verification Notes

This source record documents verified primary HTTP 200 URLs, caught editorial errata, regional contradictions, and open research gaps supporting [Atemoya](../crops/atemoya.md).

<a id="atemoya-source-audit-baseline"></a>
## Verified Source Architecture

1. **Taxonomy & Hybrid Origin:** USDA-ARS GRIN-Global[^grin-atemoya] and Morton (1987)[^morton-atemoya] confirm *Annona × atemoya* Mabb. (*A. cherimola × A. squamosa*), originating from P. J. Wester's 1907–1908 crosses.
2. **Florida Extension Corpus:** UF/IFAS `HS64`[^ifas-hs64], `HS1372`[^ifas-hs1372], `HS1499` (2026 stress matrix)[^ifas-hs1499], `ENY-834` (nitidulids & *Bephratelloides*)[^ifas-eny834], and Gardening Solutions[^ifas-garden-annona] establish South Florida calcareous fertilization, `'Gefner'` self-pollination, and freeze bounds.
3. **Queensland Orchard & Rootstock Research:** George & Nissen (2002)[^qld-african-pride] supply quantitative canopy-volume reduction (`72–90%`), disorder drops (`-75% woodiness`, `-50% brown pulp`), `5×` yield efficiency from *A. squamosa* dwarfing interstocks, and pruning cautions on `'African Pride'`.
4. **Postharvest, Splitting & Chemistry:** UH–CTAHR `F_N-38`[^ctahr-fn38], Chen et al. (2019)[^pmc-atemoya-crack], Al Kazman et al. (2020)[^pmc-atemoya-chem], and Cleret de Langavant et al. (2022)[^pmc-cap-dose] resolve `100–300 µL/kg/h` ethylene splitting, `10–13 °C` unripe chilling floor, `94%` ester pulp aromatics, and seed/leaf `bullatacin`/acetogenin safety.

<a id="atemoya-editorial-and-regional-conflicts"></a>
## Caught Errata & Cross-Regional Disagreements

| Issue / Conflict | Source A vs Source B | Handling in Almanac |
| :--- | :--- | :--- |
| **"Protandry" prose typo** | `HS64` p. 6 writes `"protandry"` even though `HS64` Table 3 and `ENY-834` prove **Day-1 female -> Day-2 male** protogyny. | Correctly teach **protogynous dichogamy** and flag the `HS64` typo explicitly.[^ifas-hs64][^ifas-eny834] |
| **Pruning vigor conflict** | Florida `HS64` trims **`1/3–1/2` at March budbreak**; Queensland proves heavy heading/summer cuts on vigorous `'African Pride'` **increase `'woodiness'` and `'brown pulp'`**. | Condition pruning severity strictly on cultivar vigor (`'Gefner'` vs `'African Pride'`) and interstock dwarfing.[^ifas-hs64][^qld-african-pride] |
| **Metric spacing slip** | `HS64` prints `25–30 ft` beside `(6.7–7.6 m)` instead of `7.6–9.1 m`. | List true `7.6–9.1 m` (`25–30 ft`) while disclosing the PDF conversion slip alongside QLD `<400/ha` density.[^ifas-hs64][^qld-african-pride] |
| **Unripe storage temperature** | `CTAHR F_N-38` recommends **`10–13 °C` (`90–95% RH`)**; `Morton` mentions `15–25 °C` (`~4 d` short ambient). | Specify `10–13 °C` for slow unripe holding, strictly `>=10 °C`, vs `3–4 d` ambient ripening.[^ctahr-fn38][^morton-atemoya] |
| **Remaining Gaps** | Side-by-side trials testing Queensland dwarfing *A. squamosa* interstocks under alkaline Florida rockland soils, and `'Gefner'` spontaneous set consistency in dry Mediterranean summers remain unverified. | Tracked for regional grower field reports. |

## Linked Knowledge

- [Atemoya](../crops/atemoya.md)
- [Establish and Prune Atemoya](../procedures/establish-atemoya.md)
- [Hand-Pollinate Atemoya Flowers](../procedures/pollinate-atemoya.md)
- [Harvest, Ripen, and Store Atemoya](../procedures/harvest-atemoya.md)

## References

[^grin-atemoya]: USDA-ARS GRIN-Global Taxonomy — *Annona × atemoya* Mabb. (https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=454936)
[^ifas-hs64]: Crane et al. (2005), UF/IFAS EDIS HS64 — Atemoya Growing in the Florida Home Landscape (https://journals.flvc.org/edis/en/article/download/116069/114252)
[^ifas-hs1372]: UF/IFAS EDIS HS1372 — Hand Pruning Tropical and Subtropical Fruit Trees (https://journals.flvc.org/edis/en/article/download/121890/124437)
[^ifas-hs1499]: UF/IFAS EDIS HS1499 (2026) — Tropical Fruit Environmental Stress Matrix (https://journals.flvc.org/edis/en/article/download/139202/146093)
[^ifas-eny834]: UF/IFAS EDIS ENY-834 — Insect and Mite Management in *Annona* spp. (https://journals.flvc.org/edis/en/article/download/116101/114280/167090)
[^ifas-garden-annona]: UF/IFAS Gardening Solutions — Atemoya (https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/)
[^qld-african-pride]: George & Nissen (2002), Queensland DPI / CSIRO — Tree Size and Vigour Control in Custard Apple cv. *African Pride* (https://era.dpi.qld.gov.au/id/eprint/10148/1/Control%20of%20tree%20size%20and%20vigour%20in%20custard%20apple%20%28Annona%20spp.%20hybrid%29%20cv.%20African%20Pride%20in%20subtropical%20Australia.pdf)
[^morton-atemoya]: Morton (1987), *Fruits of Warm Climates* — Atemoya (https://hort.purdue.edu/newcrop/morton/atemoya.html)
[^ctahr-fn38]: Paull & Chen (2014), UH–CTAHR F_N-38 — Atemoya Postharvest Handling (https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-38.pdf)
[^pmc-atemoya-crack]: Chen et al. (2019), *BMC Plant Biology* — Postharvest Fruit Cracking in *African Pride* Atemoya (https://pmc.ncbi.nlm.nih.gov/articles/PMC6537181/)
[^pmc-atemoya-chem]: Al Kazman et al. (2020), *Molecules* — Phytochemistry and Toxicity of *Annona atemoya* (https://pmc.ncbi.nlm.nih.gov/articles/PMC7598603/)
[^pmc-cap-dose]: Cleret de Langavant et al. (2022), *Movement Disorders* — Annonaceae Exposure and Atypical Parkinsonism (https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/)
