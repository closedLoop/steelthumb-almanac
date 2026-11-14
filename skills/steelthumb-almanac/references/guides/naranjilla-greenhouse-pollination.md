---
type: Guide
title: Naranjilla greenhouse reproduction decisions
description: Pollination and seasonal-light evidence, with boundaries for planning protected fruit production.
status: draft
sources:
- id: messinger-pollination
  title: 'J. Messinger, M. F. Martini, G. Rossi, J. Samuels and M. Lauerer — Successful pollination of
    the Neotropical crop Solanum quitoense by Bombus terrestris: behaviour, efficiency and yield (2016);
    manuscript V in Jana Messinger thesis, Bayreuth repository version 2019'
  resource: https://epub.uni-bayreuth.de/4229/1/2019-02.JM_Potential%20of%20the%20lulo%20as%20new%20tropical%20fruit_Bibliothek.pdf
- id: messinger-photoperiod
  title: 'Jana Messinger and Marianne Lauerer — Solanum quitoense, a new greenhouse crop for Central Europe:
    Flowering and fruiting respond to photoperiod (2015); manuscript III in Messinger thesis, repository
    version 2019'
  resource: https://epub.uni-bayreuth.de/4229/1/2019-02.JM_Potential%20of%20the%20lulo%20as%20new%20tropical%20fruit_Bibliothek.pdf
- id: almanza-pollination
  title: Maria Teresa Almanza Fandiño — Management of Bombus atratus bumblebees to pollinate Lulo (Solanum
    quitoense L), a native fruit from the Andes of Colombia; Ecology and Development Series 50, 2007
  resource: https://cuvillier.de/get/ebook/1482/9783867271875.pdf
