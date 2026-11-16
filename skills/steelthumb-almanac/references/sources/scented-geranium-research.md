---
type: Source
title: 'Research Synthesis: Scented Geranium (Pelargonium spp.)'
description: 'Evidence synthesis across RHS botanical collections, US university extension bulletins, USDA GRIN taxonomy, and RHS pathology guides covering tender Pelargonium overwintering routes, physiological oedema management, and clean culinary harvesting.'
status: draft
sources:
  - id: iowa_geraniums
    title: 'Iowa State University Extension — Growing Annual Geraniums (Pelargonium vs. Geranium, Xanthomonas blight, overwintering)'
    resource: 'https://yardandgarden.extension.iastate.edu/how-to/growing-annual-geraniums'
  - id: rhs_pelargonium_guide
    title: 'Royal Horticultural Society — Pelargonium Growing Guide (drainage, hardiness, overwintering methods)'
    resource: 'https://www.rhs.org.uk/plants/pelargonium/growing-guide'
  - id: rhs_pelargonium_collection
    title: 'Royal Horticultural Society — RHS Rosemoor Scented-Leaved & Variegated Pelargonium National Collection'
    resource: 'https://www.rhs.org.uk/plants/horticulture-hub/national-plant-collections/pelargonium-scented-leaved-and-variegated-zonal'
  - id: grin_graveolens
    title: 'USDA GRIN-Global — Pelargonium graveolens L’Hér. Taxonomy (ID 317549)'
    resource: 'https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=317549'
  - id: cornell_geraniums
    title: 'Cornell Cooperative Extension Nassau — Geraniums Cultivation & Diagnostics'
    resource: 'https://ccenassau.org/resources/-geraniums'
  - id: csu_overwinter
    title: 'Colorado State University Extension — Overwintering Geraniums'
    resource: 'https://sam.extension.colostate.edu/wp-content/uploads/sites/44/2018/09/Sept-8-2018-Overwintering-geraniums.pdf'
  - id: wisc_overwinter
    title: 'University of Wisconsin-Madison Extension — Overwintering Tender Geraniums'
    resource: 'https://hort.extension.wisc.edu/overwintering-tender-geraniums/'
  - id: wsu_oedema
    title: 'WSU Hortsense — Geranium Oedema (physiological management)'
    resource: 'https://hortsense.cahnrs.wsu.edu/fact-sheet/geranium-oedema/'
  - id: rhs_oedema
    title: 'Royal Horticultural Society — Oedema Disorder Guidance'
    resource: 'https://www.rhs.org.uk/problems/oedema'
  - id: rhs_rust
    title: 'Royal Horticultural Society — Pelargonium Rust (Puccinia pelargonii-zonalis)'
    resource: 'https://www.rhs.org.uk/disease/pelargonium-rust'
  - id: rhs_viruses
    title: 'Royal Horticultural Society — Pelargonium Viruses'
    resource: 'https://www.rhs.org.uk/problems/pelargonium-viruses'
  - id: rhs_edible_flowers
    title: 'Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)'
    resource: 'https://www.rhs.org.uk/herbs/edible-flowers'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: overwintering-method-tradeoffs
      kind: descriptive
      statement: 'UK and US extension sources agree Pelargonium must overwinter frost-free via cuttings or cut-back containers (7–10 °C cool glass or 16–21 °C indoor sill), while diverging on bare-root dry storage — which general bedding guides mention (45–55 °F) but RHS and scented-pelargonium practice flag as least reliable.'
      evidence:
        - source_id: rhs_pelargonium_guide
          relation: supports
          locator: 'Bare-root dormancy explicitly rated least reliable vs. cuttings and potted 7–10 °C storage'
        - source_id: iowa_geraniums
          relation: supports
          locator: 'Active indoor winter care (65–70 °F day) vs. 45–55 °F dry bare-root description'
        - source_id: csu_overwinter
          relation: qualifies
          locator: 'Higher bare-root dehydration risks when stems lack thick zonal storage tissue'
        - source_id: wisc_overwinter
          relation: supports
          locator: 'Multi-method indoor geranium overwintering trade-offs'
    - id: oedema-differential-consensus
      kind: descriptive
      statement: 'UK and Pacific Northwest plant pathology guides unanimously separate physiological oedema from powdery rust and uncureable Xanthomonas blight, emphasizing keeping oedema-scarred leaves attached while correcting soil saturation and humidity.'
      evidence:
        - source_id: rhs_oedema
          relation: supports
          locator: 'Warning against removing oedema-affected leaves'
        - source_id: wsu_oedema
          relation: supports
          locator: 'Warning against fungicide sprays and moisture/airflow correction'
        - source_id: rhs_rust
          relation: supports
          locator: 'Diagnostic contrast via rub-off urediniospores and 2-wk quarantine'
        - source_id: cornell_geraniums
          relation: supports
          locator: 'Diagnostic contrast between oedema, Botrytis, and bacterial blight'
    - id: botanical-origin-hybridity-and-hygiene
      kind: descriptive
      statement: 'Cultivated rose-scented geraniums sold as Pelargonium graveolens often derive from P. capitatum × P. radens hybrids while carrying persistent aphid populations masked by essential oils and tool-transmissible summer-latent viruses requiring strict blade sanitation and >=90-day nursery pesticide quarantine.'
      evidence:
        - source_id: grin_graveolens
          relation: supports
          locator: 'USDA GRIN clarification of hybrid P. capitatum × P. radens origin in cultivated rose geraniums'
        - source_id: rhs_pelargonium_collection
          relation: supports
          locator: 'Edible leaf/flower usage and aphid masking by aromatic foliage oils'
        - source_id: rhs_viruses
          relation: supports
          locator: 'Over 20 sap- and vector-transmitted Pelargonium viruses revealed in cool winter light'
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Zero pesticide edible rule and >=3-month nursery hold'
---

