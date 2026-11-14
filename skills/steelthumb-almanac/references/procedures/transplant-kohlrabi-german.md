---
type: Procedure
title: Raise and transplant kohlrabi using German supplier guidance
description: Seedling establishment branch with explicit cultivar, temperature and calendar inputs.
status: draft
sources:
- id: bingenheimer-kohlrabi
  title: 'Franziska Körner, Bingenheimer Saatgut — Kohlrabi: Standard-Kultur im Gemüsegarten (15 June
    2021)'
  resource: https://blog.bingenheimersaatgut.de/kohlrabi-standard-kultur-im-gemuesegarten
- id: bzl-kohlrabi
  title: Bundesinformationszentrum Landwirtschaft — Kohlrabi selbst im Garten anbauen (updated 25 August
    2025)
  resource: https://www.landwirtschaft.de/garten/selbst-anbauen/gemuesesteckbriefe/kohlrabi
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pot-on
    kind: recommendation
    statement: At the cotyledon stage, prick seedlings out into nutrient-rich potting soil.
    applicability:
      conditions: Bingenheimer general German kohlrabi seedling guidance; application to Rasko is editorial.
    evidence:
    - source_id: bingenheimer-kohlrabi
      relation: supports
      locator: Aussaat, final bullet
  - id: harden
    kind: recommendation
    statement: Harden young plants before the early plantings of the year.
    applicability:
      conditions: Bingenheimer general German kohlrabi guidance; no quantified hardening duration provided.
    evidence:
    - source_id: bingenheimer-kohlrabi
      relation: supports
      locator: Pflanzung des Kohlrabis, first bullet
  - id: plant-depth
    kind: recommendation
    statement: Plant with the root origin only just covered by soil.
    applicability:
      conditions: German outdoor kohlrabi transplanting; not seed depth.
    evidence:
    - source_id: bingenheimer-kohlrabi
      relation: supports
      locator: Pflanzung des Kohlrabis, second bullet
  - id: bzl-cold-limit
    kind: descriptive
    statement: BZL warns that temperatures below 14°C, depending on cultivar, can cause premature flowering
      or poor stem formation.
    applicability:
      conditions: German general cultivar-dependent cultivation advice; stage and measurement position
        not precisely specified.
    evidence:
    - source_id: bzl-kohlrabi
      relation: supports
      locator: Anzucht und Pflanzung, first paragraph
    quantity:
      property: cold_warning_threshold
      unit: degC
      value: 14
      basis: Source threshold qualified by cultivar; not merged with supplier seedling minimum.
  relations:
  - predicate: applies_to
    target: /crops/kohlrabi.md
  - predicate: applies_to
    target: /cultivars/kohlrabi-rasko.md
---

# Raise and transplant kohlrabi using German supplier guidance

Use this branch for [kohlrabi](../crops/kohlrabi.md), with [Rasko product-page settings](../cultivars/kohlrabi-rasko.md) when that is the labeled seed. Have seed compost, a raising tray, individual pots, suitable light, water, a thermometer and a prepared bed. Choose a packet-supported local planting date before sowing. This procedure does not assign the UK direct-sowing calendar to German transplants.

1. Sow at the named selection’s [seed depth](../cultivars/kohlrabi-rasko.md#seed-depth) and [germination temperature](../cultivars/kohlrabi-rasko.md#germination). Editorial setup: keep the medium moist and record emergence; follow the actual medium label for watering and feeding rather than inventing a dose.
2. Use the potting and hardening actions below, then the named [outdoor layout](../cultivars/kohlrabi-rasko.md#field-spacing). Keep the [post-germination condition](../cultivars/kohlrabi-rasko.md#post-germination) distinct from germination.

<a id="pot-on"></a>
At the cotyledon stage, prick seedlings out into nutrient-rich potting soil.[^bingenheimer-kohlrabi]

<a id="harden"></a>
Harden young plants before the early plantings of the year.[^bingenheimer-kohlrabi]

<a id="plant-depth"></a>
Plant with the root origin only just covered by soil.[^bingenheimer-kohlrabi]

Use the [maintained moisture and care guidance](care-for-kohlrabi.md) after planting, a disclosed cross-source transfer. Record transplant condition and subsequent stem development. The source does not establish a complete stage-by-stage lighting, seedling feed or hardening schedule; obtain those inputs for the nursery system before controlled production.

## Temperature interpretation and failed swelling

<a id="bzl-cold-limit"></a>
BZL warns that temperatures below 14°C, depending on cultivar, can cause premature flowering or poor stem formation.[^bzl-kohlrabi]

The BZL warning and supplier seedling minimum address incompletely specified contexts. Neither cancels the other; do not average them or infer that every cultivar is safe at the supplier minimum. For early planting, confirm the packet’s cultivar-specific cold conditions and local forecast. The [UK direct-sowing threshold](sow-kohlrabi.md#cold) is another context, not a greenhouse thermostat setting.

Editorial investigation: for poor swelling, record planting depth, seedling temperature history, cultivar and any flowering stalk. Check these before attributing the failure to nutrition. No recovery of a damaged growing point is promised. Follow later development and use the [harvest action](harvest-kohlrabi.md#cut) only after the selected cultivar’s endpoint is established. Container setup and a complete greenhouse production cycle remain separate research tasks.


[^bingenheimer-kohlrabi]: [Franziska Körner, Bingenheimer Saatgut — Kohlrabi: Standard-Kultur im Gemüsegarten (15 June 2021)](https://blog.bingenheimersaatgut.de/kohlrabi-standard-kultur-im-gemuesegarten).
[^bzl-kohlrabi]: [Bundesinformationszentrum Landwirtschaft — Kohlrabi selbst im Garten anbauen (updated 25 August 2025)](https://www.landwirtschaft.de/garten/selbst-anbauen/gemuesesteckbriefe/kohlrabi).