- id: messinger-seasonal-quality
  title: Jana Messinger, Alexander Endreß, Felix Brauer, Stephan Schwarzinger and Marianne Lauerer — Physico-chemical
    and sensory quality of the lulo fruit is high but varies seasonally under greenhouse conditions; manuscript
    IV marked In preparation in Messinger thesis, repository version 2019
  resource: https://epub.uni-bayreuth.de/4229/1/2019-02.JM_Potential%20of%20the%20lulo%20as%20new%20tropical%20fruit_Bibliothek.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: self
    kind: descriptive
    statement: Hand self-pollination produced ripe lulo fruit in the Bayreuth experiment.
    applicability:
      conditions: Bayreuth greenhouse experiment on S. quitoense from Costa Rican-origin seed stock; treatment
        comparisons are local study results, not guaranteed yields.
    evidence:
    - source_id: messinger-pollination
      relation: supports
      locator: 'Manuscript V, Results: Fruit set, printed p. 154 / PDF p. 168'
  - id: bagged
    kind: descriptive
    statement: Flowers kept bagged without assisted pollination set no fruit in that greenhouse experiment.
    applicability:
      conditions: Bayreuth greenhouse experiment on S. quitoense from Costa Rican-origin seed stock; treatment
        comparisons are local study results, not guaranteed yields.
    evidence:
    - source_id: messinger-pollination
      relation: supports
      locator: 'Manuscript V, Results: Fruit set, printed p. 154 / PDF p. 168'
  - id: visits
    kind: descriptive
    statement: Repeated Bombus terrestris visits produced significantly more fruit set than a single visit
      in the experiment.
    applicability:
      conditions: Bayreuth greenhouse experiment on S. quitoense from Costa Rican-origin seed stock; treatment
        comparisons are local study results, not guaranteed yields.
    evidence:
    - source_id: messinger-pollination
      relation: supports
      locator: 'Manuscript V, Results: Fruit set and Figure 4, printed p. 154 / PDF p. 168'
  - id: comparison
    kind: descriptive
    statement: The study found repeated bumblebee visits and hand cross-pollination similarly effective
      for fruit set.
    applicability:
      conditions: Bayreuth greenhouse experiment on S. quitoense from Costa Rican-origin seed stock; treatment
        comparisons are local study results, not guaranteed yields.
    evidence:
    - source_id: messinger-pollination
      relation: supports
      locator: 'Manuscript V, Results: Fruit set and Figure 4, printed p. 154 / PDF p. 168'
  - id: controlled-context
    kind: descriptive
    statement: The photoperiod experiment used temperature-managed greenhouses and hand cross-pollinated
      all flowers.
    applicability:
      conditions: Bayreuth greenhouse study using Costa Rican-origin seed stock, temperature management
        and hand cross-pollination; seasonal comparisons are not universal lighting prescriptions.
    evidence:
    - source_id: messinger-photoperiod
      relation: supports
      locator: Manuscript III, Materials and methods, printed p. 98 / PDF p. 112
  - id: seasonal-fruiting
    kind: descriptive
    statement: The studied plants flowered and fruited under both summer long days and winter short days.
    applicability:
      conditions: Bayreuth greenhouse study using Costa Rican-origin seed stock, temperature management
        and hand cross-pollination; seasonal comparisons are not universal lighting prescriptions.
    evidence:
    - source_id: messinger-photoperiod
      relation: supports
      locator: Manuscript III, Results, printed p. 101 / PDF p. 115
  - id: lighting-result
    kind: descriptive
    statement: Supplemental winter lighting increased fruit number but did not increase yield measured
      as total fruit fresh mass per plant.
    applicability:
      conditions: Bayreuth greenhouse study using Costa Rican-origin seed stock, temperature management
        and hand cross-pollination; seasonal comparisons are not universal lighting prescriptions.
    evidence:
    - source_id: messinger-photoperiod
      relation: supports
      locator: Manuscript III, Results, printed pp. 104–106 / PDF pp. 118–120, Table 2 and Figure 5
  - id: extended-harvest
    kind: descriptive
    statement: The unlit winter cohort flowered again in spring and had the longest harvest period in
      this experiment.
    applicability:
      conditions: Bayreuth greenhouse study using Costa Rican-origin seed stock, temperature management
        and hand cross-pollination; seasonal comparisons are not universal lighting prescriptions.
    evidence:
    - source_id: messinger-photoperiod
      relation: supports
      locator: Manuscript III, Results, printed pp. 102–105 / PDF pp. 116–119
  - id: colombian-setting
    kind: descriptive
    statement: The Colombian pollination experiment used a planting enclosed above and at the sides with
      shade mesh.
    applicability:
      conditions: Cajicá, Colombia, mesh-enclosed research planting; 2005 pollination experiment reported
        in a 2007 thesis. Not a universal greenhouse or bee-species comparison.
    evidence:
    - source_id: almanza-pollination
      relation: supports
      locator: Section 2.3.3, printed p. 20 / PDF p. 31
  - id: colombian-bagged
    kind: descriptive
    statement: Some bagged lulo flowers set fruit in the Colombian experiment.
    applicability:
      conditions: Cajicá, Colombia, mesh-enclosed research planting; 2005 pollination experiment reported
        in a 2007 thesis. Not a universal greenhouse or bee-species comparison.
    evidence:
    - source_id: almanza-pollination
      relation: supports
      locator: Section 2.4.3 and Figure 2.14, printed p. 32 / PDF p. 43
  - id: colombian-visits
    kind: descriptive
    statement: The Colombian study reported significantly greater fruit set among Bombus atratus-visited
      flowers than among bagged flowers.
    applicability:
      conditions: Cajicá, Colombia, mesh-enclosed research planting; 2005 pollination experiment reported
        in a 2007 thesis. Not a universal greenhouse or bee-species comparison.
    evidence:
    - source_id: almanza-pollination
      relation: supports
      locator: Section 2.4.3 and Figure 2.14, printed p. 32 / PDF p. 43
  - id: quality-ripeness
    kind: descriptive
    statement: The seasonal-quality study sampled only fully ripe, undamaged lulo fruit.
    applicability:
      conditions: Bayreuth seasonal greenhouse study, material identified by authors as var. septentrionale;
        manuscript in thesis, not confirmed here as a separately published journal article.
    evidence:
    - source_id: messinger-seasonal-quality
      relation: supports
      locator: Manuscript IV, Materials and Methods, printed p. 121 / PDF p. 135
  - id: seasonal-sweetness
    kind: descriptive
    statement: The study panel perceived winter-harvested fruit as less sweet than spring- and summer-harvested
      fruit.
    applicability:
      conditions: Bayreuth seasonal greenhouse study, material identified by authors as var. septentrionale;
        manuscript in thesis, not confirmed here as a separately published journal article.
    evidence:
    - source_id: messinger-seasonal-quality
      relation: supports
      locator: Manuscript IV, printed p. 134 / PDF p. 148; Figure 3, printed p. 132 / PDF p. 146
  - id: liking-limit
    kind: descriptive
    statement: The authors did not measure overall aroma liking and called for further consumer tests.
    applicability:
      conditions: Bayreuth seasonal greenhouse study, material identified by authors as var. septentrionale;
        manuscript in thesis, not confirmed here as a separately published journal article.
    evidence:
    - source_id: messinger-seasonal-quality
      relation: supports
      locator: Manuscript IV, Aroma intensity, printed p. 137 / PDF p. 151
---

# Naranjilla greenhouse reproduction decisions

Use this when assessing greenhouse fruit production of [naranjilla / lulo](../crops/naranjilla.md). A seed-starting greenhouse and a fruit-production greenhouse have different requirements; the existence of a germination task does not resolve pollination.

## What the experiment establishes

<a id="self"></a>
Hand self-pollination produced ripe lulo fruit in the Bayreuth experiment.[^messinger-pollination]

