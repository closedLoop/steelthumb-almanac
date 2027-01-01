---
type: Procedure
title: Pick mature dried Australian bush tomato
description: Physical collection from authenticated Solanum centrale, excluding green
  fruit and leaving food processing separate.
status: draft
sources:
- id: rirdc-bushtomato
  title: RIRDC — Focus on Bush Tomato, publication 14/111
  resource: https://irp-cdn.multiscreensite.com/4c3353cf/files/uploaded/BushTomato.pdf
- id: baag-bushtomato
  title: Bulleen Art & Garden — Bush Tomato, page dated 23 July 2024 / 30 June 2025
  resource: https://baag.com.au/bush-tomato/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: identity-and-green-fruit
    kind: recommendation
    statement: RIRDC requires correct bush-tomato identification and says to avoid
      green fruits because they contain toxins.
    applicability:
      conditions: Authenticated Solanum centrale only; lookalikes and immature fruit
        excluded.
    evidence:
    - source_id: rirdc-bushtomato
      relation: supports
      locator: Page 2, Harvesting, opening paragraph
  - id: dried-readiness
    kind: descriptive
    statement: Bulleen describes Solanum centrale berries ready for harvest when dried
      to a raisin-like appearance.
    applicability:
      conditions: Physical harvest cue on identified stock, not a microbial safety
        or storage endpoint.
    evidence:
    - source_id: baag-bushtomato
      relation: supports
      locator: Harvesting, first paragraph
  - id: hand-picking
    kind: descriptive
    statement: RIRDC describes hand harvesting of bush tomato.
    applicability:
      conditions: Physical collection method; no current wild-collection permission
        implied.
    evidence:
    - source_id: rirdc-bushtomato
      relation: supports
      locator: Page 2, Harvesting, wild-harvest paragraph
---

# Pick mature dried Australian bush tomato

## Purpose and prerequisites

Collect mature dried fruit from documented cultivated *Solanum centrale*. Confirm plant identity through the supplier or qualified botanical assessment. Have an appropriate collection container and an agreed postharvest processing route. This task ends at collection, not consumption or shelf-stable storage.

<a id="identity-and-green-fruit"></a>RIRDC stresses correct identification and exclusion of green fruit because of toxins.[^rirdc-bushtomato] Do not use ripening colour or resemblance alone to identify an unknown plant.

<a id="dried-readiness"></a>Bulleen describes dried, raisin-like berries as the harvest stage for *S. centrale*.[^baag-bushtomato] This route selects that stage; it does not supply instructions for harvesting immature fruit and ripening it afterward.

<a id="hand-picking"></a>RIRDC describes hand collection.[^rirdc-bushtomato]

1. Check accessible fruit against the confirmed stock and maturity description. Leave green or uncertain fruit out of the food lot.
2. Pick mature dried fruit by hand into the container. Keep damaged or questionable fruit separate for assessment.
3. Record identity, date, maturity and condition. Revisit the planting for remaining fruit; seek grower advice if it fails to mature or drying conditions deteriorate.

Do not assume a raisin-like appearance proves a safe drying endpoint. Cleaning, grading, final drying, preparation and storage need their own supported method. No damaged-fruit salvage, wild-food identification or pesticide advice is supplied. [Crop hub](../crops/australian-bush-tomato.md) · [Source ledger](../sources/australian-bush-tomato-research.md).

[^rirdc-bushtomato]: [RIRDC — Focus on Bush Tomato, publication 14/111](https://irp-cdn.multiscreensite.com/4c3353cf/files/uploaded/BushTomato.pdf).
[^baag-bushtomato]: [Bulleen Art & Garden — Bush Tomato, page dated 23 July 2024 / 30 June 2025](https://baag.com.au/bush-tomato/).
