---
type: Procedure
title: Harvest large-cardamom spikes
description: Sikkim maturity preparation and capsule collection, before validated drying.
status: draft
sources:
- id: sikkim-harvest
  title: 'Sikkim Agriculture — Large cardamom: Harvesting'
  resource: https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=125
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: recommendation
    statement: Use browning seeds in the uppermost capsules as the Sikkim harvest-preparation cue.
    applicability:
      conditions: Large-cardamom spike, not green-cardamom picking.
    evidence:
    - source_id: sikkim-harvest
      relation: supports
      locator: Harvesting, opening sentence
  - id: tiller-preparation
    kind: recommendation
    statement: Cut bearing tillers 30–40 cm above ground, then leave them for 10–15 days before spike
      harvest.
    applicability:
      conditions: Selected regional maturation method; bearing tillers only.
    evidence:
    - source_id: sikkim-harvest
      relation: supports
      locator: Harvesting, second sentence
    quantity:
      property: bearing_tiller_cut_height
      unit: cm
      min: 30
      max: 40
      basis: Above ground; follow with the stated 10–15-day interval.
  - id: cut-spikes
    kind: recommendation
    statement: Cut the mature spikes with a harvesting knife and separate the capsules.
    applicability:
      conditions: Physical collection before curing.
    evidence:
    - source_id: sikkim-harvest
      relation: supports
      locator: Harvesting, Elaichichhuri and capsule-separation sentences
  relations:
  - predicate: applies_to
    target: /crops/large-cardamom.md
---

# Harvest large-cardamom spikes

Have a bearing, authenticated clump, clean collection vessels and a knife suitable for controlled cuts. Arrange an appropriate processing destination before collecting the crop. Apply the regional method only to the bearing tillers identified for harvest.

<a id="maturity"></a>
Use browning seeds in the uppermost capsules as the Sikkim harvest-preparation cue.[^sikkim-harvest]

<a id="tiller-preparation"></a>
Cut bearing tillers 30–40 cm above ground, then leave them for 10–15 days before spike harvest.[^sikkim-harvest]

<a id="cut-spikes"></a>
Cut the mature spikes with a harvesting knife and separate the capsules.[^sikkim-harvest]

Editorial task walk: inspect representative upper capsules, record the preparation date, mark bearing tillers and make the prescribed cuts. Recheck the spike after the stated interval, cut it clear of surrounding shoots, collect and separate capsules. Record quantity and condition; keep suspect diseased material out of propagation and seek diagnosis for repeated losses. The calendar in the [Sawney profile](../cultivars/sawney-large-cardamom.md#season) does not replace the seed-color observation.

This completes collection, not shelf-stable spice production. The source distinguishes smoke-contact traditional curing from indirect-heated equipment. Its processing summary lacks a complete measurement, hygiene, loading and storage protocol, so this page supplies no household drying recipe or shelf-life promise.[^sikkim-harvest]

[Field care](establish-large-cardamom-in-sikkim.md) · [Crop hub](../crops/large-cardamom.md) · [Source limitations](../sources/large-cardamom-research.md).


[^sikkim-harvest]: [Sikkim Agriculture — Large cardamom: Harvesting](https://agri.sikkim.gov.in/Department/AgriSubMenuDetails?ContID=28&SubContID=125).
