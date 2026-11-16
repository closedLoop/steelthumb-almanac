---
type: Procedure
title: 'Harvest, diagnose, sapeco-blanch, and cure yerba mate'
description: Diagnose psyllid ampola galls, stem borers, defoliators, and nursery fungi; avoid summer pruning and excess nitrogen; harvest on 18-month pharmacopoeia-grade cycles; and blanch (sapeco) plus indirect-air dry leaves to prevent PAH smoke contamination.
status: draft
sources:
- id: embrapa-ampola
  title: Embrapa Florestas (2021) — Comunicado Técnico 472 — Ampola da erva-mate (Gyropsylla spegazziniana)
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1135940/1/EmbrapaFlorestas-2021-ComunicadoTecnico472.pdf
- id: embrapa-pragas
  title: Embrapa Florestas / SENAR-PR (2023) — Controle de plantas daninhas, pragas e doenças em erva-mate
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160218/1/EmbrapaFlorestas-Senar-2023-PlantasDaninhasPragasDoencasErvaMate.pdf
- id: vidal-2026-pests
  title: Vidal et al. (2026) — Monitoring and sex pheromone biology of Thelosia camina defoliator in yerba mate
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12814357/
- id: embrapa-implantacao
  title: Embrapa Florestas / SENAR-PR (2023) — Sistema de produção de erva-mate cultivada (Planejamento e implantação)
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1154525/1/EmbrapaFlorestas-Senar-2023-PlanejamentoImplantacaoErvaMate.pdf
- id: embrapa-cultivares
  title: Embrapa Florestas — Cultivares de erva-mate e Sistema Erva 20
  resource: https://www.embrapa.br/en/web/florestas/erva-mate/cultivares
- id: jeelani-2026-guayusa
  title: Jeelani (2026) — USP AQbD methylxanthine and hydroxycinnamoylquinic acid standards for mate and guayusa leaves
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC13737835/
- id: vieira-sc-sapeco
  title: Vieira et al. — Thermal processing, sapeco flame inactivation, and drying of yerba mate (Ilex paraguariensis)
  resource: https://www.scielo.br/j/cr/a/YtBTPmJFzyppRTFjL33WBNv/?lang=en
