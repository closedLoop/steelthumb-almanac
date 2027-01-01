---
type: Procedure
title: Harvest Bambara groundnut pods
description: Mature-seed lifting with a separate immature-seed purpose and postharvest limits.
status: draft
sources:
- id: prota-bambara
  title: PROTA — Vigna subterranea, species account
  resource: https://prota.prota4u.org/protav8.asp?g=pe&p=Vigna+subterranea
- id: nrc-bambara
  title: National Research Council — Lost Crops of Africa II, Bambara Bean, 2006
  resource: https://www.nationalacademies.org/read/11763/chapter/4
- id: mpumalanga-bambara-2012
  title: Bambara Groundnut — Mpumalanga DARDLA, January 2012
  resource: https://dardlea.mpg.gov.za/documents/publications/tips/bambara_nuts.pdf
- id: daff-bambara-2016
  title: Bambara Groundnuts — Department of Agriculture, Forestry and Fisheries, 2016
  resource: https://www.nda.gov.za/phocadownloadpap/Brochures_and_Production_Guidelines/Bambara.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: mature
    kind: recommendation
    statement: For mature seed harvest, PROTA uses yellowing and falling leaves together with hard pods
      as cues.
    applicability:
      conditions: Mature seed purpose, not a stand-alone diagnosis of yellow foliage.
    evidence:
    - source_id: prota-bambara
      relation: supports
      locator: Harvesting
  - id: lift
    kind: recommendation
    statement: Lift Bambara plants by hand or with a hoe to collect mature pods.
    applicability:
      conditions: Soil-grown mature-seed harvest.
    evidence:
    - source_id: prota-bambara
      relation: supports
      locator: Harvesting
  - id: humid-delay
    kind: descriptive
    statement: The NRC warns that delayed harvest in warm, damp soil can allow seed rotting or germination.
    applicability:
      conditions: Humid harvest conditions; not a universal deadline.
    evidence:
    - source_id: nrc-bambara
      relation: supports
      locator: Printed p.62, Harvesting and handling
  - id: mpumalanga-delay
    kind: descriptive
    statement: Delayed harvest under moist, humid conditions can lead to pod rot.
    applicability:
      conditions: Mpumalanga regional guidance, 2012.
    evidence:
    - source_id: mpumalanga-bambara-2012
      relation: supports
      locator: PDF p. 2, Harvesting, final sentence
  - id: national-recover
    kind: recommendation
    statement: Handle plants gently and collect detached pods left in the soil.
    applicability:
      conditions: DAFF South Africa, 2016; soil-grown Bambara.
    evidence:
    - source_id: daff-bambara-2016
      relation: supports
      locator: Printed p. 8 / PDF p. 14, Harvesting methods
  relations:
  - predicate: applies_to
    target: /crops/bambara-groundnut.md
---

# Harvest Bambara groundnut pods

Choose the intended seed stage before harvesting. Prepare a clean collection surface and a suitable digging tool if plants do not lift readily. Sample actual pods before treating canopy yellowing as maturity; disease or stress may also cause decline.

<a id="mature"></a>
For mature seed harvest, PROTA uses yellowing and falling leaves together with hard pods as cues.[^prota-bambara]

<a id="lift"></a>
Lift Bambara plants by hand or with a hoe to collect mature pods.[^prota-bambara]

<a id="humid-delay"></a>
The NRC warns that delayed harvest in warm, damp soil can allow seed rotting or germination.[^nrc-bambara]


<a id="mpumalanga-delay"></a>
The Mpumalanga leaflet warns that delayed harvest in **moist, humid conditions can lead to pod rot**.[^mpumalanga-bambara-2012]

Use this as a reason to inspect actual mature pods and recent soil conditions, not as a fixed harvest deadline or proof that all discolored pods have the same cause. Follow the maturity and lifting checks above; the source does not validate a household salvage or storage treatment.


<a id="national-recover"></a>
Handle plants gently and collect detached pods left in the soil.[^daff-bambara-2016]

Check the disturbed area after lifting so attached-pod weight alone is not mistaken for total harvested material. Record damaged pods separately. No numerical recovery rate or storage acceptance test is inferred.

Editorial physical handling: loosen the soil around the selected plant, lift it and collect attached pods, then inspect the disturbed soil for detached pods. Keep damaged or deteriorated material separate while checking the rest of the harvest. Retain landrace and harvest-stage identity.

For immature seeds intended for cooked food, obtain a local tenderness/readiness criterion and picking method that match the dish. This collection does not supply a validated repeated-picking method that preserves the rest of the plant. The mature lifting task is destructive and is not presented as that method.

Clean recovered pods and plan appropriate postharvest handling. Final moisture measurement, drying schedule, pest control, sealed storage and a full preparation recipe remain unresolved. A dry-looking shell is not a calibrated storage acceptance test. No household food-safety process is inferred from a seed-bank storage method. [Food context and seed selection](../guides/bambara-groundnut-regional-selection.md) · [Care](care-for-bambara-groundnut.md) · [Crop](../crops/bambara-groundnut.md).


[^prota-bambara]: [PROTA — Vigna subterranea, species account](https://prota.prota4u.org/protav8.asp?g=pe&p=Vigna+subterranea).
[^nrc-bambara]: [National Research Council — Lost Crops of Africa II, Bambara Bean, 2006](https://www.nationalacademies.org/read/11763/chapter/4).

[^mpumalanga-bambara-2012]: [Bambara Groundnut — Mpumalanga DARDLA, January 2012](https://dardlea.mpg.gov.za/documents/publications/tips/bambara_nuts.pdf).

[^daff-bambara-2016]: [Bambara Groundnuts — Department of Agriculture, Forestry and Fisheries, 2016](https://www.nda.gov.za/phocadownloadpap/Brochures_and_Production_Guidelines/Bambara.pdf).
