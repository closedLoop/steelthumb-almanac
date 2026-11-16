---
type: Procedure
title: Diagnose oyster leaf collapse, pick young foliage, and enforce Boraginaceae PA caution
description: Distinguish warm-humidity crown rot from slug grazing and salt stress, harvest young oyster-flavored blue leaves cleanly, and minimize 1,2-unsaturated pyrrolizidine alkaloid exposure.
status: draft
sources:
- id: rhs-oyster-leaf
  title: 'RHS Plant Finder — Mertensia maritima (oyster plant)'
  resource: https://www.rhs.org.uk/plants/11077/mertensia-maritima/details
- id: pmc10427017
  title: 'Farzana et al. (2023) — Salinity and nitrogen source affect productivity and nutritional value of edible halophytes'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/
- id: pmc7697918
  title: 'Song et al. (2020) — Screening of Bioactive Metabolites and Biological Activities of Calli, Shoots, and Seedlings of Mertensia maritima (L.) Gray'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7697918/
- id: pmc11279032
  title: 'Lis-Cieplak et al. (2024) — Pyrrolizidine Alkaloids as Hazardous Toxins in Natural Products: Current Analytical Methods and Latest Legal Regulations'
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC11279032/
- id: merck-pa
  title: 'Merck Veterinary Manual — Pyrrolizidine Alkaloidosis in Animals'
  resource: https://www.merckvetmanual.com/toxicology/pyrrolizidine-alkaloidosis/pyrrolizidine-alkaloidosis-in-animals
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: investigate
    kind: recommendation
    statement: When prostrate stems blacken or mushy crowns collapse during mild-warm damp weather, inspect root-collar aeration and midday shading immediately because warm stagnant humidity triggers crown and root rot; contrast this sudden wilt against ragged edge feeding and missing soft shoot tips from slugs and snails or dry chlorotic stunting from over-salinized substrate irrigation.
    applicability:
      conditions: Diagnostic triage in alpine troughs, frames, greenhouses, and maritime border plantings.
    evidence:
    - source_id: rhs-oyster-leaf
      relation: supports
      locator: Pests, cultivation, & midday shade / drainage
    - source_id: pmc10427017
      relation: supports
      locator: Results Experiment 1 (saline Ca/Zn drop & biomass loss)
  - id: young-leaf-pick
    kind: recommendation
    statement: Pinch isolated young crisp blue-green leaves (up to 10 cm) cleanly above stem nodes prior to full flower opening (around 80 days from stratified seedling start in trials), never stripping an entire prostrate rosette so photosynthetic reserves sustain perennial crown recovery.
    quantity:
      property: preflower_harvest_window
      value: 80
      unit: days_after_sowing
    applicability:
      conditions: Selective fresh kitchen harvest of established perennial plants.
    evidence:
    - source_id: pmc10427017
      relation: supports
      locator: Materials and methods Measurements (80 DAS pre-flowering harvest)
    - source_id: rhs-oyster-leaf
      relation: supports
      locator: Foliage size & June–August flowering cycle
  - id: pyrrolizidine-alkaloid-safety
    kind: recommendation
    statement: Keep culinary use strictly to occasional tiny fresh leaf accents rather than regular salads, teas, or dried-herb concentration—UHPLC-MS/MS analyses identified 1,2-unsaturated pyrrolizidine alkaloids (intermedine/lycopsamine, N-oxides, heliotrine isomers, echimidine/heliosupine) in both shoots and seedlings, compounds that withstand drying, undergo hepatic bioactivation to genotoxic pyrroles, and prompt strict European herb limits (EMA 0.35 ug/day tolerance guidance; EU 2023/915 400 ug/kg borage/herb cap). Exclude from pregnancy, lactation, childhood, liver disease, and livestock access.
    applicability:
      conditions: Human dietary safety, postharvest disposal, and pasture/compost boundary management.
    evidence:
    - source_id: pmc7697918
      relation: supports
      locator: Tables 5 & 6 (shoot & seedling PA metabolites)
    - source_id: pmc11279032
      relation: supports
      locator: Sections 3–5 & Regulatory section (EFSA BMDL10, EMA, EU 2023/915)
    - source_id: merck-pa
      relation: supports
      locator: Dried forage stability & cattle/horse/pig sensitivity
  relations:
  - predicate: applies_to
    target: /crops/oyster-leaf.md
---

# Diagnose oyster leaf collapse, pick young foliage, and enforce Boraginaceae PA caution

Inspect established [oyster leaf](../crops/oyster-leaf.md) plantings carefully for moisture rot versus slug damage, harvest young leaves lightly without exhausting crowns, and strictly contain pyrrolizidine-alkaloid dietary exposure.

## Diagnosing humidity rot, slugs, and salt injury

<a id="investigate"></a>
When prostrate stems blacken or mushy crowns collapse during mild-warm damp weather, inspect root-collar aeration and midday shading immediately because warm stagnant humidity triggers crown and root rot; contrast this sudden wilt against ragged edge feeding and missing soft shoot tips from slugs and snails[^rhs-oyster-leaf] or dry chlorotic stunting from over-salinized substrate irrigation.[^pmc10427017]

## Selective leaf clipping

<a id="young-leaf-pick"></a>
Pinch isolated young crisp blue-green leaves (up to 10 cm) cleanly above stem nodes prior to full flower opening (around 80 days from stratified seedling start in trials),[^pmc10427017] never stripping an entire prostrate rosette so photosynthetic reserves sustain perennial crown recovery.[^rhs-oyster-leaf]

## Pyrrolizidine alkaloid safety boundaries

<a id="pyrrolizidine-alkaloid-safety"></a>
Keep culinary use strictly to occasional tiny fresh leaf accents rather than regular salads, teas, or dried-herb concentration—UHPLC-MS/MS analyses identified 1,2-unsaturated pyrrolizidine alkaloids (intermedine/lycopsamine, *N*-oxides, heliotrine isomers, echimidine/heliosupine) in both shoots and seedlings,[^pmc7697918] compounds that withstand drying, undergo hepatic bioactivation to genotoxic pyrroles, and prompt strict European herb limits (EMA `0.35 ug/day` adult ceiling; EU `2023/915` `400 ug/kg` cap for borage/herbs).[^pmc11279032] Exclude from pregnancy, lactation, childhood, liver disease, and livestock access (`cattle`, `horses`, `pigs` are highly susceptible; sheep and goats are relatively more tolerant but still risk chronic buildup).[^merck-pa]

[^rhs-oyster-leaf]: [RHS Plant Finder — Mertensia maritima (oyster plant)](https://www.rhs.org.uk/plants/11077/mertensia-maritima/details).
[^pmc10427017]: [Farzana et al. (2023) — Salinity and nitrogen source affect productivity and nutritional value of edible halophytes](https://pmc.ncbi.nlm.nih.gov/articles/PMC10427017/).
[^pmc7697918]: [Song et al. (2020) — Screening of Bioactive Metabolites and Biological Activities of Calli, Shoots, and Seedlings of Mertensia maritima (L.) Gray](https://pmc.ncbi.nlm.nih.gov/articles/PMC7697918/).
[^pmc11279032]: [Lis-Cieplak et al. (2024) — Pyrrolizidine Alkaloids as Hazardous Toxins in Natural Products: Current Analytical Methods and Latest Legal Regulations](https://pmc.ncbi.nlm.nih.gov/articles/PMC11279032/).
[^merck-pa]: [Merck Veterinary Manual — Pyrrolizidine Alkaloidosis in Animals](https://www.merckvetmanual.com/toxicology/pyrrolizidine-alkaloidosis/pyrrolizidine-alkaloidosis-in-animals).