- id: oranuba-2019-pah
  title: Oranuba et al. (2019) — Polycyclic aromatic hydrocarbons in yerba mate and cancer risk review
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6443446/
- id: lopes-2018-mate-biomarker
  title: Lopes et al. (2018) — Exposure to PAHs from mate drinking in southern Brazil (n=244)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC5835188/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: investigate
    kind: recommendation
    statement: Diagnose foliar and stem damage without turning to unregistered fungicides or insecticides—globose shoot galls (ampolas) on warm-season flushes signal Gyropsylla spegazziniana (35–54% yield risk, worsened by summer pruning and heavy 200–300 kg/ha ammonium sulfate N); chewed nocturnal leaf stripping with ~10 cm basal soil pupae indicates Thelosia camina; wood-frass galleries signal Hedypathes betulinus stem borer (up to ~20% yield drop); and dark irregular shoot-tip anthracnose spots (Colletotrichum) reflect overly dark humid nurseries.
    applicability:
      conditions: Integrated silvicultural and biological troubleshooting in South American groves; zero registered Brazilian herbicides or fungicides exist for the crop.
    evidence:
    - source_id: embrapa-ampola
      relation: supports
      locator: Ampola symptoms, summer pruning, & excess N hazard
    - source_id: embrapa-pragas
      relation: supports
      locator: Zero fungicide note & Colletotrichum anthracnose (pp. 22–25)
    - source_id: vidal-2026-pests
      relation: supports
      locator: Thelosia camina soil pupation & Hedypathes betulinus damage
  - id: harvest-pruning-cadence
    kind: recommendation
    statement: Structure harvests using five coordinated cuts (formation, harvest, sanitation/limpeza, crown lowering, and heavy rejuvenation/decepa) on ~18-month commercial cycles—avoiding excessive summer harvests that drive vulnerable psyllid flushes—and trim twigs selectively to match destination standards (Argentine Pharmacopoeia permits <=10% twigs with >=0.8% caffeine; European Pharmacopoeia specifies leaf-only >=1.0% caffeine).
    quantity:
      property: commercial_harvest_cycle
      value: 18
      unit: mo
    applicability:
      conditions: Intensive Sistema Erva 20 vs. export pharmacopeia leaf-to-twig grading.
    evidence:
    - source_id: embrapa-implantacao
      relation: supports
      locator: Five-operation pruning system (p. 11)
    - source_id: embrapa-cultivares
      relation: supports
      locator: 18-month expected harvest cadence
    - source_id: embrapa-ampola
      relation: supports
      locator: Avoid summer harvest flushes
    - source_id: jeelani-2026-guayusa
      relation: supports
      locator: Argentine vs. European Pharmacopoeia twig & caffeine limits
  - id: sapeco-enzyme-blanching
    kind: recommendation
    statement: Pass freshly harvested shoots rapidly through intense sapeco thermal blanching immediately after arrival to denature polyphenoloxidases and peroxidases (fixing bright green color while dropping leaf moisture from ~60% to ~35%, where Santa Catarina rotary flame drums reach 540–620 degC in the firebox vs. 255–400 degC reference flame bands).
    quantity:
      property: post_sapeco_leaf_moisture
      value: 35
      unit: percent
    applicability:
      conditions: Traditional chimarrão green-color preservation; contrasts with unblanched green-tea-style drying of Ilex guayusa and Ilex vomitoria.
    evidence:
    - source_id: vieira-sc-sapeco
      relation: supports
      locator: Thermal sapeco inactivation & 60% to 35% moisture drop
  - id: indirect-drying-vs-smoke
    kind: recommendation
    statement: Finish curing from ~35% down to ~6% storage moisture (prior to trituration/soque into cancheada) using indirect clean hot-air belt dryers (e.g., ~90–110 degC for 3 h) rather than direct wood-smoke rotary kilns (350–370 degC flue inlet / 80–82 degC outlet, 30 min), because direct flue smoke elevates carcinogenic PAHs by orders of magnitude (25–603 ng/g B[a]P vs. ~2.5 ng/g PAH4 in clean unsmoked batches) and raises consumer urinary PAH biomarkers.
    quantity:
      property: cured_leaf_moisture
      value: 6
      unit: percent
    applicability:
      conditions: Contrasting direct flue-gas dryers against indirect non-smoked dryers and human cancer-risk reduction; pair with cool/warm (<65 degC) sipping or tereré against IARC Group 2A thermal injury.
    evidence:
    - source_id: vieira-sc-sapeco
      relation: supports
      locator: Rotary smoky kiln vs. conveyor-belt indirect drying
    - source_id: oranuba-2019-pah
      relation: supports
      locator: B[a]P/PAH4 levels & IARC Group 2A >65 degC risk
    - source_id: lopes-2018-mate-biomarker
      relation: supports
      locator: Urinary PAH biomarkers in mate drinkers
  relations:
  - predicate: applies_to
    target: /crops/yerba-mate.md
---

# Harvest, diagnose, sapeco-blanch, and cure yerba mate

Troubleshoot agroecosystem pests on [yerba mate](../crops/yerba-mate.md) without illegal fungicide/insecticide residues, schedule 18-month harvests, and pair *sapeco* blanching with indirect non-smoked drying.

## Pest and disease diagnostics (silvicultural IPM)

<a id="investigate"></a>
Because chemical pesticides and fungicides are severely restricted or unregistered on Brazilian mate plantations, field inspections steer cultural and biological interventions:[^embrapa-pragas][^embrapa-ampola]
- **Swollen shoot-tip galls (*ampolas*) dropping leaves**: *Gyropsylla spegazziniana* (35–54% potential yield loss) thrives on hot-season flushes triggered by summer harvesting or heavy nitrogen (`200–300 kg/ha` ammonium sulfate). Prune and burn attacked twigs, encourage *Halictophagus* parasitoids and *Beauveria bassiana*, and keep interrow habitat diverse.[^embrapa-ampola]
- **Nocturnal chewing defoliation vs. stem frass**: Search ~10 cm down in basal litter/soil for pupae of *Thelosia camina* (monitored with sex pheromones to avoid spray conflict near harvest) versus woody frass-plugged galleries of *Hedypathes betulinus* borers (~20% yield drag).[^vidal-2026-pests]
- **Nursery shoot-tip burn & dark patches**: *Colletotrichum* anthracnose thrives under excessive shade and overhead wetness—space seedlings, ease irrigation, and discard diseased stock rather than spraying.[^embrapa-pragas]

