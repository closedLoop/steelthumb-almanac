---
type: Procedure
title: Patch-bud dabai and inspect the union
description: Regional budding sequence through initial union inspection, with bud-break
  and nursery-aftercare gaps.
status: draft
sources:
- id: sarawak-dabai-propagation
  title: Pearlycia Brooke and Lau Cheng Yuon — Dabai Planting Material and Propagation
    Technique, Agriculture Research Centre, Semongok; publication date unspecified
  resource: https://doa.sarawak.gov.my/web/attachment/show/?docid=ZWpqR3I0aEkxOUQxem04c1lIQ1Rldz09OjrAZH0m8C5y5dIRW6fGIAqo
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: donor
    kind: recommendation
    statement: Select budwood from a healthy recommended clone or known superior tree.
    applicability:
      conditions: Brooke and Lau regional dabai patch-budding instructions; suitable
        identified stock and locally resolved nursery aftercare required.
    evidence:
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 3, Selection of budwoods from parent plant
  - id: branch
    kind: recommendation
    statement: The authors prefer mature-leaved branches 4–6 cm in diameter.
    applicability:
      conditions: Brooke and Lau regional dabai patch-budding instructions; suitable
        identified stock and locally resolved nursery aftercare required.
    evidence:
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 3, Selection of budwoods from parent plant
    quantity:
      property: budwood_branch_diameter
      min: 4
      max: 6
      unit: cm
      basis: Donor branch, not rootstock diameter.
  - id: hold
    kind: recommendation
    statement: Keep collected budwood cool and moist and use it promptly.
    applicability:
      conditions: Brooke and Lau regional dabai patch-budding instructions; suitable
        identified stock and locally resolved nursery aftercare required.
    evidence:
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 3, Selection of budwoods from parent plant
  - id: stock-cut
    kind: recommendation
    statement: Make two vertical rootstock cuts about 1 cm apart and 2.5 cm long,
      8–10 cm above soil; join their tops and peel back the bark.
    applicability:
      conditions: Brooke and Lau regional dabai patch-budding instructions; suitable
        identified stock and locally resolved nursery aftercare required.
    evidence:
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 4, Patch Budding Technique, step 1
    quantity:
      property: rootstock_cut_spacing
      value: 1
      unit: cm
      basis: Approximate distance between parallel cuts; length and height above soil
        remain separately stated in the claim.
  - id: patch
    kind: recommendation
    statement: Make matching cuts on the budwood and carefully peel off the patch
      containing the bud eye.
    applicability:
      conditions: Brooke and Lau regional dabai patch-budding instructions; suitable
        identified stock and locally resolved nursery aftercare required.
    evidence:
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 5, step 2
  - id: insert
    kind: recommendation
    statement: Remove the woody portion of the budpatch and insert the patch onto
      the prepared rootstock.
    applicability:
      conditions: Brooke and Lau regional dabai patch-budding instructions; suitable
        identified stock and locally resolved nursery aftercare required.
    evidence:
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 5, steps 3–4
  - id: tie
    kind: recommendation
    statement: Hold the bark in place and bind gently but firmly with a polythene
      strip.
    applicability:
      conditions: Brooke and Lau regional dabai patch-budding instructions; suitable
        identified stock and locally resolved nursery aftercare required.
    evidence:
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 6, step 5
  - id: check
    kind: recommendation
    statement: After 3 weeks, remove the strip and gently scrape the patch; green
      tissue is the guide’s indicator of bud take.
    applicability:
      conditions: Brooke and Lau regional dabai patch-budding instructions; suitable
        identified stock and locally resolved nursery aftercare required.
    evidence:
    - source_id: sarawak-dabai-propagation
      relation: supports
      locator: p. 6, step 6
    quantity:
      property: union_inspection_interval
      value: 3
      unit: week
      basis: Elapsed time after budding; not time to bud break or field readiness.
  relations:
  - predicate: applies_to
    target: /crops/dabai.md
---

# Patch-bud dabai and inspect the union

## Prepare

Use confirmed [dabai](../crops/dabai.md) and resolve [stock origin, fruiting donor and rootstock readiness](../guides/dabai-planting-material.md) first. Record donor and rootstock identity, date and nursery conditions. Have appropriate budding tools and polythene binding material. Obtain local instruction in tool hygiene and bark/patch handling, plus a plan for moisture, exposure and protection of the joined plant before beginning; the source does not specify those controls.

This is a partial nursery task ending at an initial union check. It does not complete bud-break management, hardening or field establishment. The handling prerequisites and observation record above are editorial safeguards, not trial findings.

## Select and prepare budwood

1. <a id="donor"></a>Select budwood from a healthy recommended clone or known superior tree.[^sarawak-dabai-propagation] Confirm the donor record; a clone label alone is not a supplied fruiting observation.
2. <a id="branch"></a>The authors prefer mature-leaved branches 4–6 cm in diameter.[^sarawak-dabai-propagation] Keep donor and rootstock measurements distinct.
3. <a id="hold"></a>Keep collected budwood cool and moist and use it promptly.[^sarawak-dabai-propagation] No storage duration or temperature setpoint is supplied.

## Join the patch

4. <a id="stock-cut"></a>Make two vertical rootstock cuts about 1 cm apart and 2.5 cm long, 8–10 cm above soil; join their tops and peel back the bark.[^sarawak-dabai-propagation] Keep the measurement origins distinct: cut spacing, cut length and height above soil.
5. <a id="patch"></a>Make matching cuts on the budwood and carefully peel off the patch containing the bud eye.[^sarawak-dabai-propagation] Stop for nursery assistance if the material does not separate cleanly; this text does not supply a corrective cutting technique.
6. <a id="insert"></a>Remove the woody portion of the budpatch and insert the patch onto the prepared rootstock.[^sarawak-dabai-propagation]
7. <a id="tie"></a>Hold the bark in place and bind gently but firmly with a polythene strip.[^sarawak-dabai-propagation]

## Inspect and follow up

8. <a id="check"></a>After 3 weeks, remove the strip and gently scrape the patch; green tissue is the guide’s indicator of bud take.[^sarawak-dabai-propagation] Record the observed condition and whether a new shoot has actually developed as separate observations. A positive union check is not proof of bud break, subsequent survival or a fruiting tree.

If the patch deteriorates, record its condition and seek nursery assessment; do not infer a specific disease or repeat treatment automatically. If it remains green without a new shoot, obtain a supported bud-break/aftercare method before pruning the rootstock. No rootstock-removal amount or timing is invented here. Record any deviation from this sequence and later outcome separately.

The [source record](../sources/dabai-research.md) identifies the inspected original and refresh-access limitations. No success percentage or home-garden validation is asserted.

[^sarawak-dabai-propagation]: [Pearlycia Brooke and Lau Cheng Yuon — Dabai Planting Material and Propagation Technique, Agriculture Research Centre, Semongok; publication date unspecified](https://doa.sarawak.gov.my/web/attachment/show/?docid=ZWpqR3I0aEkxOUQxem04c1lIQ1Rldz09OjrAZH0m8C5y5dIRW6fGIAqo).
