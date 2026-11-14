---
type: Guide
title: 'Selecting Shum material: preference evidence'
description: Distinguish local farmer priorities, consumer taste and experimental establishment settings.
status: draft
sources:
- id: nakyewa-shum2021
  title: Brenda Nakyewa, Godfrey Sseremba, Nahamya Pamela Kabod, Moses Rwothtimutung, Tadeo Kyebalyenda,
    Kenneth Waholi, Ruth Buteme, Mildred Julian Nakanwangi, Gerard Bishop and Elizabeth Balyejusa Kizito
    (2021) — Farmer preferred traits and genotype choices in Solanum aethiopicum L., Shum group
  resource: https://link.springer.com/article/10.1186/s13002-021-00455-y
- id: joseph-shum2022
  title: Mulindwa Joseph, Sseremba Geoffrey, Bbosa Tom, Nakanwagi Mildred Julian, Musubire Brian Justus,
    Gerard James Bishop, Nahamya Pamela Kabod and Kizito Elizabeth Balyejusa (2022) — Trader acceptability
    of African eggplant genotypes and effect of bio-control treatments on consumer sensory acceptability;
    doi:10.1111/ijfs.15977
  resource: https://ucudir.ucu.ac.ug/server/api/core/bitstreams/95e648d9-7895-4beb-bacd-f105fdbfe1e3/content
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: evaluation
    kind: descriptive
    statement: Farmers ranked Shum genotypes using perceived pest/disease damage, yield, appearance, drought
      resilience and leaf texture.
    applicability:
      conditions: Nakyewa et al. 2021 participatory evaluation in Wakiso, Luwero and Mukono, Uganda; farmer
        preference scores, not universal cultivar performance or a retail seed recommendation.
    evidence:
    - source_id: nakyewa-shum2021
      relation: supports
      locator: Materials and methods, Genotype selections and Farmer genotype preferences
  - id: taste-limit
    kind: descriptive
    statement: The authors report that highly ranked E12 had bitter-taste feedback from an unpublished
      consumer assessment.
    applicability:
      conditions: Nakyewa et al. 2021 participatory evaluation in Wakiso, Luwero and Mukono, Uganda; farmer
        preference scores, not universal cultivar performance or a retail seed recommendation.
    evidence:
    - source_id: nakyewa-shum2021
      relation: supports
      locator: Discussion, Farmers genotypes of preference
  - id: layout
    kind: descriptive
    statement: Study plots used 60 cm between rows and 30 cm within rows.
    applicability:
      conditions: Nakyewa et al. 2021 participatory evaluation in Wakiso, Luwero and Mukono, Uganda; farmer
        preference scores, not universal cultivar performance or a retail seed recommendation.
    evidence:
    - source_id: nakyewa-shum2021
      relation: supports
      locator: Materials and methods, Field layout and planting
    quantity:
      property: experimental_row_spacing
      unit: cm
      value: 60
      basis: Experimental between-row spacing; within-row spacing separately stated as 30 cm, not an optimum.
  - id: sensory-material
    kind: descriptive
    statement: The published sensory study compared E11, E15 and E16 under Trichoderma, arbuscular mycorrhizal
      fungi and untreated conditions.
    applicability:
      conditions: Joseph et al. 2022, cultivated Shum genotypes E11/E15/E16 in Luwero, Uganda; study-specific
        sensory evaluation, not universal preference, seed authentication or inoculant advice.
    evidence:
    - source_id: joseph-shum2022
      relation: supports
      locator: Printed p. 2, Selection of study materials and experimental design
  - id: consumer-panel
    kind: descriptive
    statement: The consumer panel recruited 25 farmers from Luwero and evaluated steamed samples grown
      during the heavy-rain season.
    applicability:
      conditions: Joseph et al. 2022, cultivated Shum genotypes E11/E15/E16 in Luwero, Uganda; study-specific
        sensory evaluation, not universal preference, seed authentication or inoculant advice.
    evidence:
    - source_id: joseph-shum2022
      relation: supports
      locator: Printed p. 3, Consumer acceptability analysis
    quantity:
      property: consumer_panel_size
      unit: person
      value: 25
      basis: Recruited consumer panellists; not the separate trained descriptive panel or trader sample.
  - id: consumer-treatment
    kind: descriptive
    statement: Table 3 reports no statistically significant treatment main effect for consumer appearance,
      bitterness, mouth-feel, flavour or taste ratings at its stated significance threshold.
    applicability:
      conditions: Joseph et al. 2022, cultivated Shum genotypes E11/E15/E16 in Luwero, Uganda; study-specific
        sensory evaluation, not universal preference, seed authentication or inoculant advice.
    evidence:
    - source_id: joseph-shum2022
      relation: supports
      locator: Printed p. 6, Table 3, Treat row and significance note
  - id: consumer-interaction
    kind: descriptive
    statement: Table 3 reports a significant treatment-by-genotype interaction for taste, so the pooled
      treatment result does not establish identical responses across genotypes.
    applicability:
      conditions: Joseph et al. 2022, cultivated Shum genotypes E11/E15/E16 in Luwero, Uganda; study-specific
        sensory evaluation, not universal preference, seed authentication or inoculant advice.
    evidence:
    - source_id: joseph-shum2022
      relation: supports
      locator: Printed p. 6, Table 3, Treat*Genotype row, Taste column