## Pruning cadence, sapeco blanching, and low-PAH curing

<a id="harvest-pruning-cadence"></a>
Operate Embrapa's five-cut system (*formação*, *colheita*, *limpeza*, *rebaixamento*, *decepa*) cleanly on **~18-month** production cycles outside summer psyllid peaks.[^embrapa-implantacao][^embrapa-cultivares][^embrapa-ampola] Grade stem fraction to end-use norms: Argentine Pharmacopoeia allows `<=10%` twigs with `>=0.8%` caffeine, whereas European Pharmacopoeia demands leaf-only cuts (`>=1.0%` caffeine).[^jeelani-2026-guayusa]

<a id="sapeco-enzyme-blanching"></a>
Deliver fresh harvest promptly to *sapeco* thermal scorching, which halts enzymatic browning by denaturing polyphenoloxidases and peroxidases while lowering moisture from ~60% down to **~35%** (measured industrial drum inlets reach 540–620 °C vs. 255–400 °C classic flame bands).[^vieira-sc-sapeco]

<a id="indirect-drying-vs-smoke"></a>
Complete moisture removal to **~6%** before *soque* crushing into *cancheada* using **indirect clean-air conveyor dryers** (~90–110 °C for 3 h) instead of direct wood-smoke rotary kilns (350–370 °C inlet / 80–82 °C outlet for 30 min).[^vieira-sc-sapeco] Avoiding direct flue gases prevents heavy PAH contamination (`>25 to 603 ng/g B[a]P` and `>150 to 2,230 ng/g PAH4` vs. `2.5 ng/g PAH4` in unsmoked samples) and cuts human urinary PAH uptake; advise brewing below **65 °C** (or cold *tereré*) to avoid IARC Group 2A esophageal thermal risk.[^oranuba-2019-pah][^lopes-2018-mate-biomarker]

[^embrapa-ampola]: [Embrapa Florestas (2021) — Comunicado Técnico 472 — Ampola da erva-mate (Gyropsylla spegazziniana)](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1135940/1/EmbrapaFlorestas-2021-ComunicadoTecnico472.pdf).
[^embrapa-pragas]: [Embrapa Florestas / SENAR-PR (2023) — Controle de plantas daninhas, pragas e doenças em erva-mate](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160218/1/EmbrapaFlorestas-Senar-2023-PlantasDaninhasPragasDoencasErvaMate.pdf).
[^vidal-2026-pests]: [Vidal et al. (2026) — Monitoring and sex pheromone biology of Thelosia camina defoliator in yerba mate](https://pmc.ncbi.nlm.nih.gov/articles/PMC12814357/).
[^embrapa-implantacao]: [Embrapa Florestas / SENAR-PR (2023) — Sistema de produção de erva-mate cultivada (Planejamento e implantação)](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1154525/1/EmbrapaFlorestas-Senar-2023-PlanejamentoImplantacaoErvaMate.pdf).
[^embrapa-cultivares]: [Embrapa Florestas — Cultivares de erva-mate e Sistema Erva 20](https://www.embrapa.br/en/web/florestas/erva-mate/cultivares).
[^jeelani-2026-guayusa]: [Jeelani (2026) — USP AQbD methylxanthine and hydroxycinnamoylquinic acid standards for mate and guayusa leaves](https://pmc.ncbi.nlm.nih.gov/articles/PMC13737835/).
[^vieira-sc-sapeco]: [Vieira et al. — Thermal processing, sapeco flame inactivation, and drying of yerba mate (Ilex paraguariensis)](https://www.scielo.br/j/cr/a/YtBTPmJFzyppRTFjL33WBNv/?lang=en).
[^oranuba-2019-pah]: [Oranuba et al. (2019) — Polycyclic aromatic hydrocarbons in yerba mate and cancer risk review](https://pmc.ncbi.nlm.nih.gov/articles/PMC6443446/).
[^lopes-2018-mate-biomarker]: [Lopes et al. (2018) — Exposure to PAHs from mate drinking in southern Brazil (n=244)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5835188/).
