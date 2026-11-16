---
type: Procedure
title: 'Harvest, diagnose, and dry guayusa leaves'
description: Diagnose chakra canopy light disorders and clonal rooting failure, verify leaf age and botanical identity before morning harvest, and select hygienic green-tea oven or air drying rather than smoke-exposed hearth curing.
status: draft
sources:
- id: noriega-2025-guayusa
  title: Noriega et al. (2025) — Botanical, phytochemical, pharmacological, and agro-ecological profile of Ilex guayusa
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12251278/
- id: espinosa-2026-guayusa
  title: Espinosa Andrade & Vásquez-Castillo (2026) — Ethnobotanical chakra cultivation and traditional management of Ilex guayusa in Napo, Ecuador
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13229370/
- id: alvarado-2025-guayusa
  title: Alvarado-Barba et al. (2025) — Morphological characterization and ex situ clonal conservation of Ilex guayusa in the Ecuadorian Amazon
  resource: https://polodelconocimiento.com/ojs/index.php/es/article/download/9985/pdf
- id: jeelani-2026-guayusa
  title: Jeelani (2026) — USP AQbD methylxanthine and hydroxycinnamoylquinic acid standards for mate and guayusa leaves
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13737835/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: investigate
    kind: recommendation
    statement: When guayusa vigor drops, first check canopy light balance and rooting origin rather than immediately applying soluble fertilizers—chlorosis and stalled young trees in open monoculture reflect sun stress (hypothesis flagged for controlled validation), heavy trunk/leaf moss and epiphytes reflect excessive neighboring tree shade, and poor stand survival or sterile seed germination trace back to missed clonal propagation (~50% unassisted cutting loss and ~14% seed emergence).
    applicability:
      conditions: Troubleshooting field establishment and chakra canopy competition before adding fertilizer.
    evidence:
    - source_id: espinosa-2026-guayusa
      relation: supports
      locator: Canopy shade problems / Hypothesis on monoculture chlorosis
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Rooting bottlenecks
    - source_id: alvarado-2025-guayusa
      relation: supports
      locator: Seed sterility rate
  - id: harvest-timing-interval
    kind: recommendation
    statement: Begin first selective leaf harvest at 4 to 7 months on vigorous rapid-growth plots or 1 to 3 years on traditional shaded trees, then repeat every 4 months—preferring clean dark-green mature morning leaves (up to ~75 kg fresh yield/tree reported in peak sacks) over bruised/muddy foliage and never collecting unrelated chiriguayusa (Brunfelsia grandiflora).
    quantity:
      property: repeat_harvest_interval
      value: 4
      unit: mo
    applicability:
      conditions: Mature multi-harvest chakra schedules in Ecuador; harvest-start timing differs by nursery vs. deep-shade establishment.
    evidence:
    - source_id: espinosa-2026-guayusa
      relation: supports
      locator: Harvest onset, frequency, and morning leaf selection
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Morphology / Market leaf yield
  - id: green-drying-vs-tulpa
    kind: recommendation
    statement: "Process guayusa without yerba mate's high-flame sapeco scorch: either clean, briefly rest, oven-dry at controlled low heat, and mechanically mill as standardized green-tea-style leaf, or air/sun dry indoors (2 to 3 days up to 1 month or hung as 15–30 day sartas leaf garlands) while keeping leaves out of heavy direct wood-smoke when curing near traditional 60 cm tulpa hearths."
    applicability:
      conditions: Commercial food-grade green-tea drying vs. traditional household preservation methods.
    evidence:
    - source_id: jeelani-2026-guayusa
      relation: supports
      locator: Processing differentiation vs. mate
    - source_id: espinosa-2026-guayusa
      relation: supports
      locator: Traditional sun, indoor, sartas, and tulpa drying
  - id: moderate-infusion-safety
    kind: recommendation
    statement: Brew dried aqueous leaf infusions in normal beverage portions (EFSA Novel Food and FDA GRAS evaluated aqueous extracts); recognize that high-dose ethanolic extracts show stronger bioassay toxicity and that historical Wayus emetic use involved rapid ingestion of ~2 L hyper-concentrated decoctions plus physical vomiting to curb excessive caffeine dosing rather than inherent toxicity of leaf tea.
    applicability:
      conditions: Culinary tea consumption vs. ceremonial purging decoctions and solvent concentrates.
    evidence:
    - source_id: noriega-2025-guayusa
      relation: supports
      locator: Safety, Ames mutagenicity, & Wayus ethnobotany
    - source_id: jeelani-2026-guayusa
      relation: supports
      locator: EFSA & FDA GRAS regulatory status
  relations:
  - predicate: applies_to
    target: /crops/guayusa.md
