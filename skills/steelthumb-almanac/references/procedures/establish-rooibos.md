---
type: Procedure
title: 'Establish and Plant Rooibos (Aspalathus linearis)'
description: 'Break physical seed coat dormancy, raise nursery seedlings without excess phosphorus or damping-off, and transplant into deep acidic sandy soil.'
status: draft
sources:
  - id: sanbi_rooibos
    title: 'SANBI PlantZAfrica: Aspalathus linearis'
    resource: 'https://pza.sanbi.org/aspalathus-linearis'
  - id: beckett_2026
    title: 'Transcriptome Profiling of Leaves and Roots from Rooibos (Aspalathus linearis) Using Oxford Nanopore Sequencing'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC13259414/'
  - id: kraaij_2025
    title: 'Population Ecology and Harvesting of Rooibos (Aspalathus linearis) and Its Ecotypes in the Wild, South Africa'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC12325480/'
  - id: vanheerden_2019
    title: 'Organic and mineral fertilizer field trial on rooibos tea under Northern Cape climatic conditions'
    resource: 'https://scholar.sun.ac.za/handle/10019.1/105771'
  - id: bahramisharif_2012
    title: 'Pythium species associated with rooibos, and the influence of management practices on disease development'
    resource: 'https://scholar.sun.ac.za/handle/10019.1/20406'
  - id: lemaire_2016
    title: 'Biogeographical Patterns of Legume-Nodulating Burkholderia spp.: from African Fynbos to Continental Scales'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC4988186/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/rooibos.md
  claims:
    - id: establish-rooibos-scarify-seed
      kind: recommendation
      statement: 'Scarify physically dormant Aspalathus linearis seed coats prior to sowing because hard-coated seeds from 1-2 seeded pods resist water imbibition without mechanical abrasion or thermal/chemical coat breach.'
      evidence:
        - source_id: sanbi_rooibos
          relation: supports
          locator: 'Grow section ("seeds must first be scarified")'
        - source_id: kraaij_2025
          relation: supports
          locator: 'Section 1 Introduction (hard seed pods stimulated by fire in early winter)'
    - id: establish-rooibos-autumn-sowing-transplant
      kind: recommendation
      statement: 'Sow scarified rooibos seed into clean acidic sandy nursery seedbeds in autumn (February-March) and transplant 4-6 month old seedlings (10-30 cm tall, 1-4 stems, 30 cm root depth) to field rows during wet winter months (June-August) at 8,000-10,000 plants/ha.'
      quantity:
        property: transplant-planting-density
        min: 8000
        max: 10000
        unit: plants/ha
        basis: 'commercial plantation spacing'
      applicability:
        conditions:
          - 'Note: SANBI PlantZAfrica prints "5-10 cm" sowing depth in March, which appears to be a unit typo relative to tiny 1-2 seeded fynbos pods; treat exact shallow covering depth (~5-10 mm) cautiously until verified by field nursery trials'
      evidence:
        - source_id: beckett_2026
          relation: supports
          locator: 'Section 1 Introduction (Feb-Mar nursery sowing, 4-6 mo June-Aug transplant, 10-30 cm, 8,000-10,000 plants/ha)'
        - source_id: sanbi_rooibos
          relation: qualifies
          locator: 'Grow section (March seedbeds and July planting out; notes anomalous 5-10cm text)'
    - id: establish-rooibos-nursery-hygiene-no-phosphorus
      kind: recommendation
      statement: 'Keep seedbeds strictly free of soluble phosphorus fertilizers and standing water, and rotate nursery ground with oats alongside disease-suppressive compost to prevent Pythium irregulare and Phytophthora cinnamomi damping-off.'
      evidence:
        - source_id: sanbi_rooibos
          relation: supports
          locator: 'Grow section (no fertilizing required; prefers not to stay wet)'
        - source_id: vanheerden_2019
          relation: supports
          locator: 'English Abstract (seedling sensitivity to P toxicity; avoid high P)'
        - source_id: bahramisharif_2012
          relation: supports
          locator: 'English Abstract (P. irregulare 81% prevalence, suppressive compost and oats rotation)'
        - source_id: lemaire_2016
          relation: supports
          locator: 'Abstract and Trapping experiment (fynbos Burkholderia rhizobia specificity in native acidic soil)'
    - id: establish-rooibos-year1-topping
      kind: recommendation
      statement: 'Top (crop) field-established rooibos plants at approximately 1 year of age to stimulate multi-stem branching before entering commercial harvests in year 2.'
      evidence:
        - source_id: beckett_2026
          relation: supports
          locator: 'Section 1 Introduction (cropped at 1 year to promote branching; first commercial harvest Feb-Mar year 2)'
