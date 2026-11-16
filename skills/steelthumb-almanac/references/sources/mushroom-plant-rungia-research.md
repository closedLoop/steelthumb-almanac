---
title: Mushroom plant (Rungia klossii) — Source Research
type: Source
status: draft
description: Primary ethnobotanical, agronomic, botanical, and nursery literature dossier for Rungia klossii, contrasting PNG highland cropping with temperate/subtropical garden practice.
sources:
- id: prosea_rungia
  title: 'Rungia klossii (PROSEA)'
  author: Pl@ntUse / PROSEA
  year: 2016
  type: reference-compendium
  resource: 'https://plantuse.plantnet-project.org/en/Rungia_klossii_(PROSEA)'
- id: nparks_rungia
  title: 'Rungia klossii S.Moore (Mushroom Plant)'
  author: Singapore National Parks Board (NParks)
  year: 2024
  type: government-botanical-database
  resource: 'https://www.nparks.gov.sg/florafaunaweb/flora/8/0/8069'
- id: anu_bourke
  title: 'Food and Agriculture in Papua New Guinea, Chapter 4: Crop altitudes'
  author: R. M. Bourke & T. Harwood (eds.), ANU Press
  year: 2009
  type: academic-book-chapter
  resource: 'https://press-files.anu.edu.au/downloads/press/n2540/html/ch04.xhtml?referer=&page=11'
- id: fao_png
  title: Ten thousand years of gardening in Papua New Guinea
  author: FAO in Papua New Guinea
  year: 2023
  type: extension-feature
  resource: 'https://www.fao.org/papua-new-guinea/resources/feature-stories/detail/ten-thousand-years-of-gardening/en'
- id: rhs_rungia
  title: Rungia klossii plant details
  author: Royal Horticultural Society (RHS)
  year: 2024
  type: horticultural-database
  resource: 'https://www.rhs.org.uk/plants/367605/rungia-klossii/details'
- id: pfaf_rungia
  title: Rungia klossii Mushroom Plant Database Profile
  author: Plants For A Future (PFAF)
  year: 2024
  type: horticultural-database
  resource: 'https://pfaf.org/user/Plant.aspx?LatinName=Rungia+klossii'
- id: green_harvest
  title: Mushroom Plant Growing Information
  author: Green Harvest Organic Gardening Supplies
  year: 2024
  type: nursery-guide
  resource: 'https://greenharvest.com.au/blogs/growing-information/mushroom-plant-growing-information'
- id: pmc_ehg
  title: An ethnobotanical survey of medicinal plants used in the eastern highlands of Papua New Guinea
  author: R. Y. Jorim et al.
  year: 2012
  type: peer-reviewed-paper
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC3549922/'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: claim-rungia-source-agronomy-baseline
    kind: descriptive
    statement: 'Primary agronomic evidence for Rungia klossii comes from Papua New Guinea highland subsistence and market studies synthesized in PROSEA and Bourke & Harwood (2009), showing high yields (20 to 40 t/ha/yr) and coffee-pulp mulch responsiveness despite the absence of formal breeding or germplasm collections.'
    evidence:
    - source_id: prosea_rungia
      relation: supports
      locator: Agronomy & Genetic resources
    - source_id: anu_bourke
      relation: supports
      locator: Ch. 4 altitudinal bounds
    - source_id: fao_png
      relation: supports
      locator: PNG highland gardening system
  - id: claim-rungia-source-gaps
    kind: descriptive
    statement: 'No formal cultivar registries, controlled-environment lighting or fertilizer trials, or formal PNG/non-PNG postharvest cold-chain decay studies exist in the inspected open primary literature; garden practice outside PNG relies heavily on nursery transfer guides and Ecocrop/PFAF syntheses.'
    evidence:
    - source_id: prosea_rungia
      relation: supports
      locator: Genetic resources and breeding / Prospects
    - source_id: pfaf_rungia
      relation: supports
      locator: Cultivation details & references
    - source_id: rhs_rungia
      relation: qualifies
      locator: Limited agronomic parameters on UK entry
---

# Mushroom plant (*Rungia klossii*) — Source Research

This source dossier supports [Mushroom plant (Rungia klossii)](../crops/mushroom-plant-rungia.md), [Establish mushroom plant](../procedures/establish-mushroom-plant-rungia.md), and [Harvest, diagnose & prepare mushroom plant](../procedures/harvest-mushroom-plant-rungia.md).

## Source coverage & cross-validation summary