---

# Harvest, diagnose, and dry guayusa leaves

Diagnose light stress and clonal defects on established [guayusa](../crops/guayusa.md) trees before initiating multi-month morning leaf harvests and hygienic non-smoked drying.

## Diagnostics: shade extremes and propagation failures

<a id="investigate"></a>
Before fertilizing sluggish trees, inspect canopy density and propagation history: exposed full-sun plots with leaf chlorosis and stalled vigor reflect excessive insolation stress (grower observation flagged for controlled trials), whereas smothered epiphyte and moss buildup on trunks and foliage shows over-dense neighbor shade needing selective pruning.[^espinosa-2026-guayusa] Poor seedling establishment or missing stands trace directly to ~14% seed viability and unassisted ~50% stem-cutting losses rather than soil starvation alone.[^alvarado-2025-guayusa][^noriega-2025-guayusa]

## Plucking schedule, drying choice, and tea safety

<a id="harvest-timing-interval"></a>
Initiate light first harvests from 4 to 7 months on fast-establishing stakes or wait 1 to 3 years under shaded multi-species *chakras*, then strip or clip foliage every **4 months** (productive mature trees can yield up to roughly three 25 kg sacks).[^espinosa-2026-guayusa] Collect in the clean dry morning, favoring full dark-green leaves over tender soft tips, and strictly verify true *I. guayusa* rather than neighboring *chiriguayusa* (*Brunfelsia grandiflora*).[^espinosa-2026-guayusa]

<a id="green-drying-vs-tulpa"></a>
Guayusa requires no *sapeco* flame blanching.[^jeelani-2026-guayusa] For clean commercial-grade leaf, wash dirt/insects lightly, rest briefly, oven-dry cleanly at controlled temperature, and macerate or mill like green tea.[^jeelani-2026-guayusa] Where electricity/dryers are unavailable, dry clean leaves out of mud and smoke—via solar racks, indoor screens (2–3 days to 1 month), or threaded *sartas* garlands keeping 15–30 days—avoiding soot/smoke deposition if drying near a 60 cm household *tulpa* firepit.[^espinosa-2026-guayusa]

<a id="moderate-infusion-safety"></a>
Serve dried leaf as an aqueous infusion (backed by EFSA Novel Food and FDA GRAS aqueous safety evaluations and negative genotoxicity assays), keeping raw concentrated ethanolic extracts distinct (`LC50 300 ug/mL` vs. `>10,000 ug/mL` aqueous) and recognizing that historical Achuar purging relied on extreme ~2 L hyper-concentrated decoctions paired with physical vomiting rather than intrinsic tea toxicity.[^noriega-2025-guayusa][^jeelani-2026-guayusa]

[^noriega-2025-guayusa]: [Noriega et al. (2025) — Botanical, phytochemical, pharmacological, and agro-ecological profile of Ilex guayusa](https://pmc.ncbi.nlm.nih.gov/articles/PMC12251278/).
[^espinosa-2026-guayusa]: [Espinosa Andrade & Vásquez-Castillo (2026) — Ethnobotanical chakra cultivation and traditional management of Ilex guayusa in Napo, Ecuador](https://pmc.ncbi.nlm.nih.gov/articles/PMC13229370/).
[^alvarado-2025-guayusa]: [Alvarado-Barba et al. (2025) — Morphological characterization and ex situ clonal conservation of Ilex guayusa in the Ecuadorian Amazon](https://polodelconocimiento.com/ojs/index.php/es/article/download/9985/pdf).
[^jeelani-2026-guayusa]: [Jeelani (2026) — USP AQbD methylxanthine and hydroxycinnamoylquinic acid standards for mate and guayusa leaves](https://pmc.ncbi.nlm.nih.gov/articles/PMC13737835/).
