---
type: Procedure
title: Harvest cowpea leaves, pods or seeds
description: Purpose-specific readiness and physical harvest; storage and cooking need separate protocols.
status: draft
sources:
- id: kalro-cowpea-2019
  title: KCEP-CRAL Cowpeas Extension Manual — Esilaba et al., KALRO, April 2019
  resource: https://kalroerepository.kalro.org/bitstreams/b2cca6e1-20a6-47a2-bd46-f594fc0ad97d/download
- id: worldveg-cowpea
  title: How to Grow Cowpea — AVRDC–The World Vegetable Center, Regional Center for Africa
  resource: https://avrdc.org/download/v4pp/training-farmers/1-6-other-gap/1-6-1-production-guides/Grow_Cowpea.pdf
- id: uon-cowpea-leaves
  title: A Manual on Production and Value Addition of Cowpea Leaves — Owade, Wanjiru, Abong’, Okoth and
    Mwang’ombe, University of Nairobi / FruVaSe
  resource: https://uni-goettingen.de/de/document/download/7bdc66fb9f83fb14773a92aff0752377.pdf/Kenya_Cowpea%20leaves%20postharvest%20handling%20and%20value%20addition%20Manual.pdf
- id: umd-southern-peas
  title: Growing Southern Peas in a Home Garden — University of Maryland Extension, updated 25 March 2026
  resource: https://extension.umd.edu/resource/growing-southern-peas-home-garden
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: leaf-ready
    kind: recommendation
    statement: KALRO calls for young, tender cowpea leaves, with repeated picking beginning about three
      weeks after planting and continuing weekly until flower buds appear.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.4.2, printed p. 22
    quantity:
      property: example_first_leaf_pick
      unit: week
      value: 3
      basis: After planting; source example, use tenderness and actual growth rather than a universal
        deadline.
  - id: leaf-worldveg
    kind: recommendation
    statement: WorldVeg starts weekly leaf harvest on well-grown cowpea at about five weeks after sowing
      in warmth or seven weeks in cool conditions.
    applicability:
      conditions: WorldVeg Regional Center for Africa soil-bed cowpea guidance; leaf-production branch,
        cultivar unspecified.
    evidence:
    - source_id: worldveg-cowpea
      relation: supports
      locator: PDF p. 2, Harvest and cooking
    quantity:
      property: warm_example_first_leaf_pick
      unit: week
      value: 5
      basis: After sowing under warm conditions; cool-source example is seven weeks.
  - id: leaf-action
    kind: recommendation
    statement: The University of Nairobi cowpea-leaf manual describes plucking leaves, harvesting during
      the cooler morning or evening, keeping harvests shaded and sorting out damaged produce.
    applicability:
      conditions: Kenyan leaf-value-chain guidance; physical picking and initial handling, not preservation.
    evidence:
    - source_id: uon-cowpea-leaves
      relation: supports
      locator: §2.2.2, printed pp. 4–5
  - id: leaf-grain-tradeoff
    kind: descriptive
    statement: WorldVeg warns that more cowpea leaf harvests reduce subsequent seed yield and seed size.
    applicability:
      conditions: WorldVeg Regional Center for Africa soil-bed cowpea guidance; leaf-production branch,
        cultivar unspecified.
    evidence:
    - source_id: worldveg-cowpea
      relation: supports
      locator: PDF p. 2, Harvest and cooking
  - id: young-pods
    kind: recommendation
    statement: For vegetable pods, KALRO advises hand harvesting while pods remain green and tender, with
      twelve to fifteen days after flowering as its timing example.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.4.2, printed p. 22
    quantity:
      property: example_tender_pod_interval
      unit: day
      min: 12
      max: 15
      basis: After flowering; not sowing-to-harvest duration or a yard-long-bean maturity rule.
  - id: fresh-seed
    kind: recommendation
    statement: For fresh shell peas, Maryland recommends picking pods when seeds reach full size, then
      shelling them.
    applicability:
      conditions: University of Maryland 2026 home-garden southern-pea guidance; warm-season soil production
        for seeds.
    evidence:
    - source_id: umd-southern-peas
      relation: supports
      locator: Harvesting Southern peas
  - id: dry-pods
    kind: recommendation
    statement: Handpick mature drying cowpea pods as they become ready; prompt harvest limits shattering,
      field weevil exposure and deterioration in humid weather.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §2.4.2, printed p. 22
  - id: drying-handling
    kind: recommendation
    statement: KALRO advises drying harvested pods on a clean mat, sheet or raised surface protected from
      rain, then threshing and removing debris and damaged grains.
    applicability:
      conditions: KALRO 2019 Kenyan soil-grown cowpea; select locally appropriate grain, leaf or dual-purpose
        planting material.
    evidence:
    - source_id: kalro-cowpea-2019
      relation: supports
      locator: §§3.1–3.3, printed pp. 23–24
  relations:
  - predicate: applies_to
    target: /crops/cowpea.md
---

# Harvest cowpea leaves, pods or seeds

Start with identified [cowpea](../crops/cowpea.md), its [care record](care-for-cowpea.md), and the intended harvested part. Follow any actual crop-treatment label restrictions before food harvest. Choose a leaf, tender-pod, fresh-seed or dry-seed endpoint; these are different stages and do not all maximize output on the same plant.

