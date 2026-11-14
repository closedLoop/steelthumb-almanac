---
type: Procedure
title: Harvest and dehull emmer
description: Initial mechanical harvest and hull-removal decisions, with home-processing gaps.
status: draft
sources:
- id: ltz-emmer
  title: LTZ Augustenberg — Emmer
  resource: https://ltz.landwirtschaft-bw.de/,Lde/Startseite/Kulturpflanzen/Emmer
- id: ltz-emmer2019
  title: 'Martina Reinsch — Emmer, Hinweise zum Pflanzenbau: Ökologischer Landbau, LTZ, September 2019'
  resource: https://ltz.landwirtschaft-bw.de/site/pbs-bw-mlr-root/get/documents_E-1276802920/MLR.LEL/PB5Documents/ltz_ka/Service/Schriftenreihen/Hinweise%20zum%20Pflanzenbau/%C3%96kolandbau/HinweisePflanzenbau_Emmer_DL/Pflanzenbau%20Emmer.pdf
- id: uvm-emmer2022
  title: Heather Darby and Sophia Wilcox Warren — 2022 Spring Emmer Variety Trial, UVM Extension, April
    2023
  resource: https://www.uvm.edu/d10-files/documents/2024-08/2022_Spring_Emmer_Variety_Trial.pdf
- id: sfu-emmer-processing
  title: Simon Fraser University Department of Archaeology — Non-Mechanised Emmer Processing in Highland
    Ethiopia
  resource: https://www.sfu.ca/archaeology/research/research/etap/emmer.html