<a id="claim-rungia-source-agronomy-baseline"></a>
<a id="claim-rungia-source-gaps"></a>
Agronomic and ethnobotanical understanding of *Rungia klossii* S.Moore rests primarily on field documentation in Papua New Guinea highlands—synthesized in **PROSEA**[^prosea_rungia], **Bourke & Harwood (2009)**[^anu_bourke], **FAO PNG**[^fao_png], and **Jorim et al. (2012)**[^pmc_ehg]—paired with secondary tropical/temperate horticultural acclimatization records from **Singapore NParks**[^nparks_rungia], **RHS**[^rhs_rungia], **PFAF / Ecocrop / Facciola**[^pfaf_rungia], and Australian nursery practice (**Green Harvest**)[^green_harvest].

### Key points of source agreement vs divergence

- **Kingdom & sensory identity (high agreement)**: All sources confirm *Rungia klossii* is a vascular flowering herb (`Acanthaceae`) rather than a fungus, valued specifically for high calcium (`272 mg/100 g`), protein (`2.5–5 g/100 g`), vitamin C, beta-carotene, iron, and a mild mushroom aroma enhanced by heat[^prosea_rungia][^nparks_rungia][^pfaf_rungia][^green_harvest].
- **Initial establishment pace (genuine regional divergence)**: PROSEA notes slow growth over the first few months after cutting insertion in highland conditions (requiring sustained early weeding before rapid recovery under regular plucking)[^prosea_rungia], whereas NParks records "Fast" growth in warm, humid tropical semi-shade[^nparks_rungia].
- **Cold hardiness & soil pH (genuine condition divergence)**: Green Harvest records survival through light frosts with minor foliage burn[^green_harvest], while UK RHS treats *Rungia klossii* as tender (`H1C`, `>5 °C` winter minimum)[^rhs_rungia]. Similarly, NParks stresses acidic low-pH soils (`pH 5.5–6.2` preferred in PFAF), while RHS reports acid-to-alkaline adaptability provided soils remain moist and well drained[^nparks_rungia][^pfaf_rungia][^rhs_rungia].
- **Known evidence gaps**:
  1. *Cultivar & germplasm records*: PROSEA notes zero formal breeding programs or ex situ germplasm collections despite visible morphological variation in PNG[^prosea_rungia].
  2. *Protected-culture parameters*: Optimal artificial PPFD, fertigation EC, and formal pest/disease economic thresholds (e.g., for glasshouse whitefly, aphids, or *Rhizoctonia* stem rot) remain undocumented in inspected institutional trials.
  3. *Food-safety & nutritional postharvest curve*: Vitamin C degradation, microbial wash efficacy, and refrigerated packaging longevity beyond the cited `2–3 day` ambient/fresh life (`pfaf_rungia`) lack empirical postharvest studies[^pfaf_rungia].

[^prosea_rungia]: Pl@ntUse / PROSEA (2016), *Rungia klossii (PROSEA)*, https://plantuse.plantnet-project.org/en/Rungia_klossii_(PROSEA)
[^nparks_rungia]: Singapore National Parks Board (NParks) Flora&FaunaWeb (2024), *Rungia klossii S.Moore*, https://www.nparks.gov.sg/florafaunaweb/flora/8/0/8069
[^anu_bourke]: Bourke, R. M. & Harwood, T. (eds.) (2009), *Food and Agriculture in Papua New Guinea*, Ch. 4, ANU Press, https://press-files.anu.edu.au/downloads/press/n2540/html/ch04.xhtml?referer=&page=11
[^fao_png]: FAO in Papua New Guinea (2023), *Ten thousand years of gardening in Papua New Guinea*, https://www.fao.org/papua-new-guinea/resources/feature-stories/detail/ten-thousand-years-of-gardening/en
[^rhs_rungia]: Royal Horticultural Society (RHS) (2024), *Rungia klossii plant details*, https://www.rhs.org.uk/plants/367605/rungia-klossii/details
[^pfaf_rungia]: Plants For A Future (PFAF) (2024), *Rungia klossii Mushroom Plant Database Profile*, https://pfaf.org/user/Plant.aspx?LatinName=Rungia+klossii
[^green_harvest]: Green Harvest (2024), *Mushroom Plant Growing Information*, https://greenharvest.com.au/blogs/growing-information/mushroom-plant-growing-information
[^pmc_ehg]: Jorim, R. Y. et al. (2012), *An ethnobotanical survey of medicinal plants used in the eastern highlands of Papua New Guinea*, J. Ethnobiol. Ethnomed., https://pmc.ncbi.nlm.nih.gov/articles/PMC3549922/
