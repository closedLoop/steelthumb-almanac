---
type: Source
title: Jackfruit Research Summary
description: Synthesized botanical, tropical extension, Rhizopus artocarpi pathology, latex handling, and maturity-cues literature supporting Artocarpus heterophyllus cultivation and processing guidance.
status: draft
sources:
- id: grin-jackfruit
  title: Taxon Artocarpus heterophyllus Lam. — USDA-ARS GRIN-Global
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70095
- id: elevitch-2006
  title: "Artocarpus heterophyllus (jackfruit) — Elevitch & Manner (2006), Species Profiles for Pacific Island Agroforestry"
  resource: https://www.growables.org/information/TropicalFruit/documents/Jackfruit.pdf
- id: ctahr-fn19
  title: "Jackfruit (F_N-19) — Love & Paull (2011), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-19.pdf
- id: ctahr-pd29
  title: "Rhizopus Rot of Jackfruit (PD-29) — Nelson (2005), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-29.pdf
- id: stfc-jackfruit
  title: "Jackfruit (Artocarpus heterophyllus) — Sub-Tropical Fruit Club of Queensland"
  resource: https://stfc.org.au/articles/jackfruit-artocarpus-heterophyllus/
- id: morton-1965
  title: "The Jackfruit (Artocarpus heterophyllus Lam.): Its Culture, Varieties and Utilization — Morton (1965), FSHS"
  resource: https://journals.flvc.org/fshs/en/article/download/100549/96504
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: synthesis-taproot-establishment
    kind: descriptive
    statement: "Pacific Island, Hawai'i, and Queensland guides converge on direct seeding or <3–4 month container outplanting because jackfruit develops a sensitive deep taproot that spirals and stalls growth once pot-bound, while grafted or IBA/NAA air-layered clones anchor uniform crisp- vs soft-flesh orchards."
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Seed viability, <3–4 mo outplanting, and grafting (pp. 6–8)
    - source_id: ctahr-fn19
      relation: supports
      locator: Propagation, spacing, and cultivar groups (pp. 1–3)
    - source_id: stfc-jackfruit
      relation: supports
      locator: IBA/NAA air-layering and crisp/soft fruit selection
  - id: synthesis-maturity-and-latex
    kind: descriptive
    statement: "Maturity indices across Hawai'i, Queensland, and Pacific extension consistently require >=2 physical markers (yellowing peduncle leaf, spine flattening/widening, skin yellowing, hollow tap), paired with mid-morning to afternoon harvest and cooking-oil barriers against thick resinous white latex."
    evidence:
    - source_id: elevitch-2006
      relation: supports
      locator: Multi-cue maturity, afternoon harvest, and coconut-oil cleaning (pp. 10–11)
    - source_id: ctahr-fn19
      relation: supports
      locator: Harvest maturity indicators 90–180 d (p. 3)
    - source_id: stfc-jackfruit
      relation: supports
      locator: Pre-cut sap draining, olive oil, gloves, and seed cracking
    - source_id: morton-1965
      relation: supports
      locator: Historical utilization, latex resin, and boiled/roasted seeds
---

# Jackfruit Research Summary

Inspected 2026-11-14. Supporting research synthesis for [jackfruit](../crops/jackfruit.md), [establishment & Rhizopus IPM](../procedures/establish-jackfruit.md), and [harvest & latex handling](../procedures/harvest-jackfruit.md).

## Taxonomic and Pacific/Queensland extension core

<a id="synthesis-taproot-establishment"></a>
- **USDA-ARS GRIN-Global (`#70095`)** confirms *Artocarpus heterophyllus* Lam. (Moraceae) nomenclature distinct from *A. integer* (*chempedak*).[^grin-jackfruit]
- **Elevitch & Manner (2006)** (`17 pp.`) and **UH-CTAHR `F_N-19` (Love & Paull 2011)** ground the full agronomic envelope: `<1,000 m` commercial zone (`24–28 °C`, `0 °C` leaf burn, `-2 °C` tree death, `1–2 d` waterlogging intolerance), `pH 5.0–7.5`, recalcitrant seeds losing viability within `~1 month`, critical `<3–4 month` (`~20 cm`) outplanting cutoff to preserve uncoiled taproots, grafting (`cleft`/`side-veneer`/`patch`), `3–5 m` height control, and `7.5–12 m` vs compact `4.6–7.6 × 6.1–7.6 m` spacings.[^elevitch-2006][^ctahr-fn19]
- **Sub-Tropical Fruit Club of Queensland** supplements crisp vs soft cultivar choices, IBA/NAA air-layering (`~100 d`), `11–13 °C` (`52–55 °F`) `3–6 week` cold-storage windows, pre-cut sap bleeding, and sun-cracking dry seed coats before roasting.[^stfc-jackfruit]

## Pathology, maturity cues, latex, and culinary uses

<a id="synthesis-maturity-and-latex"></a>
- **UH-CTAHR `PD-29` (Nelson 2005)** diagnoses *Rhizopus artocarpi* rot on dying male spikes and young syncarps, prioritizing dead-flower pruning, infected-fruit removal, and open airflow over closed damp canopies.[^ctahr-pd29]
- **Elevitch & Manner (2006)**, **CTAHR `F_N-19`**, **STFC Queensland**, and **Morton (1965)** separate immature green savory use (`~2–3 mo`) from `90–180 d` ripe dessert fruit, require `>=2` ripeness cues (yellowing peduncle leaf, spreading flattened spines, yellowing rind, hollow tap), establish mid-morning to afternoon picking for lowered sap pressure, document cooking-oil/glove defenses for knife and hand latex, and detail safe chestnut-like seed cooking.[^elevitch-2006][^ctahr-fn19][^stfc-jackfruit][^morton-1965]

## Remaining coverage gaps

Controlled cultivar chill/freeze threshold comparisons across subtropical margins and trunk-load thinning regressions remain unquantified in inspected sources.

[^grin-jackfruit]: [USDA-ARS GRIN-Global — Artocarpus heterophyllus Lam.](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=70095)
[^elevitch-2006]: [Elevitch & Manner (2006) — Artocarpus heterophyllus (jackfruit), Species Profiles for Pacific Island Agroforestry](https://www.growables.org/information/TropicalFruit/documents/Jackfruit.pdf)
[^ctahr-fn19]: [Love & Paull (2011) — Jackfruit, UH-CTAHR F_N-19](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-19.pdf)
[^ctahr-pd29]: [Nelson (2005) — Rhizopus Rot of Jackfruit, UH-CTAHR PD-29](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/PD-29.pdf)
[^stfc-jackfruit]: [Sub-Tropical Fruit Club of Queensland — Jackfruit (Artocarpus heterophyllus)](https://stfc.org.au/articles/jackfruit-artocarpus-heterophyllus/)
[^morton-1965]: [Morton (1965) — The Jackfruit: Its Culture, Varieties and Utilization, Proc. Fla. State Hort. Soc. 78](https://journals.flvc.org/fshs/en/article/download/100549/96504)
