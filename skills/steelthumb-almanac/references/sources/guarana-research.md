---
title: Guarana Research Sources
type: Source
status: draft
categories:
- herb-spice-flower
- source
summary: Verified primary institutional and peer-reviewed sources supporting guarana cultivation, clonal propagation, disease diagnostics, recalcitrant seed handling, and seed roasting guidance.
updated: '2026-11-14'
sources:
- id: npgs-grin-guarana
  title: 'USDA-ARS NPGS GRIN-Global Taxonomy: Paullinia cupana Kunth'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=27031
  license: Public Domain
- id: npgs-grin-sorbilis
  title: 'USDA-ARS NPGS GRIN-Global Taxonomy: Paullinia cupana var. sorbilis'
  resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102748
  license: Public Domain
- id: embrapa-sistema-2005
  title: 'Cultura do Guaranazeiro no Amazonas (4th ed., Sistemas de Produção 2)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/678408/1/SistemaProdGuarana.pdf
  license: Institutional publication
- id: embrapa-rondonia-2011
  title: 'Instruções para o cultivo do guaranazeiro em Rondônia (Embrapa Folder)'
  resource: https://www.infoteca.cnptia.embrapa.br/bitstream/doc/950541/1/folderguaranazeiro.pdf
  license: Institutional publication
- id: embrapa-brasil50-2023
  title: 'Brasil em 50 Alimentos: Guaraná (Embrapa 2023)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160571/1/Guarana-Brasil50Alimentos.pdf
  license: Institutional publication
- id: arruda-2007-cuttings
  title: 'Enraizamento de estacas herbáceas de guaranazeiro em diferentes substratos (Ciênc. agrotec. 31(1):236–241)'
  resource: https://www.scielo.br/j/cagro/a/tTGhQkznjch6L3McZLZMQFL/?format=pdf&lang=pt
  license: CC-BY
- id: nascimento-2023-review
  title: 'Guarana propagation strategies: a review (Brazilian Journal of Biology)'
  resource: https://www.scielo.br/j/bjb/a/6TrbZHTQSfXWsQTq3f3vsBc/?lang=en
  license: CC-BY
- id: bentes-2002-anthracnose
  title: 'Histologia da interação Colletotrichum guaranicola e Paullinia cupana var. sorbilis (Fitopatol. Bras.)'
  resource: https://www.scielo.br/j/fb/a/GscC6FzGPQTpBckw4SGMQFj/?lang=pt
  license: CC-BY
- id: nina-ufam-roasting
  title: 'Processos de secagem e torrefação na qualidade do pó de sementes de guaraná da cv. BRS Maués'
  resource: https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1190279/1/39938.pdf
  license: Institutional publication
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: guarana-research-evidence-base
    kind: descriptive
    statement: Primary technical coverage for Paullinia cupana rests on Embrapa Amazônia Ocidental and Rondônia production manuals, peer-reviewed Brazilian propagation and pathology studies, and UFAM/Embrapa thermal roasting evaluations; verified quantitative soil pH targets and Bahia-specific pruning calendars remain unrecovered gaps.
    evidence:
    - source_id: npgs-grin-guarana
      relation: supports
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: embrapa-rondonia-2011
      relation: supports
    - source_id: embrapa-brasil50-2023
      relation: supports
    - source_id: nascimento-2023-review
      relation: supports
    - source_id: arruda-2007-cuttings
      relation: supports
    - source_id: bentes-2002-anthracnose
      relation: supports
    - source_id: nina-ufam-roasting
      relation: supports
    - source_id: npgs-grin-sorbilis
      relation: supports
---

# Guarana Research Sources

This source dossier catalogs verified primary horticultural, taxonomic, pathological, and postharvest food-science literature consulted for [Guarana](../crops/guarana.md), [Establish Guarana](../procedures/establish-guarana.md), and [Harvest and Process Guarana](../procedures/harvest-guarana.md).

## Source Register & Research Scope

<a id="guarana-research-evidence-base"></a>
All sources listed below were inspected directly in full:

- **Botanical taxonomy & synonymy:** USDA-ARS NPGS GRIN-Global records establish accepted taxonomy for *Paullinia cupana* Kunth (Sapindaceae) [^npgs-grin-guarana] alongside synonymized Brazilian *P. cupana* var. *sorbilis* Ducke [^npgs-grin-sorbilis], complementing Brazilian horticultural separation of polyploid *sorbilis* (`2n = 210`) from Upper Orinoco *typica* [^nascimento-2023-review].
- **Institutional cultivation manuals (Amazonas & Rondônia):** Embrapa Amazônia Ocidental's 4th-edition *Sistema de Produção* provides detailed nursery specs (70% -> 40–50% shade, intermittent misting, 4:1 topsoil:sand + 3 kg/m³ superphosphate, 2,000 ppm IBA talc), field establishment (5 × 5 m, 40 cm pits, palm-frond shading), Jan/Apr–May goblet pruning schedules, symptom-keyed diagnostics (*C. guaranicola*, *L. adisi*, *F. decemcellulare*, *G. philippii*), and postharvest aril fermentation, 6 mm sieving, and pan roasting [^embrapa-sistema-2005]. Embrapa Rondônia complements this with manure/lime pit amendments, up to 1.5 m weed rings, and solar/dryer alternatives [^embrapa-rondonia-2011].
- **Recent breeding & seed vs. cutting conflicts:** Embrapa's 2023 food monograph documents the 19-cultivar release history including 18 clonal lines and the first resistant seed cultivar (`BRS-Noçoquém`) [^embrapa-brasil50-2023]. Peer-reviewed *Ciênc. agrotec.* [^arruda-2007-cuttings] and *Brazilian Journal of Biology* [^nascimento-2023-review] quantify recalcitrant seed desiccation vulnerability, 60–180 day slow emergence lacking an external radicle, substrate hypoxia effects, and cutting-genotype responses to exogenous IBA.
- **Pathology & roasting quality:** Light-microscopy histology confirms *C. guaranicola* attacks young foliage and delays parenchyma colonization ~48 h in resistant clones [^bentes-2002-anthracnose], while UFAM/Embrapa trials on `BRS Maués` demonstrate caffeine stability across clay and metal pan roasting versus higher residual moisture under solar drying [^nina-ufam-roasting].

## Open Gaps for Future Evidence

1. **Soil pH & base-saturation thresholds** (`soil_ph`): Primary Embrapa cultivation manuals omit numeric target pH bands beyond recommending lime in Rondônia pits (`affecting lime rate selection -> check Embrapa/CEPLAC soil fertility circular for Amazonian Latosols and Bahia coastal tablelands`).
2. **Exact recalcitrant seed moisture-content lethality curve & storage days** (`seed_desiccation_limit`): SciELO reviews cite rapid germination loss upon drying per Carvalho et al. (1982), whose primary tables were not directly accessible (`affecting seed-lot transit protocols for BRS-Noçoquém -> retrieve Carvalho et al. 1982 / BRS-Noçoquém release circular`).
3. **Regional phenology outside central Amazonas** (`bahia_pruning_timing`): Southern Bahia supplies major Brazilian output on different rainfall seasonality than Maués, Amazonas (`affecting pruning and thrips timing in Bahia -> consult CEPLAC / Bahian extension calendars`).

[^npgs-grin-guarana]: USDA-ARS NPGS GRIN-Global — *Paullinia cupana* Kunth ([npgsweb.ars-grin.gov](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=27031))
[^npgs-grin-sorbilis]: USDA-ARS NPGS GRIN-Global — *Paullinia cupana* var. *sorbilis* ([npgsweb.ars-grin.gov](https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=102748))
[^embrapa-sistema-2005]: Pereira JCR (ed.) 2005 — *Cultura do Guaranazeiro no Amazonas* (4th ed., Embrapa Amazônia Ocidental) ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/678408/1/SistemaProdGuarana.pdf))
[^embrapa-rondonia-2011]: Costa & Ferreira 2011 — *Instruções para o cultivo do guaranazeiro em Rondônia* ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/bitstream/doc/950541/1/folderguaranazeiro.pdf))
[^embrapa-brasil50-2023]: Embrapa 2023 — *Brasil em 50 Alimentos: Guaraná* ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160571/1/Guarana-Brasil50Alimentos.pdf))
[^arruda-2007-cuttings]: Arruda et al. 2007 — *Enraizamento de estacas herbáceas de guaranazeiro* ([scielo.br](https://www.scielo.br/j/cagro/a/tTGhQkznjch6L3McZLZMQFL/?format=pdf&lang=pt))
[^nascimento-2023-review]: Nascimento et al. — *Guarana propagation strategies: a review* ([scielo.br](https://www.scielo.br/j/bjb/a/6TrbZHTQSfXWsQTq3f3vsBc/?lang=en))
[^bentes-2002-anthracnose]: Bentes & Matsuoka 2002 — *Histologia da interação Colletotrichum guaranicola e Paullinia cupana* ([scielo.br](https://www.scielo.br/j/fb/a/GscC6FzGPQTpBckw4SGMQFj/?lang=pt))
[^nina-ufam-roasting]: Nina et al. UFAM/Embrapa — *Processos de secagem e torrefação na qualidade do pó de sementes de guaraná cv. BRS Maués* ([alice.cnptia.embrapa.br](https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1190279/1/39938.pdf))
