---
type: Procedure
title: Harvest mungbean grain
description: Repeated picking for uneven maturity, followed by seed recovery and cleaning.
status: draft
sources:
- id: afcm-mungbean
  title: Oplinger, Hardman, Kaminski, Combs and Doll — Mungbean, Alternative Field Crops Manual (May 1990;
    webpage updated November 1997)
  resource: https://www.hort.purdue.edu/newcrop/afcm/mungbean.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pods
    kind: descriptive
    statement: Mature mungbean pods may range from yellowish-brown to black, depending on variety.
    applicability:
      conditions: Historical Wisconsin/Minnesota field guidance; local cultivar and season suitability
        require confirmation.
    evidence:
    - source_id: afcm-mungbean
      relation: supports
      locator: III. Growth habits
  - id: pick
    kind: recommendation
    statement: Pick mature pods in successive passes as they ripen.
    applicability:
      conditions: Manual grain harvest of cultivars with uneven pod maturity.
    evidence:
    - source_id: afcm-mungbean
      relation: supports
      locator: V.I Harvesting, handpicking paragraph
  - id: clean
    kind: recommendation
    statement: Remove leaves, stems, immature pods and other debris before storage.
    applicability:
      conditions: Grain cleaning step; not a complete food-storage procedure.
    evidence:
    - source_id: afcm-mungbean
      relation: supports
      locator: V.J Drying and storage
  relations:
  - predicate: applies_to
    target: /crops/mungbean.md
---

# Harvest mungbean grain

Have a clean collection container and drying surface. Check cultivar maturity habit; [CO 9](../cultivars/mungbean-co-9.md) is described differently from indeterminate material.

<a id="pods"></a>
Mature mungbean pods may range from yellowish-brown to black, depending on variety.[^afcm-mungbean]

<a id="pick"></a>
Pick mature pods in successive passes as they ripen.[^afcm-mungbean]

<a id="clean"></a>
Remove leaves, stems, immature pods and other debris before storage.[^afcm-mungbean]

For a small hand-picked crop, dry collected pods and open them to recover seed; this manual shelling step is an editorial adaptation, not a calibrated drying protocol. Retain seed separately from rejected debris and inspect for damage. Neither pod colour alone nor a visually dry seed establishes storage moisture or food safety.

Machine-harvest maturity fractions are not substituted for the hand-picking decision. Home drying conditions, a mungbean-calibrated moisture method, pest-resistant packaging, storage duration and cooking remain unfinished. Historical fumigation and chemical desiccation directions are not household procedures. [Care](care-for-mungbean.md) · [Crop hub](../crops/mungbean.md).


[^afcm-mungbean]: [Oplinger, Hardman, Kaminski, Combs and Doll — Mungbean, Alternative Field Crops Manual (May 1990; webpage updated November 1997)](https://www.hort.purdue.edu/newcrop/afcm/mungbean.html).

Continue with [storage evidence and unresolved execution inputs](../guides/mungbean-storage-evidence.md).