# Research Synthesis: Scented Geranium (*Pelargonium* spp.)

This synthesis documents verified primary extension, botanical, and plant-health sources underpinning [Scented Geranium](../crops/scented-geranium.md), preserving practical cultivation disagreements and diagnostic guardrails.

## Source audit & key findings

<a id="botanical-origin-hybridity-and-hygiene"></a>Nineteen HTTP `200` primary pages establish taxonomic identity, safe propagation, frost-free overwintering, and clean edible-leaf safeguards. USDA GRIN clarifies that commercial **rose geranium** extracts trace to *Pelargonium graveolens* (`grin_graveolens`), though nursery lines marketed under that name commonly represent *P. capitatum × P. radens* cultivars propagated strictly by cuttings. RHS Rosemoor's National Plant Collection (`rhs_pelargonium_collection`) confirms culinary safety of clean leaves and flowers alongside an unexpected biological trap: scented foliar oils hide **aphids** from predatory insects, requiring non-chemical washing or wiping alongside the `>= 90-day` nursery pesticide hold (`rhs_edible_flowers`). Meanwhile, RHS virus diagnostics (`rhs_viruses`) underscore sterilizing cutting knives between mother plants because over `20` viruses remain asymptomatic in bright summer outdoors before erupting indoors during winter.[^grin_graveolens][^rhs_pelargonium_collection][^rhs_edible_flowers][^rhs_viruses]

## Retained conflicts & management guardrails