## Leaf harvest

<a id="leaf-ready"></a>
KALRO calls for young, tender cowpea leaves, with repeated picking beginning about three weeks after planting and continuing weekly until flower buds appear.[^kalro-cowpea-2019]

<a id="leaf-worldveg"></a>
WorldVeg starts weekly leaf harvest on well-grown cowpea at about five weeks after sowing in warmth or seven weeks in cool conditions.[^worldveg-cowpea]

<a id="leaf-action"></a>
The University of Nairobi cowpea-leaf manual describes plucking leaves, harvesting during the cooler morning or evening, keeping harvests shaded and sorting out damaged produce.[^uon-cowpea-leaves]

<a id="leaf-grain-tradeoff"></a>
WorldVeg warns that more cowpea leaf harvests reduce subsequent seed yield and seed size.[^worldveg-cowpea]

The timing examples disagree and do not identify the same cultivar or growing conditions. The University of Nairobi manual also starts its clock at emergence, unlike the sowing/planting clocks above. Do not combine these into a single maturity range. The common observable selection is a well-grown plant with tender leaves. For this draft repeated-picking branch, use actual growth and stop at flower-bud appearance as in KALRO; no promise is made to continue to WorldVeg's later endpoint.

Pluck selected tender leaves and retain the growing plant for follow-up; keep batches shaded and separate damaged material. Editorial restraint: this route sets no validated percentage of foliage to remove. If the crop is too small to take leaves without stripping it, defer picking and inspect growth first. Compare recovery before the next weekly picking opportunity; the interval is not a requirement to harvest a stressed plant. For a grain-priority plot, do not assume repeated leaf removal is cost-free.

The manuals also describe destructive whole-plant vegetable harvest, but disagree on its stage/timing. That method and its optimal density require a separate resolved branch; it is not silently substituted for repeated plucking here.

For the experimental context behind schedule choices, see [leaf-harvest strategy](../guides/cowpea-leaf-harvest-strategy.md). It does not supply a new removal percentage or replace the physical task above.

## Tender pods and fresh shell peas

<a id="young-pods"></a>
For vegetable pods, KALRO advises hand harvesting while pods remain green and tender, with twelve to fifteen days after flowering as its timing example.[^kalro-cowpea-2019]

<a id="fresh-seed"></a>
For fresh shell peas, Maryland recommends picking pods when seeds reach full size, then shelling them.[^umd-southern-peas]

Pick the intended tender pod or filled pod by hand. Shell filled pods to separate fresh seed; a tender whole-pod crop is harvested earlier. Keep the stages separate in harvest records. [Food-use scope](../crops/cowpea.md#food-use) describes cooked uses; this is not a raw-food or canning procedure.

## Dry-seed harvest

<a id="dry-pods"></a>
Handpick mature drying cowpea pods as they become ready; prompt harvest limits shattering, field weevil exposure and deterioration in humid weather.[^kalro-cowpea-2019]

<a id="drying-handling"></a>
KALRO advises drying harvested pods on a clean mat, sheet or raised surface protected from rain, then threshing and removing debris and damaged grains.[^kalro-cowpea-2019]

Inspect the crop repeatedly because pods may mature unevenly; take ready pods rather than waiting for all pods to reach one condition. Thresh dry pods gently on a clean surface to release seeds and sort the batch. These steps begin postharvest handling; they do not establish storage readiness. The source's moisture percentages and salt-test interpretation are inconsistent, so no biting test, fixed sun-drying duration or universal storage threshold is adopted. Before storing, obtain a calibrated cowpea moisture/storage protocol appropriate to the intended duration and packaging. Grain insect control, hermetic bag use, cooking and preservation remain open research tasks.

Record the part, dates, condition and amount actually harvested. A harvest record is not a prediction for another season or proof of a leaflet's yield estimate. [Source review](../sources/cowpea-research.md).


[^kalro-cowpea-2019]: [KCEP-CRAL Cowpeas Extension Manual — Esilaba et al., KALRO, April 2019](https://kalroerepository.kalro.org/bitstreams/b2cca6e1-20a6-47a2-bd46-f594fc0ad97d/download).
[^worldveg-cowpea]: [How to Grow Cowpea — AVRDC–The World Vegetable Center, Regional Center for Africa](https://avrdc.org/download/v4pp/training-farmers/1-6-other-gap/1-6-1-production-guides/Grow_Cowpea.pdf).
[^uon-cowpea-leaves]: [A Manual on Production and Value Addition of Cowpea Leaves — Owade, Wanjiru, Abong’, Okoth and Mwang’ombe, University of Nairobi / FruVaSe](https://uni-goettingen.de/de/document/download/7bdc66fb9f83fb14773a92aff0752377.pdf/Kenya_Cowpea%20leaves%20postharvest%20handling%20and%20value%20addition%20Manual.pdf).
[^umd-southern-peas]: [Growing Southern Peas in a Home Garden — University of Maryland Extension, updated 25 March 2026](https://extension.umd.edu/resource/growing-southern-peas-home-garden).
