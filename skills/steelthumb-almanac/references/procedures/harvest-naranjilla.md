---
type: Procedure
title: Harvest and dry-clean naranjilla
description: Ecuadorian market-stage picking and initial handling; direct-use maturity and storage remain
  separate decisions.
status: draft
sources:
- id: iniap-naranjilla
  title: INIAP — Manual del cultivo ecológico de la naranjilla, Manual Técnico 77, first edition 2010;
    chapter 8 by Beatriz Brito, Priscila López, Pablo Viteri, Juan León and Jorge Revelo
  resource: https://repositorio.iniap.gob.ec/bitstream/41000/2778/1/iniapscmt77c8.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: gloves
    kind: recommendation
    statement: INIAP recommends harvesting naranjilla manually with gloves.
    applicability:
      conditions: Ecuadorian INIAP 2010 manual, market harvest and initial handling of naranjilla; not
        a universal direct-eating or storage protocol.
    evidence:
    - source_id: iniap-naranjilla
      relation: supports
      locator: Cosecha, printed p. 96 / PDF p. 14
  - id: stage
    kind: recommendation
    statement: INIAP specifies the pintón market stage as 75% yellow coloration.
    applicability:
      conditions: Ecuadorian INIAP 2010 manual, market harvest and initial handling of naranjilla; not
        a universal direct-eating or storage protocol.
    evidence:
    - source_id: iniap-naranjilla
      relation: supports
      locator: Cosecha, printed p. 96 / PDF p. 14, Photo 132
    quantity:
      property: yellow_surface_at_market_harvest
      unit: percent
      value: 75
      basis: Source visual maturity descriptor; not a measured internal ripeness threshold.
  - id: stalk
    kind: recommendation
    statement: INIAP recommends retaining the fruit stalk during harvest to reduce dehydration and entry
      of disease.
    applicability:
      conditions: Ecuadorian INIAP 2010 manual, market harvest and initial handling of naranjilla; not
        a universal direct-eating or storage protocol.
    evidence:
    - source_id: iniap-naranjilla
      relation: supports
      locator: Cosecha, printed p. 96 / PDF p. 14, Figure 6
  - id: dry-clean
    kind: recommendation
    statement: INIAP begins postharvest handling by removing surface hairs through careful dry cleaning
      without wounding the fruit.
    applicability:
      conditions: Ecuadorian INIAP 2010 manual, market harvest and initial handling of naranjilla; not
        a universal direct-eating or storage protocol.
    evidence:
    - source_id: iniap-naranjilla
      relation: supports
      locator: Poscosecha, printed p. 97 / PDF p. 15
  - id: trim
    kind: recommendation
    statement: INIAP specifies trimming the retained fruit stalk to a maximum length of 5 mm.
    applicability:
      conditions: Ecuadorian INIAP 2010 manual, market harvest and initial handling of naranjilla; not
        a universal direct-eating or storage protocol.
    evidence:
    - source_id: iniap-naranjilla
      relation: supports
      locator: Poscosecha, printed p. 97 / PDF p. 15
    quantity:
      property: retained_fruit_stalk_maximum_length
      unit: mm
      value: 5
      basis: Upper limit after postharvest trimming, not a planting or fruit-size setting.
  - id: shade
    kind: recommendation
    statement: INIAP describes carrying out this initial cleaning and trimming in a shaded place.
    applicability:
      conditions: Ecuadorian INIAP 2010 manual, market harvest and initial handling of naranjilla; not
        a universal direct-eating or storage protocol.
    evidence:
    - source_id: iniap-naranjilla
      relation: supports
      locator: Poscosecha, printed p. 97 / PDF p. 15
  relations:
  - predicate: applies_to
    target: /crops/naranjilla.md
---

# Harvest and dry-clean naranjilla

Use this task for an identified fruiting [naranjilla / lulo crop](../crops/naranjilla.md), where the Ecuadorian market-stage route fits the intended use. It ends with harvested, initially cleaned and sorted fruit, not a ready-to-eat or preserved product. Confirm planting-material identity and any applicable treatment-to-harvest restrictions before picking.

## Prepare and pick

Have gloves, clean snips and a clean receiving container ready. Using snips and the container is an editorial implementation of retaining the stalk and avoiding damage; the manual does not specify a snip model or container size.

<a id="gloves"></a>
INIAP recommends harvesting naranjilla manually with gloves.[^iniap-naranjilla]

<a id="stage"></a>
INIAP specifies the pintón market stage as 75% yellow coloration.[^iniap-naranjilla]

<a id="stalk"></a>
INIAP recommends retaining the fruit stalk during harvest to reduce dehydration and entry of disease.[^iniap-naranjilla]

Inspect fruit individually: flowers and fruit at different stages may be present together. For this route, select fruit matching the source's yellow-color stage, support each fruit and snip it free with its stalk attached. Do not pull the stalk out of the fruit. Set it down gently and keep visibly decayed or damaged fruit separate for assessment rather than treating small or poor-grade fruit as automatically fit for food.

## Clean and trim

<a id="dry-clean"></a>
INIAP begins postharvest handling by removing surface hairs through careful dry cleaning without wounding the fruit.[^iniap-naranjilla]

<a id="trim"></a>
INIAP specifies trimming the retained fruit stalk to a maximum length of 5 mm.[^iniap-naranjilla]

<a id="shade"></a>
INIAP describes carrying out this initial cleaning and trimming in a shaded place.[^iniap-naranjilla]

Move the fruit into shade. Gently remove its surface hairs while dry, checking that rubbing does not abrade or break the skin; stop if it does. Trim the retained stalk with the clean snips to the stated maximum and inspect the fruit again. Keep the picked lot identified by material, date and stage. Recording those observations is an editorial follow-up, not supplied field evidence.

## Check the outcome and limits

The task is complete when the selected fruit is detached with a short retained stalk, surface hairs have been removed without visible new wounds, and suspect fruit has been separated. If stalks tear out or rubbing injures the skin, change handling before proceeding with the rest; this is a handling check, not a disease diagnosis.

The [historical Colombian guide](../guides/lulo-historical-production-evidence.md#harvest) describes a partly yellow market stage; its source specifies about half-yellow fruit, whereas this INIAP route specifies three-quarters yellow. Do not average these stages or treat the shared word pintón as an identical setting. Neither establishes a universal immediate-eating cue for every selection.

Dry hair removal does not establish microbiological cleanliness or clearance of pesticide residues. Washing, direct-use preparation, refrigerated life, freezing and preservation need separately supported instructions. No shelf-life promise, commercial packing weight or chemical treatment is adopted. See the [INIAP source audit](../sources/naranjilla-iniap-research.md) for edition details and excluded storage/table claims.


[^iniap-naranjilla]: [INIAP — Manual del cultivo ecológico de la naranjilla, Manual Técnico 77, first edition 2010; chapter 8 by Beatriz Brito, Priscila López, Pablo Viteri, Juan León and Jorge Revelo](https://repositorio.iniap.gob.ec/bitstream/41000/2778/1/iniapscmt77c8.pdf).

For comparison with fully ripe greenhouse research, see [seasonal fruit-quality boundaries](../guides/naranjilla-greenhouse-pollination.md#quality-ripeness). That study does not change this market-picking stage or establish a storage guarantee.

The [inspected ripening/redox study](../sources/naranjilla-pollination-research.md) does not establish a home-storage deadline, a preservation method or the edibility of fallen fruit. Its experimental detachment stage is not a replacement for a practical food-handling procedure.
