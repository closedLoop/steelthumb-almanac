---
type: Source
title: 'Cherimoya (Annona cherimola Mill.): Primary Source Verification and Research Notes'
description: 'Verified botanical, extension, postharvest, and toxicology references informing the Cherimoya OKF collection, highlighting regional disagreements and evidence gaps.'
status: draft
sources:
  - id: grin-cherimola
    title: 'USDA-ARS GRIN-Global: Annona cherimola Mill. Taxonomy'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3479
  - id: ucanr-cherimoya
    title: 'UC ANR Cooperative Extension Ventura County: Cherimoya'
    resource: https://ucanr.edu/county/cooperative-extension-ventura-county/cherimoya
  - id: icraf-cherimola
    title: 'ICRAF Agroforestree Database 4.0: Annona cherimola'
    resource: https://apps.worldagroforestry.org/treedb2/AFTPDFS/Annona_cherimola.PDF
  - id: morton-cherimoya
    title: 'Morton (1987) Fruits of Warm Climates: Cherimoya'
    resource: https://hort.purdue.edu/newcrop/morton/cherimoya.html
  - id: pmc-cherimoya-progamic
    title: 'Lora et al. (2010): Timing of Protogynous Dichogamy and Hand Pollination in Annona cherimola'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC2814751/
  - id: pmc-cherimoya-pollen
    title: 'Lora et al. (2009): Pollen Tetrads, Synchronous Dichogamy, and Flower Biology in Annona cherimola'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC2774696/
  - id: pmc-cherimoya-diversity
    title: 'van Zonneveld et al. (2012): Diversity and Origin of Cherimoya in Andean South America'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC3253804/
  - id: pmc-cherimoya-chilling
    title: 'Medina-Santamarina et al. (2023): Chilling Injury and Cold Storage Limits in Cherimoya'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9960509/
  - id: pmc-mex-annona
    title: 'Hernández Fuentes et al. (2022): Fruit Annonaceae in Mexico — Agronomy, Nutrition, and Acetogenins'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/
  - id: pmc-cap-dose
    title: 'Cleret de Langavant et al. (2022): Cumulative Annonaceae Acetogenin Exposure and Atypical Parkinsonism'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: cherimoya-source-verification
      kind: descriptive
      statement: 'All ten primary sources in this Cherimoya bundle returned direct HTTP 200 content via fetch_source.py across taxonomic, UC ANR and ICRAF extension, CSIC Malaga floral-biology, postharvest chilling-injury, and acetogenin toxicology literature.'
      applicability:
        conditions: 'Repository bibliographic audit baseline.'
      evidence:
        - source_id: grin-cherimola
          relation: supports
          locator: 'Taxonomic authority'
        - source_id: ucanr-cherimoya
          relation: supports
          locator: 'California coastal extension'
        - source_id: icraf-cherimola
          relation: supports
          locator: 'Andean/global agroforestry monograph'
    - id: cherimoya-source-conflicts
      kind: descriptive
      statement: 'Verified literature diverges cleanly by region and cultivar on soil pH breadth (ICRAF 6.5-7.6 vs UC ANR 5.0-8.0), dormant pruning severity (California 2/3 heading vs ICRAF moderate winter thinning), unripe chilling floor (UC ANR >10 C vs 8-15 C cultivar range avoiding 7 C), and natural beetle pollination (Santa Barbara staphylinid beetles vs mandatory hand pollination elsewhere).'
      applicability:
        conditions: 'Cross-regional synthesis comparing California, southern Spain, and Andean highlands.'
      evidence:
        - source_id: ucanr-cherimoya
          relation: qualifies
          locator: 'Soil pH 5-8, 2/3 heading, >50 F cold limit, Santa Barbara rove beetles'
        - source_id: icraf-cherimola
          relation: qualifies
          locator: 'pH 6.5-7.6, moderate winter pruning, 6-8 h warm-day stigma window'
        - source_id: pmc-cherimoya-chilling
          relation: qualifies
          locator: 'Cultivar-specific 8-15 C storage vs 7 C chilling damage'
---
# Cherimoya Primary Source Verification Notes

This source record documents inspected URLs, methodological differences, and unresolved gaps supporting [Cherimoya](../crops/cherimoya.md).

<a id="cherimoya-source-verification"></a>
## Source Provenance Summary