<a id="bagged"></a>
Flowers kept bagged without assisted pollination set no fruit in that greenhouse experiment.[^messinger-pollination]

<a id="visits"></a>
Repeated Bombus terrestris visits produced significantly more fruit set than a single visit in the experiment.[^messinger-pollination]

<a id="comparison"></a>
The study found repeated bumblebee visits and hand cross-pollination similarly effective for fruit set.[^messinger-pollination]

These results distinguish compatibility from pollen transfer. Calling a plant self-compatible does not establish that an enclosed, unattended flower will produce a mature fruit. Likewise, seeing an insect once is not equivalent to verifying an effective pollination service. This is an interpretation of the local comparison, not a universal visit-count prescription.

## Investigate flowers without assuming the cause

Record plant/material identity, whether flowers are opening, the observed flower form, any visible pollen transfer or visits, and what happens afterward. Keep initial fruit swelling, later abortion and ripe harvest as separate observations. An open flower is not a recorded successful pollination, and a swelling ovary is not a harvested fruit.

If flowers are absent, investigate reproductive development and growing conditions before introducing a pollinator. If flowers are present but no fruit develops, investigate pollen transfer alongside temperature, moisture, nutrition and plant health. If fruit starts then drops, retain that sequence rather than counting it as no flowering. These are editorial investigation steps; they do not establish a diagnosis or treatment efficacy.

Before adopting assisted pollination, obtain a complete method appropriate to the actual flower type and material. The study's hand treatments were controlled experimental comparisons, not a fully specified household brushing or vibration protocol. This guide does not invent electric-toothbrush duration, vibration frequency, donor ratio, colony density or a visit target. Nor does an experiment with one bumblebee species authorize moving that species to another region.

## Evidence boundaries and next steps

The source documents a greenhouse result, not year-round suitability for every climate or an optimized container system. Its growing conditions are experimental context; pot volume and nutrient products cannot be extracted as a complete home-production recipe. Use the [source audit](../sources/naranjilla-pollination-research.md) for statistical and method qualifications.

The original photoperiod study is now inspected below; the Colombian comparison is now inspected below. Complete greenhouse climate, nursery-to-flowering development, pruning, nutrient/water management and a practical local pollination method before claiming a full protected fruit-production route. Current [field tasks](../procedures/plant-naranjilla-in-ground.md) and [market harvest](../procedures/harvest-naranjilla.md) retain their own scope; no greenhouse result automatically validates their combination.