---

# Selecting Shum material: preference evidence

<a id="evaluation"></a>
Farmers ranked Shum genotypes using perceived pest/disease damage, yield, appearance, drought resilience and leaf texture.[^nakyewa-shum2021]

<a id="taste-limit"></a>
The authors report that highly ranked E12 had bitter-taste feedback from an unpublished consumer assessment.[^nakyewa-shum2021]

<a id="layout"></a>
Study plots used 60 cm between rows and 30 cm within rows.[^nakyewa-shum2021]

For the [Shum crop](../crops/shum-eggplant-leaves.md), first choose the intended product: food leaves or seed. Ask the seed source for the actual cultivar/accession identity, intended market and applicable regional instructions. A study code is not proof of a currently released variety or available seed lot.

Editorial selection checklist: compare leaf texture, cooking expectations, taste, picking method and regrowth with local consumers' needs. Keep these separate from seed yield and visual vigor. Where practical, record a small local comparison using identified material; this is a proposed evaluation, not an observed result. Do not infer genetic disease resistance solely from appearance or farmer scores.

The unpublished taste assessment is reported by the authors, not independently inspected here. Its sample, preparation and protocol are unknown. It qualifies any recommendation based on field preference alone; it does not prove all E12 material is unacceptable to all consumers. The article's genotype advancement discussion is not a seed-release record.

The abstract says six farms, while the field-layout section says six fields per district. That unresolved design discrepancy prevents a confident field-count claim. No numerical yield gain or resistance effect is adopted. The study does not supply the missing leaf-crop sowing depth, nursery medium or fertilizer recipe. Keep [establishment gaps](shum-establishment.md) visible and use the [harvest choices](../procedures/harvest-shum-shoots.md) only for established plants. [Source review](../sources/shum-research.md).


[^nakyewa-shum2021]: [Brenda Nakyewa, Godfrey Sseremba, Nahamya Pamela Kabod, Moses Rwothtimutung, Tadeo Kyebalyenda, Kenneth Waholi, Ruth Buteme, Mildred Julian Nakanwangi, Gerard Bishop and Elizabeth Balyejusa Kizito (2021) — Farmer preferred traits and genotype choices in Solanum aethiopicum L., Shum group](https://link.springer.com/article/10.1186/s13002-021-00455-y).


## Named selections versus study codes

UCU has published descriptions for [UCU-Nakati 1](../cultivars/ucu-nakati-1.md), [2](../cultivars/ucu-nakati-2.md) and [3](../cultivars/ucu-nakati-3.md). Their mapping to this study’s E-codes remains unverified. Ask for the exact name and lot; do not assume a numeric suffix identifies a study genotype.


## Published consumer evidence

<a id="sensory-material"></a>
The published sensory study compared E11, E15 and E16 under Trichoderma, arbuscular mycorrhizal fungi and untreated conditions.[^joseph-shum2022]

<a id="consumer-panel"></a>
The consumer panel recruited 25 farmers from Luwero and evaluated steamed samples grown during the heavy-rain season.[^joseph-shum2022]

<a id="consumer-treatment"></a>
Table 3 reports no statistically significant treatment main effect for consumer appearance, bitterness, mouth-feel, flavour or taste ratings at its stated significance threshold.[^joseph-shum2022]

<a id="consumer-interaction"></a>
Table 3 reports a significant treatment-by-genotype interaction for taste, so the pooled treatment result does not establish identical responses across genotypes.[^joseph-shum2022]

E12 was not among this study's test materials. This publication therefore does not independently validate the earlier unpublished E12 feedback or identify which UCU-Nakati name belongs to which study code.

Interpret the consumer panel separately from the paper's trained descriptive panel, which assessed two seasons. A non-significant main effect is not proof of equivalence or absence of a context-dependent effect. Neither the pooled result nor one interaction establishes that a commercial fungal product will improve a household's preferred flavour. The inspected methods do not provide an operational strain/product, dose and application protocol for adoption here.

For selection, compare the intended market's appearance preferences with consumers' response to the prepared leaves. Record identity and preparation alongside taste feedback. This is an editorial evaluation plan, not a recommendation to reproduce the experimental soil treatments. The laboratory steaming method is not adopted as a validated household food-safety endpoint or storage procedure.

[^joseph-shum2022]: [Mulindwa Joseph, Sseremba Geoffrey, Bbosa Tom, Nakanwagi Mildred Julian, Musubire Brian Justus, Gerard James Bishop, Nahamya Pamela Kabod and Kizito Elizabeth Balyejusa (2022) — Trader acceptability of African eggplant genotypes and effect of bio-control treatments on consumer sensory acceptability; doi:10.1111/ijfs.15977](https://ucudir.ucu.ac.ug/server/api/core/bitstreams/95e648d9-7895-4beb-bacd-f105fdbfe1e3/content).
