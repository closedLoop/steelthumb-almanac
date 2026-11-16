---
type: Source
title: 'Sugar Apple Research & Source Verification Ledger'
description: Verified HTTP 200 taxonomic, university extension, IPM entomology, germplasm, and acetogenin toxicology sources supporting the Annona squamosa OKF collection.
status: draft
sources:
  - id: grin-squamosa
    title: 'GRIN-Global Taxonomy: Annona squamosa L. (Taxon 3503)'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3503
  - id: ifas-hs38
    title: 'UF/IFAS Extension EDIS HS38: Sugar Apple Growing in the Florida Home Landscape (2005)'
    resource: https://journals.flvc.org/edis/en/article/download/116065/114248
  - id: ifas-hs1499
    title: 'UF/IFAS Extension EDIS HS1499: Environmental Factors Impacting Subtropical and Tropical Fruit Crops (2026)'
    resource: https://journals.flvc.org/edis/en/article/download/139202/146093
  - id: ifas-eny834
    title: 'UF/IFAS Extension EDIS ENY-834: Insect/Mite Management in Annona spp.'
    resource: https://journals.flvc.org/edis/en/article/download/116101/114280/167090
  - id: ifas-hs1372
    title: 'UF/IFAS Extension EDIS HS1372: Hand Pruning and Training of Tropical and Subtropical Fruit Trees (2020)'
    resource: https://journals.flvc.org/edis/en/article/download/121890/124437
  - id: ifas-garden-annona
    title: 'UF/IFAS Gardening Solutions: Sweetsop, Soursop and Atemoya'
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/
  - id: morton-sugar
    title: 'Purdue NewCROP: Sugar Apple (Julia F. Morton, 1987)'
    resource: https://hort.purdue.edu/newcrop/morton/sugar_apple.html
  - id: pmc-squamosa-div
    title: 'In-situ Characterization of Wild Annona squamosa L. Genotypes (PMC13247051)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13247051/
  - id: pmc-squamocin
    title: 'Squamocin as the Principal Toxic Constituent of Annona squamosa Seeds (PMC13466299)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13466299/
  - id: pmc-cap-dose
    title: 'Annonaceae Consumption Worsens Disease Severity and Cognitive Deficits in Degenerative Parkinsonism (PMC10092620)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: sugar-apple-source-coverage
      kind: descriptive
      statement: Ten directly fetched HTTP 200 primary sources establish Annona squamosa identity, dry-tolerant sandy/limestone establishment, spring sap-rise pruning restriction, protogynous dichogamy (reconciling HS38's text slip), Bephratelloides cubensis IPM, carpel-seam harvest cues, 4 °C chilling damage, and squamocin seed neurotoxicity.
      applicability:
        conditions: Complete reference corpus inspected directly for Wave 3 Cluster w3-c6-annonaceae-custard-apples.
      evidence:
        - source_id: grin-squamosa
          relation: supports
          locator: Accepted taxon details
        - source_id: ifas-hs38
          relation: supports
          locator: Comprehensive Florida agronomy, Table 1-5 cultivars, NPK, pollination, and pests
        - source_id: ifas-hs1499
          relation: supports
          locator: 2026 abiotic freeze, heat, flood, wind, and salinity benchmarks
        - source_id: ifas-eny834
          relation: supports
          locator: Nitidulid beetle management, Bephratelloides cubensis oviposition window, and bagging vs mealybugs
        - source_id: ifas-hs1372
          relation: supports
          locator: Height limit 8-12 ft and collar-safe thinning cuts
        - source_id: ifas-garden-annona
          relation: supports
          locator: Hand-pollinated LeahReese note and spring pruning
        - source_id: morton-sugar
          relation: supports
          locator: Spring sap-only pruning warning, Egypt humid spacing, 4 °C chilling damage, and seed ocular hazard
        - source_id: pmc-squamosa-div
          relation: supports
          locator: 70-genotype wild Brix/phenolics diversity baseline
        - source_id: pmc-squamocin
          relation: supports
          locator: Nanomolar squamocin lethality and neurotoxicity assay in seeds
        - source_id: pmc-cap-dose
          relation: supports
          locator: Clinical cohort Annona squamosa fruit and infusion consumption link
---

# Sugar Apple Research & Source Verification Ledger

Return to [Sugar Apple crop profile](../crops/sugar-apple.md).

<a id="sugar-apple-source-coverage"></a>
All operational and safety claims for [Sugar Apple](../crops/sugar-apple.md) ([Establish](../procedures/establish-sugar-apple.md), [Pollinate & Diagnose](../procedures/pollinate-sugar-apple.md), [Harvest & Safety](../procedures/harvest-sugar-apple.md)) derive from ten inspected HTTP 200 references:

1. **Botanical nomenclature:** USDA-ARS GRIN-Global (*Taxon 3503*)[^grin-squamosa].
2. **Florida home & subtropical agronomy:** UF/IFAS EDIS *HS38*[^ifas-hs38], *HS1499*[^ifas-hs1499], *HS1372*[^ifas-hs1372], *ENY-834*[^ifas-eny834], and UF/IFAS Gardening Solutions[^ifas-garden-annona].
3. **Global monograph & cold/pruning nuances:** Purdue NewCROP (*Fruits of Warm Climates*)[^morton-sugar].
4. **Germplasm & acetogenin toxicology:** *Scientific Reports* 2026 germplasm study (*PMC13247051*)[^pmc-squamosa-div], *Annona squamosa* seed squamocin isolation (*PMC13466299*)[^pmc-squamocin], and *Movement Disorders* Caribbean cohort (*PMC10092620*)[^pmc-cap-dose].

## Recorded Editorial Nuances, Disagreements & Gaps

- **Protogyny terminology slip in UF/IFAS HS38:** Paragraph text in Crane et al. (*HS38*, p. 6) mistakenly writes `(called protandry)` directly above their own Table 4 showing `Day 1 Female Receptive -> Day 2 Male Pollen shedding`, which by definition is **protogynous dichogamy** matching *ENY-834* and the broader Annonaceae literature[^ifas-hs38][^ifas-eny834].
- **Thermal typo in HS38 p. 2:** *HS38* prints `26 to 28°C (-2.2 to –3.3°C)` for mature cold injury, an evident °F/°C unit typo corroborated by `-2.2 to -3.3 °C` and *HS1499* Table 1 (`28–29 °F`); we quote `26–28 °F` (`-2.2 to -3.3 °C`) accurately.
- **Thermal optimum nuance:** *HS38* lists `73–94 °F` (`23–34 °C`) whereas *HS1499* lists `75–86 °F` (`24–30 °C`) with heat damage `>100 °F`.
- **Remaining gap:** Controlled postharvest controlled-atmosphere / 1-MCP softening protocols specifically for purple-skinned `'Kampong Mauve'` versus green `'Lessard Thai'` need dedicated trials.

## Footnotes

[^grin-squamosa]: USDA-ARS GRIN-Global Taxonomy, *Annona squamosa* L. (Taxon 3503), [GRIN](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3503).
[^ifas-hs38]: Crane, J. H., Balerdi, C. F., & Maguire, I. (2005), *Sugar Apple Growing in the Florida Home Landscape (HS38)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/116065/114248).
[^ifas-hs1499]: Crane, J. H., et al. (2026), *Quick Guide to Environmental Factors Impacting Subtropical and Tropical Fruit Crops in Florida (HS1499)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/139202/146093).
[^ifas-eny834]: Peña, J. E., & Crane, J. H. (2006), *Insect/Mite Management in Annona spp. (ENY-834)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/116101/114280/167090).
[^ifas-hs1372]: Wasielewski, J., Crane, J. H., & Balerdi, C. (2020), *Hand Pruning and Training of Tropical and Subtropical Fruit Trees (HS1372)*, UF/IFAS Extension EDIS, [FLVC EDIS PDF](https://journals.flvc.org/edis/en/article/download/121890/124437).
[^ifas-garden-annona]: UF/IFAS Gardening Solutions, *Sweetsop, Soursop and Atemoya*, [UF/IFAS](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/atemoya/).
[^morton-sugar]: Morton, J. F. (1987), *Sugar Apple — Fruits of Warm Climates*, Purdue NewCROP, [Purdue NewCROP](https://hort.purdue.edu/newcrop/morton/sugar_apple.html).
[^pmc-squamosa-div]: Rajpoot, S. K., et al. (2026), *In-situ characterization of wild Annona squamosa L. genotypes*, Scientific Reports via PMC, [PMC13247051](https://pmc.ncbi.nlm.nih.gov/articles/PMC13247051/).
[^pmc-squamocin]: Qi, C., et al. (2026), *Squamocin as the Principal Toxic Constituent of Annona squamosa Seeds*, via PMC, [PMC13466299](https://pmc.ncbi.nlm.nih.gov/articles/PMC13466299/).
[^pmc-cap-dose]: Cleret de Langavant, L., et al. (2022), *Annonaceae Consumption Worsens Disease Severity and Cognitive Deficits in Degenerative Parkinsonism*, Movement Disorders via PMC, [PMC10092620](https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/).
