---
type: Procedure
title: Clean and boil ostrich fern fiddleheads
description: Full boiling preparation, distinct from freezing blanching and subsequent recipe cooking.
status: draft
sources:
- id: canada-fiddleheads
  title: Health Canada — Food safety tips for fiddleheads, page date 6 May 2015
  resource: https://www.canada.ca/en/health-canada/services/food-safety-fruits-vegetables/fiddlehead-safety-tips.html
- id: maine-fiddle4198
  title: UMaine Cooperative Extension — Facts on Fiddleheads, Bulletin 4198
  resource: https://extension.umaine.edu/publications/4198e/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: clean
    kind: recommendation
    statement: Remove the brown papery husk and wash in several changes of fresh cold water.
    applicability:
      conditions: Identified ostrich fern fiddleheads; UMaine boiling branch, with Health Canada cleaning
        and water-discard guidance.
    evidence:
    - source_id: canada-fiddleheads
      relation: supports
      locator: Cleaning
  - id: boil
    kind: recommendation
    statement: Use small, loosely packed batches, cover fiddleheads with water, return to a steady boil
      and boil for 15 minutes.
    applicability:
      conditions: Identified ostrich fern fiddleheads; UMaine boiling branch, with Health Canada cleaning
        and water-discard guidance.
    evidence:
    - source_id: maine-fiddle4198
      relation: supports
      locator: Cooking Fiddleheads — Boiling
    quantity:
      property: boiling_duration
      unit: min
      value: 15
      basis: Count after the water returns to a steady boil; not a pre-freezing blanch.
  - id: discard
    kind: recommendation
    statement: Discard cooking water, and complete this cooking before sautéing, frying, baking or adding
      fiddleheads to other dishes.
    applicability:
      conditions: Identified ostrich fern fiddleheads; UMaine boiling branch, with Health Canada cleaning
        and water-discard guidance.
    evidence:
    - source_id: canada-fiddleheads
      relation: supports
      locator: Cooking
  - id: blanch-boundary
    kind: recommendation
    statement: The short pre-freezing blanch does not replace full cooking before serving.
    applicability:
      conditions: Identified ostrich fern fiddleheads; UMaine boiling branch, with Health Canada cleaning
        and water-discard guidance.
    evidence:
    - source_id: canada-fiddleheads
      relation: supports
      locator: Freezing — Follow the complete cooking instructions above before serving
  relations:
  - predicate: applies_to
    target: /crops/fiddlehead-ostrich-fern.md
---

# Clean and boil ostrich fern fiddleheads

## Prerequisites

Use correctly identified [ostrich fern fiddleheads](../crops/fiddlehead-ostrich-fern.md), potable water, a suitable pot, strainer and timer. Keep the harvest refrigerated until preparation. This method is not an identification test for other ferns.

<a id="clean"></a>
Remove the brown papery husk and wash in several changes of fresh cold water.[^canada-fiddleheads]

<a id="boil"></a>
Use small, loosely packed batches, cover fiddleheads with water, return to a steady boil and boil for 15 minutes.[^maine-fiddle4198]

<a id="discard"></a>
Discard cooking water, and complete this cooking before sautéing, frying, baking or adding fiddleheads to other dishes.[^canada-fiddleheads]

<a id="blanch-boundary"></a>
The short pre-freezing blanch does not replace full cooking before serving.[^canada-fiddleheads]

Maintain the stated return-to-boil timing rather than starting the timer when cold material enters the pot. Do not substitute light sautéing, raw tasting or tenderness alone for this process. The source gives qualitative batch loading; no invented water ratio is supplied.

Serve after full cooking or continue with the intended recipe. Freezing, chilled storage and tested pickling require separately reviewed instructions; no pressure-canning process is supplied. If the cooking sequence was not completed, do not serve the batch as ready to eat. [Source inspection](../sources/ostrich-fern-research.md).


[^canada-fiddleheads]: [Health Canada — Food safety tips for fiddleheads, page date 6 May 2015](https://www.canada.ca/en/health-canada/services/food-safety-fruits-vegetables/fiddlehead-safety-tips.html).
[^maine-fiddle4198]: [UMaine Cooperative Extension — Facts on Fiddleheads, Bulletin 4198](https://extension.umaine.edu/publications/4198e/).