- id: aau-emmer-thesis
  title: Kassahun Tesfaye — Morphological and Biochemical Diversity of Emmer Wheat in Ethiopia, Addis
    Ababa University thesis; date unresolved
  resource: https://etd.aau.edu.et/items/435cf21b-f714-480e-80c3-60326456cb2e
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: harvest
    kind: recommendation
    statement: LTZ describes combine harvesting and recommends dry awns so they detach readily from hulled
      spikelets.
    applicability:
      conditions: LTZ Augustenberg emmer field guidance, Baden-Württemberg, undated page inspected 2026-09-28.
        Winter and spring material need matching local seasons; not a container or soilless protocol.
    evidence:
    - source_id: ltz-emmer
      relation: supports
      locator: Ernte
  - id: rachis
    kind: descriptive
    statement: Emmer’s ear axis is very brittle.
    applicability:
      conditions: LTZ Augustenberg emmer field guidance, Baden-Württemberg, undated page inspected 2026-09-28.
        Winter and spring material need matching local seasons; not a container or soilless protocol.
    evidence:
    - source_id: ltz-emmer
      relation: supports
      locator: Ernte
  - id: dehull
    kind: recommendation
    statement: Remove emmer hulls before food use.
    applicability:
      conditions: LTZ Augustenberg emmer field guidance, Baden-Württemberg, undated page inspected 2026-09-28.
        Winter and spring material need matching local seasons; not a container or soilless protocol.
    evidence:
    - source_id: ltz-emmer
      relation: supports
      locator: Verwertung
  - id: delay-loss
    kind: descriptive
    statement: The organic guide warns that waiting too long after appropriate maturity can cause ear-axis
      breakage and harvest losses.
    applicability:
      conditions: LTZ September 2019 organic emmer guidance, Germany; named cultivar and winter/spring
        habit must be retained. Field machinery guidance, not a household or soilless trial.
    evidence:
    - source_id: ltz-emmer2019
      relation: supports
      locator: Printed page 5 — Erntezeitpunkt
  - id: vermont-process
    kind: descriptive
    statement: UVM harvested on August 5 with an Almaco SPC50 plot combine, then used a Trumpet Abrasion
      Dehuller before measuring test weight.
    applicability:
      conditions: Eight spring-emmer varieties, Borderview Research Farm, Alburgh, Vermont, 2022, Covington
        silty clay loam following corn; four replicated blocks. Fixed trial practices, not an optimized
        rate or successful food-quality guarantee.
    evidence:
    - source_id: uvm-emmer2022
      relation: supports
      locator: PDF page 3 — harvest and grain-quality methods
  - id: vermont-outcome
    kind: descriptive
    statement: The researchers reported elevated DON across all tested emmer varieties and judged that
      season’s grain unsuitable for human consumption.
    applicability:
      conditions: Eight spring-emmer varieties, Borderview Research Farm, Alburgh, Vermont, 2022, Covington
        silty clay loam following corn; four replicated blocks. Fixed trial practices, not an optimized
        rate or successful food-quality guarantee.
    evidence:
    - source_id: uvm-emmer2022
      relation: supports
      locator: PDF page 5 — Discussion
  - id: ethiopian-stages
    kind: descriptive
    statement: SFU documented field threshing and winnowing, household sieving and winnowing, and pounding
      in its emmer-processing investigation.
    applicability:
      conditions: SFU ethnoarchaeological investigation of small-scale household emmer production in the
        northern Ethiopian highlands; undated project account inspected 2026-09-28. Not a complete operational
        protocol or a survey of all Ethiopian households.
    evidence:
    - source_id: sfu-emmer-processing
      relation: supports
      locator: Paragraph beginning Interviews were completed
  - id: ethiopian-labor
    kind: descriptive
    statement: The project reports that women carried most non-mechanised emmer-processing labor in the
      studied context.
    applicability:
      conditions: SFU ethnoarchaeological investigation of small-scale household emmer production in the
        northern Ethiopian highlands; undated project account inspected 2026-09-28. Not a complete operational
        protocol or a survey of all Ethiopian households.
    evidence:
    - source_id: sfu-emmer-processing
      relation: supports
      locator: Closing discussion beginning Despite high processing costs
  - id: arsi-bale-milling
    kind: descriptive
    statement: The thesis describes household stone grinding followed by air separation and sieving; further
      grinding depends on the intended food.
    applicability:
      conditions: Thesis interviews and observations in emmer-growing communities of Arsi and Bale, southeastern
        Ethiopia; methods section 3.3. Historical survey context, not a universal Ethiopian practice;
        publication date unresolved.
    evidence:
    - source_id: aau-emmer-thesis
      relation: supports
      locator: Printed pages 83–84, section 4.3.4
  - id: arsi-bale-hand-harvest
    kind: descriptive
    statement: The survey describes sickle harvesting before emmer is completely dry to reduce loss from
      brittle ears.
    applicability:
      conditions: Historical interviews and field observations in emmer-growing communities of Arsi and
        Bale, southeastern Ethiopia, thesis section 4.3.1; publication date unresolved. Describes surveyed
        practices, not tested recommendations or all Ethiopian farms.
    evidence:
    - source_id: aau-emmer-thesis
      relation: supports
      locator: Printed page 80, Harvesting and threshing
  relations:
  - predicate: applies_to
    target: /crops/emmer.md
---

# Harvest and dehull emmer

## Purpose and prerequisites

Collect mature food grain, then prepare for hull removal. Arrange machinery-specific instructions, an experienced operator, grain-moisture testing and a suitable dehuller or processing service. The source’s regional calendar is not a maturity test for every climate.

## Supported operations

<a id="harvest"></a>
LTZ describes combine harvesting and recommends dry awns so they detach readily from hulled spikelets.[^ltz-emmer]

<a id="rachis"></a>
Emmer’s ear axis is very brittle.[^ltz-emmer]

<a id="dehull"></a>
Remove emmer hulls before food use.[^ltz-emmer]

Editorial trial: inspect retained heads, collected grain and discharge for incomplete threshing, broken kernels and losses. Pause for operator adjustment if output is unsuitable. Record settings and grain condition; no acceptable loss fraction or universal drum speed is established. Dry awns alone do not prove storage readiness or food quality.

## Timing tradeoff

<a id="delay-loss"></a>
The organic guide warns that waiting too long after appropriate maturity can cause ear-axis breakage and harvest losses.[^ltz-emmer2019]

Follow grain development as well as the dry-awn cue; do not replace missing moisture measurement with a fixed calendar date. Record broken heads and grain loss separately from lodged stems. Neither observation by itself supplies a drying or food-quality decision.

## Vermont trial: processing and retained failure

<a id="vermont-process"></a>
UVM harvested on August 5 with an Almaco SPC50 plot combine, then used a Trumpet Abrasion Dehuller before measuring test weight.[^uvm-emmer2022]