[^messinger-pollination]: [J. Messinger, M. F. Martini, G. Rossi, J. Samuels and M. Lauerer — Successful pollination of the Neotropical crop Solanum quitoense by Bombus terrestris: behaviour, efficiency and yield (2016); manuscript V in Jana Messinger thesis, Bayreuth repository version 2019](https://epub.uni-bayreuth.de/4229/1/2019-02.JM_Potential%20of%20the%20lulo%20as%20new%20tropical%20fruit_Bibliothek.pdf).


## Seasonal light evidence and greenhouse planning

<a id="controlled-context"></a>
The photoperiod experiment used temperature-managed greenhouses and hand cross-pollinated all flowers.[^messinger-photoperiod]

<a id="seasonal-fruiting"></a>
The studied plants flowered and fruited under both summer long days and winter short days.[^messinger-photoperiod]

<a id="lighting-result"></a>
Supplemental winter lighting increased fruit number but did not increase yield measured as total fruit fresh mass per plant.[^messinger-photoperiod]

<a id="extended-harvest"></a>
The unlit winter cohort flowered again in spring and had the longest harvest period in this experiment.[^messinger-photoperiod]

These findings support considering lulo as a protected fruit crop beyond its Andean production regions. They do not establish that any natural-light greenhouse, latitude or sowing month will reproduce the result. “Without supplemental lighting” is not “without heating or pollination management.” The study's supplemental-light treatment occupied a separate greenhouse, and seasonal comparisons also span changing environmental conditions; it is not a replicated test of day length alone across identical rooms.

Before choosing a lighting system or crop calendar, state the objective: earlier harvest, more individual fruit, total harvested mass, fruit quality or continuity of supply. These are different outcomes. A greater cumulative harvest over a longer crop occupation is not automatically greater yield per unit time or a better economic result. Neither a numerical lamp setting nor a pot volume from experimental methods is an optimized production prescription.

For a local trial, record material, sowing date, plant age, day length and available light, temperature, pollination method, initial fruit set, abortion and dated harvest mass. This is an editorial measurement plan, not a supplied field report or validated trial design. Keep flowering-stage observations separate from nursery success. Compare results over a defined observation period and retain failures; do not discard an unproductive season when estimating feasibility.

The next practical greenhouse route still needs local environmental controls, pollination implementation, irrigation/nutrition, pruning and material selection. Seasonal fruit-quality evidence is now inspected below; the redox/ripening manuscript has also been inspected, but practical storage remains unresolved. The [nursery](../procedures/germinate-naranjilla-seed.md) and [field planting](../procedures/plant-naranjilla-in-ground.md) tasks do not fill those protected-production gaps.

[^messinger-photoperiod]: [Jana Messinger and Marianne Lauerer — Solanum quitoense, a new greenhouse crop for Central Europe: Flowering and fruiting respond to photoperiod (2015); manuscript III in Messinger thesis, repository version 2019](https://epub.uni-bayreuth.de/4229/1/2019-02.JM_Potential%20of%20the%20lulo%20as%20new%20tropical%20fruit_Bibliothek.pdf).


## Colombian comparison: preserve the environment and method

<a id="colombian-setting"></a>
The Colombian pollination experiment used a planting enclosed above and at the sides with shade mesh.[^almanza-pollination]

<a id="colombian-bagged"></a>
Some bagged lulo flowers set fruit in the Colombian experiment.[^almanza-pollination]

<a id="colombian-visits"></a>
The Colombian study reported significantly greater fruit set among Bombus atratus-visited flowers than among bagged flowers.[^almanza-pollination]

This result differs from the absence of fruit set in Bayreuth's bagged greenhouse flowers. Treat it as a reason to preserve the experimental setting, flower handling and pollen-transfer opportunity; it does not erase either observation. Neither experiment isolates every environmental cause of that difference, and the studies do not make a direct randomized comparison between bee species.

Do not use the Colombian result to promise that a fan or wind alone will produce fruit in an enclosed greenhouse. Conversely, do not generalize the German result into a claim that every unvisited lulo flower is incapable of setting fruit. Record actual setting and treatment before comparing outcomes.

The Colombian methods tag a flower after an observed visit but do not explicitly describe rebagging that flower afterward. Therefore this guide does not equate that treatment with a rigorously isolated single-visit treatment or infer a universal minimum visit count. The [Colombian source audit](../sources/naranjilla-colombian-pollination-research.md) records this and the sample-count differences requiring clarification.

For local production planning, select a region-appropriate pollination method and verify the sequence from flower through ripe harvest. A scientific comparison is evidence to inform that plan, not a complete colony-rearing, bee-release or hand-pollination procedure. No new garden result is claimed.

[^almanza-pollination]: [Maria Teresa Almanza Fandiño — Management of Bombus atratus bumblebees to pollinate Lulo (Solanum quitoense L), a native fruit from the Andes of Colombia; Ecology and Development Series 50, 2007](https://cuvillier.de/get/ebook/1482/9783867271875.pdf).


## Seasonal fruit quality: compare the same harvest purpose

<a id="quality-ripeness"></a>
The seasonal-quality study sampled only fully ripe, undamaged lulo fruit.[^messinger-seasonal-quality]

<a id="seasonal-sweetness"></a>
The study panel perceived winter-harvested fruit as less sweet than spring- and summer-harvested fruit.[^messinger-seasonal-quality]

<a id="liking-limit"></a>
The authors did not measure overall aroma liking and called for further consumer tests.[^messinger-seasonal-quality]

Do not equate this sampling stage with the [INIAP market-harvest procedure](../procedures/harvest-naranjilla.md), or use a fruit's earlier transport stage to predict its final eating quality. Different harvest purposes require different comparisons. Likewise, a seasonal sensory difference does not prove that all consumers prefer one season's fruit or that an individual fruit has the expected taste.

For a local quality comparison, retain planting material, harvest date, ripeness description and handling history. Record appearance, texture and flavour observations separately from instrument readings and personal liking. This is an editorial recordkeeping suggestion, not a validated sensory-testing protocol or supplied observation. One refractometer number cannot stand in for every aspect of eating quality, and acidity measurements here do not establish preservation safety.

The seasonal comparison does not isolate light from every other seasonal or crop-age influence. Nor does a softer sample establish a specific refrigerator life. The study's interpretation of possible handling or marketing consequences needs direct testing before becoming a storage or commercial recommendation. A grower still needs an applicable food-preparation and storage source; no recipe or shelf-life guarantee is provided here.

[^messinger-seasonal-quality]: [Jana Messinger, Alexander Endreß, Felix Brauer, Stephan Schwarzinger and Marianne Lauerer — Physico-chemical and sensory quality of the lulo fruit is high but varies seasonally under greenhouse conditions; manuscript IV marked In preparation in Messinger thesis, repository version 2019](https://epub.uni-bayreuth.de/4229/1/2019-02.JM_Potential%20of%20the%20lulo%20as%20new%20tropical%20fruit_Bibliothek.pdf).

The [ripening/redox source review](../sources/naranjilla-pollination-research.md) now records why that experiment does not establish shelf life or a human health benefit. Further storage guidance requires different evidence.