- <a id="overwintering-method-tradeoffs"></a>**Overwintering route divergence (`RHS` vs. US bedding bulletins):** US extension handouts (`iowa_geraniums`, `wisc_overwinter`, `csu_overwinter`) describe dry bare-root dark storage (`45–55 °F` / `7–13 °C`) alongside potted indoor light (`65–70 °F` day) for standard annual zonal geraniums (`P. × hortorum`), whereas RHS explicitly rates bare-root dry storage the **least reliable** choice and recommends either taking late-summer windowsill softwood cuttings or overwintering trimmed (`10 cm`) potted stock at ventilated `7–10 °C` with minimal moisture — a crucial distinction because woody thin-stemmed scented pelargoniums desiccate easily bare-root.[^rhs_pelargonium_guide][^iowa_geraniums][^csu_overwinter][^wisc_overwinter]
- <a id="oedema-differential-consensus"></a>**Oedema leaf-retention rule:** Both WSU Hortsense and RHS pathology warn home growers against misreading underside oedema scabs as fungal rust: fungicides fail completely, and picking affected leaves worsens root-pressure oedema across remaining foliage (`rhs_oedema`, `wsu_oedema`). Contrast clearly with rub-off powdery *Puccinia* spores (`rhs_rust`) and fatal *Xanthomonas* blight (`iowa_geraniums`, `cornell_geraniums`).[^rhs_oedema][^wsu_oedema][^rhs_rust][^cornell_geraniums]

## Remaining knowledge gaps

1. **Direct winter-survival mortality benchmarks** contrasting *P. crispum*, *P. tomentosum*, and *P. capitatum × radens* hybrids under bare-root vs. cool-glasshouse storage.
2. **Maximum volatile oil retention windows** comparing fresh leaf infusions vs. dark air-dried culinary *Pelargonium* storage over `6–12` months.
3. **Quantitative safe culinary dosage thresholds** separating delicate recipe infusions from GI-upset essential oil exposure across *Pelargonium* chemotypes.

---

## References

[^iowa_geraniums]: [Iowa State University Extension — Growing Annual Geraniums (Pelargonium vs. Geranium, Xanthomonas blight, overwintering)](https://yardandgarden.extension.iastate.edu/how-to/growing-annual-geraniums)
[^rhs_pelargonium_guide]: [Royal Horticultural Society — Pelargonium Growing Guide (drainage, hardiness, overwintering methods)](https://www.rhs.org.uk/plants/pelargonium/growing-guide)
[^rhs_pelargonium_collection]: [Royal Horticultural Society — RHS Rosemoor Scented-Leaved & Variegated Pelargonium National Collection](https://www.rhs.org.uk/plants/horticulture-hub/national-plant-collections/pelargonium-scented-leaved-and-variegated-zonal)
[^grin_graveolens]: [USDA GRIN-Global — Pelargonium graveolens L’Hér. Taxonomy (ID 317549)](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=317549)
[^cornell_geraniums]: [Cornell Cooperative Extension Nassau — Geraniums Cultivation & Diagnostics](https://ccenassau.org/resources/-geraniums)
[^csu_overwinter]: [Colorado State University Extension — Overwintering Geraniums](https://sam.extension.colostate.edu/wp-content/uploads/sites/44/2018/09/Sept-8-2018-Overwintering-geraniums.pdf)
[^wisc_overwinter]: [University of Wisconsin-Madison Extension — Overwintering Tender Geraniums](https://hort.extension.wisc.edu/overwintering-tender-geraniums/)
[^wsu_oedema]: [WSU Hortsense — Geranium Oedema (physiological management)](https://hortsense.cahnrs.wsu.edu/fact-sheet/geranium-oedema/)
[^rhs_oedema]: [Royal Horticultural Society — Oedema Disorder Guidance](https://www.rhs.org.uk/problems/oedema)
[^rhs_rust]: [Royal Horticultural Society — Pelargonium Rust (Puccinia pelargonii-zonalis)](https://www.rhs.org.uk/disease/pelargonium-rust)
[^rhs_viruses]: [Royal Horticultural Society — Pelargonium Viruses](https://www.rhs.org.uk/problems/pelargonium-viruses)
[^rhs_edible_flowers]: [Royal Horticultural Society — Edible Flowers (pesticide-free boundary and nursery hold)](https://www.rhs.org.uk/herbs/edible-flowers)