<a id="vermont-outcome"></a>
The researchers reported elevated DON across all tested emmer varieties and judged that season’s grain unsuitable for human consumption.[^uvm-emmer2022]

This is the source authors’ assessment of their crop, not a new field report or a universal food-grade threshold. The record demonstrates why harvesting and dehulling do not themselves establish food acceptance. Obtain applicable grain-quality sampling and testing before food use; do not infer absence of contamination from hull removal or appearance. No home detoxification method is supplied. The report does not supply dehuller settings or a complete drying protocol.

## Ethiopian household processing evidence

<a id="ethiopian-stages"></a>
SFU documented field threshing and winnowing, household sieving and winnowing, and pounding in its emmer-processing investigation.[^sfu-emmer-processing]

<a id="ethiopian-labor"></a>
The project reports that women carried most non-mechanised emmer-processing labor in the studied context.[^sfu-emmer-processing]

These documented activities establish a household processing context, not executable equipment settings. Tool dimensions, grain conditioning, repetitions, separation checks and storage targets remain missing. Plan processing labor explicitly; do not assume combine access or automatic hull removal. No measured throughput or universal assignment of work is inferred.

## Arsi–Bale milling account

<a id="arsi-bale-milling"></a>
The thesis describes household stone grinding followed by air separation and sieving; further grinding depends on the intended food.[^aau-emmer-thesis]

This descriptive sequence connects grain processing to the [food preparations](../crops/emmer.md#arsi-bale-foods). It does not establish grain conditioning, tool settings, repeat counts or a food-quality acceptance test. Do not treat the account as an instruction to consume incompletely cleaned grain.

## Arsi–Bale hand-harvest account

<a id="arsi-bale-hand-harvest"></a>
The survey describes sickle harvesting before emmer is completely dry to reduce loss from brittle ears.[^aau-emmer-thesis]

This supplies a hand-tool example and a qualitative loss-avoidance cue. It does not specify grain developmental stage, measured harvest moisture or a drying protocol. Keep this hand-harvest account separate from the German combine cue; neither proves storage readiness. Local labor and weather constraints need resolution before adopting the sequence.

## Processing and follow-up

Keep threshing, hull removal and cleaning distinguishable. Obtain a method tested on the actual emmer lot before milling. A spelt dehuller’s performance does not establish emmer settings or recovery. If grain appears contaminated or deteriorated, keep it separate for assessment before food processing.

Home cutting/threshing, dehulling operation, moisture limits, drying and duration-specific storage require further evidence. [Emmer crop](../crops/emmer.md) · [Establishment](establish-food-emmer.md) · [Sources](../sources/emmer-research.md).


[^ltz-emmer]: [LTZ Augustenberg — Emmer](https://ltz.landwirtschaft-bw.de/,Lde/Startseite/Kulturpflanzen/Emmer).

[^ltz-emmer2019]: [Martina Reinsch — Emmer, Hinweise zum Pflanzenbau: Ökologischer Landbau, LTZ, September 2019](https://ltz.landwirtschaft-bw.de/site/pbs-bw-mlr-root/get/documents_E-1276802920/MLR.LEL/PB5Documents/ltz_ka/Service/Schriftenreihen/Hinweise%20zum%20Pflanzenbau/%C3%96kolandbau/HinweisePflanzenbau_Emmer_DL/Pflanzenbau%20Emmer.pdf).

[^uvm-emmer2022]: [Heather Darby and Sophia Wilcox Warren — 2022 Spring Emmer Variety Trial, UVM Extension, April 2023](https://www.uvm.edu/d10-files/documents/2024-08/2022_Spring_Emmer_Variety_Trial.pdf).

[^sfu-emmer-processing]: [Simon Fraser University Department of Archaeology — Non-Mechanised Emmer Processing in Highland Ethiopia](https://www.sfu.ca/archaeology/research/research/etap/emmer.html).

[^aau-emmer-thesis]: [Kassahun Tesfaye — Morphological and Biochemical Diversity of Emmer Wheat in Ethiopia, Addis Ababa University thesis; date unresolved](https://etd.aau.edu.et/items/435cf21b-f714-480e-80c3-60326456cb2e).