Every cited record was fetched directly as HTTP 200 primary extension, institutional database, or peer-reviewed research prose:
- **Taxonomy & Genetic Diversity:** USDA-ARS GRIN-Global[^grin-cherimola] and van Zonneveld et al. (2012)[^pmc-cherimoya-diversity] anchor *Annona cherimola* Mill. to 1,200–2,500 m southern Ecuador / northern Peru valleys (`'Cumbe'`, Spanish `~3,000–3,600 ha` commercial acreage).[^pmc-mex-annona]
- **Horticulture & Pruning:** UC ANR Ventura County[^ucanr-cherimoya], ICRAF Agroforestree 4.0[^icraf-cherimola], and Morton (1987)[^morton-cherimoya] supply climate chill/heat separation, soil drainage, `GA₃` cracking hazard, and orchard training.
- **Protogynous Dichogamy & Pollination:** Lora et al. (2009, 2010)[^pmc-cherimoya-pollen][^pmc-cherimoya-progamic] provide microscopic/field timing for `'Campas'` (~100 carpels, ~200 stamens, tetrads, 30 h female window, 4 °C overnight anther storage, 09:00 brush timing).
- **Postharvest & Toxicology:** Medina-Santamarina et al. (2023)[^pmc-cherimoya-chilling] quantify firmness (`~36.45 -> <10 N/mm`), `7 °C` chilling peel browning, and `3–6 kPa CO₂ + 3 kPa O₂` CA storage, while Hernández Fuentes et al. (2022)[^pmc-mex-annona], ICRAF[^icraf-cherimola], and Cleret de Langavant et al. (2022)[^pmc-cap-dose] document toxic alkaloids, ocular seed-sap injury, and `annonacin`/`bullatacin` across tissues.

<a id="cherimoya-source-conflicts"></a>
## Documented Regional Disagreements & Research Gaps

| Dimension | Regional / Study Split | Resolution in Almanac |
| :--- | :--- | :--- |
| **Soil pH band** | ICRAF cites **6.5–7.6** optimal; UC ANR cites **5.0–8.0** if granitic drainage is fast. | State **6.5–7.6** optimal alongside **5.0–8.0** well-drained tolerance and early sand-culture Ca deficiency.[^icraf-cherimola][^ucanr-cherimoya] |
| **Pruning intensity** | UC ANR cuts **2/3 of new shoots** before spring leaf drop; ICRAF favors **moderate dormant thinning**. | Separate vigorous coastal open-vase heading from moderate highland/subtropical maintenance.[^ucanr-cherimoya][^icraf-cherimola] |
| **Chilling threshold** | UC ANR warns never `<10 °C (50 °F)`; `'Fino de Jete'` CA work places safe cold at **8–15 °C** while **7 °C** injures tissue. | Keep **10 °C** as safe un-monitored floor and explain `8–15 °C` / `7 °C` boundary.[^ucanr-cherimoya][^pmc-cherimoya-chilling] |
| **Natural beetles** | Santa Barbara coastal blocks see **staphylinid trash beetles** aid set; most orchards need hand brushwork. | Preserve ant-exclusion + beetle note while keeping timed brush pollination default.[^ucanr-cherimoya][^pmc-cherimoya-progamic] |
| **Open Gaps** | Cultivar-specific chill-hour tables outside southern CA, non-Spanish `'Cumbe'` CA cold thresholds, and quantitative nitidulid/staphylinid threshold densities remain sparse. | Logged in [Cherimoya](../crops/cherimoya.md) and review rubric for field-report expansion. |

## Linked Knowledge

- [Cherimoya](../crops/cherimoya.md)
- [Establish and Prune Cherimoya](../procedures/establish-cherimoya.md)
- [Hand-Pollinate Cherimoya Flowers](../procedures/pollinate-cherimoya.md)
- [Harvest, Ripen, and Store Cherimoya](../procedures/harvest-cherimoya.md)

## References

[^grin-cherimola]: USDA-ARS GRIN-Global Taxonomy — *Annona cherimola* Mill. (https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=3479)
[^ucanr-cherimoya]: UC ANR Cooperative Extension Ventura County — Cherimoya (https://ucanr.edu/county/cooperative-extension-ventura-county/cherimoya)
[^icraf-cherimola]: ICRAF Agroforestree Database 4.0 — *Annona cherimola* (https://apps.worldagroforestry.org/treedb2/AFTPDFS/Annona_cherimola.PDF)
[^morton-cherimoya]: Morton (1987), *Fruits of Warm Climates* — Cherimoya (https://hort.purdue.edu/newcrop/morton/cherimoya.html)
[^pmc-cherimoya-progamic]: Lora et al. (2010), *Annals of Botany* — Timing of protogynous dichogamy and hand pollination (https://pmc.ncbi.nlm.nih.gov/articles/PMC2814751/)
[^pmc-cherimoya-pollen]: Lora et al. (2009), *Annals of Botany* — Flower biology and pollen tetrads (https://pmc.ncbi.nlm.nih.gov/articles/PMC2774696/)
[^pmc-cherimoya-diversity]: van Zonneveld et al. (2012), *PLoS ONE* — Diversity and Andean origin of cherimoya (https://pmc.ncbi.nlm.nih.gov/articles/PMC3253804/)
[^pmc-cherimoya-chilling]: Medina-Santamarina et al. (2023), *Frontiers in Plant Science* — Chilling injury and CA storage of cherimoya (https://pmc.ncbi.nlm.nih.gov/articles/PMC9960509/)
[^pmc-mex-annona]: Hernández Fuentes et al. (2022), *Plants* — Mexican *Annona* agronomy and acetogenins (https://pmc.ncbi.nlm.nih.gov/articles/PMC8747276/)
[^pmc-cap-dose]: Cleret de Langavant et al. (2022), *Movement Disorders* — Annonaceae exposure and atypical parkinsonism (https://pmc.ncbi.nlm.nih.gov/articles/PMC10092620/)