---

# Establish and Plant Rooibos

Establishment protocol for [Rooibos (*Aspalathus linearis*)](../crops/rooibos.md) in Mediterranean winter-rainfall sandy sites.

## Prerequisites and Site Check

- Select deep, well-drained, nutrient-poor, strongly acidic sand over sandstone, quartzite, or shale where the taproot can exceed `1 m` depth without hitting waterlogged clay pans.[^sanbi_rooibos][^kraaij_2025][^beckett_2026]
- **Do not broadcast superphosphate or high-P starter blends** onto seedbeds or virgin fynbos soils; rooibos seedlings are highly sensitive to phosphate toxicity.[^vanheerden_2019][^sanbi_rooibos]
- If cultivating outside native Cederberg fynbos sands, use native fynbos soil inoculum or verify *Burkholderia*-compatible acid-soil nodulation; standard alfalfa/soybean *Rhizobium* packets do not nodulate Cape Crotalarieae.[^lemaire_2016]

## Step-by-Step Establishment

1. **Inspect and rotate nursery beds:** Never replant rooibos nurseries continuously into infested beds; rotate with oats (far less susceptible to *Pythium* damping-off than rooibos or lupin) and incorporate tested mature suppressive compost where damping-off (*Pythium irregulare*, *P. myriotylum*, *Phytophthora cinnamomi*) is endemic.[^bahramisharif_2012]
2. <a id="establish-rooibos-scarify-seed"></a>**Scarify seed before sowing:** Treat harvested hard seed coat lots (mechanically or using validated coat-scarification protocols from tea seed boards) so seeds can imbibe water promptly; unscarified seed remains physically dormant.[^sanbi_rooibos][^kraaij_2025]
3. <a id="establish-rooibos-autumn-sowing-transplant"></a>**Sow seedbeds in autumn (February–March):** Drill or broadcast scarified seed into moist, fast-draining acidic sandy beds in late summer/early autumn.[^sanbi_rooibos][^beckett_2026] *(Editorial caution: PlantZAfrica lists `5–10 cm` depth, likely a `cm` vs `mm` typo for fine rooibos seed; keep covering shallow while awaiting quantitative nursery depth trials.)*[^sanbi_rooibos]
4. <a id="establish-rooibos-nursery-hygiene-no-phosphorus"></a>**Manage nursery moisture cleanly:** Irrigate lightly so sand stays evenly moist for germination without saturating; excess moisture drives `100%` *Pythium irregulare* seedling damping-off.[^bahramisharif_2012][^sanbi_rooibos]
5. **Lift and transplant in winter rains (June–August):** At `4–6 months` (`10–30 cm` tall with `1–4` stems and dense `0–30 cm` cluster roots), lift `30 cm` deep nursery blocks of `30–50` plants and set individual vigorous seedlings in field rows at `8,000–10,000 plants/ha`.[^beckett_2026][^sanbi_rooibos]
6. <a id="establish-rooibos-year1-topping"></a>**Top bushes at Year 1:** When plants reach ~1 year of age, trim shoot tips to break apical dominance and build a dense multi-branched canopy ahead of the first commercial harvest in February–March of Year 2.[^beckett_2026]

[^sanbi_rooibos]: SANBI PlantZAfrica profile for *Aspalathus linearis* (Marcini Govender, June 2007).
[^beckett_2026]: Beckett & Hesse (2026), *Plants*, PMC13259414.
[^kraaij_2025]: Kraaij & Pretorius (2025), *Ecology and Evolution*, PMC12325480.
[^vanheerden_2019]: Van Heerden (2019), Stellenbosch University MScAgric thesis, SUNScholar `10019.1/105771`.
[^bahramisharif_2012]: Bahramisharif (2012), Stellenbosch University thesis, SUNScholar `10019.1/20406`.
[^lemaire_2016]: Lemaire et al. (2016), *Applied and Environmental Microbiology*, PMC4988186.
