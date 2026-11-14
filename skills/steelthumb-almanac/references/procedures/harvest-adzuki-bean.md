---
type: Procedure
title: Harvest adzuki grain by hand
description: Mature-pod picking, drying, threshing and sorting for a small crop.
status: draft
sources:
- id: mame-adzuki-home
  title: Japan Bean Association — あずきの栽培方法 ― 学校・家庭 (Adzuki for schools and homes)
  resource: https://www.mame.or.jp/saibai/azu_school.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pick
    kind: recommendation
    statement: Hand-pick brown, hard, dry pods progressively; spread picked pods to finish drying.
    applicability:
      conditions: Japan Bean Association Japanese home/school guidance; cultivar and local season must
        be selected.
    evidence:
    - source_id: mame-adzuki-home
      relation: supports
      locator: 収穫・乾燥, hand-harvest branch
  - id: thresh
    kind: recommendation
    statement: Beat dried pods over paper or a sheet to release the seeds, then sieve away pod and stem
      debris.
    applicability:
      conditions: Japan Bean Association Japanese home/school guidance; cultivar and local season must
        be selected.
    evidence:
    - source_id: mame-adzuki-home
      relation: supports
      locator: 収穫・乾燥; 選別
  - id: sort
    kind: recommendation
    statement: Remove insect-damaged and rotten or discoloured seeds after threshing.
    applicability:
      conditions: Japan Bean Association Japanese home/school guidance; cultivar and local season must
        be selected.
    evidence:
    - source_id: mame-adzuki-home
      relation: supports
      locator: 選別
  relations:
  - predicate: applies_to
    target: /crops/adzuki-bean.md
---

# Harvest adzuki grain by hand

Have a clean collection container, drying surface, sheet and sieve. Use the hand-picking branch below for a small crop; commercial whole-crop thresholds are a different method.

<a id="pick"></a>
Hand-pick brown, hard, dry pods progressively; spread picked pods to finish drying.[^mame-adzuki-home]

<a id="thresh"></a>
Beat dried pods over paper or a sheet to release the seeds, then sieve away pod and stem debris.[^mame-adzuki-home]

<a id="sort"></a>
Remove insect-damaged and rotten or discoloured seeds after threshing.[^mame-adzuki-home]

Keep each harvest lot identifiable and check for visible damage as an editorial handling practice. The source's dry-pod cue is not a measured seed-moisture endpoint. Complete home storage still needs drying conditions, moisture measurement, packaging and duration; the page's general cool-storage advice does not establish those settings. Food preparation and sprouting are not covered by grain recovery. [Care](care-for-adzuki-bean.md) · [Crop hub](../crops/adzuki-bean.md).


[^mame-adzuki-home]: [Japan Bean Association — あずきの栽培方法 ― 学校・家庭 (Adzuki for schools and homes)](https://www.mame.or.jp/saibai/azu_school.html).
