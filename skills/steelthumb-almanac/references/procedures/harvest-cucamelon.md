---
type: Procedure
title: Harvest cucamelon for fresh use
description: Small-fruit selection and cutting to avoid twisting the vine.
status: draft
sources:
- id: johnny-cucamelon
  title: Johnny’s Selected Seeds — Mexican Sour Gherkin, product 3174
  resource: https://www.johnnyseeds.com/vegetables/cucumbers/specialty-cucumbers/mexican-sour-gherkin-cucumber-seed-3174.html
- id: rhsplants-cucamelon
  title: RHS Plants — Cucamelon, SD30001129
  resource: https://www.rhsplants.co.uk/plants/_/cucamelon/classid.2000024345/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: size
    kind: recommendation
    statement: Johnny’s advises harvesting its Mexican Sour Gherkin promptly at about 1 inch long, before
      larger fruit becomes seedy.
    applicability:
      conditions: Product 3174 harvest guidance; do not treat it as a universal cultivar trial.
    evidence:
    - source_id: johnny-cucamelon
      relation: supports
      locator: Product description and NOTE
    quantity:
      property: harvest_length
      unit: in
      value: 1
      basis: Approximate product-specific length cue.
  - id: cut
    kind: recommendation
    statement: Cut cucamelon fruit off with a knife or snips rather than twisting it.
    applicability:
      conditions: Physical harvest action for cultivated cucamelon.
    evidence:
    - source_id: rhsplants-cucamelon
      relation: supports
      locator: How to care for Cucamelon
  relations:
  - predicate: applies_to
    target: /crops/cucamelon.md
---

# Harvest cucamelon for fresh use

Use known culinary [cucamelon](../crops/cucamelon.md), clean tools and a clean collection container. Keep the supplier identity with the harvest record.

<a id="size"></a>
Johnny’s advises harvesting its Mexican Sour Gherkin promptly at about 1 inch long, before larger fruit becomes seedy.[^johnny-cucamelon]

<a id="cut"></a>
Cut cucamelon fruit off with a knife or snips rather than twisting it.[^rhsplants-cucamelon]

Editorial sequence: support the selected fruit, cut its stalk and place it in the container. Inspect further fruit regularly; compare seediness and texture with the recorded size. The length cue comes from Johnny’s stock and the cut method from RHS Plants, a disclosed practical combination.

This task does not establish a canning recipe, fermentation method or refrigerated shelf life. Generic cucumber storage instructions on a product page are not automatically cucamelon evidence. [Care](sow-care-cucamelon.md) · [Source limits](../sources/cucamelon-research.md).


[^johnny-cucamelon]: [Johnny’s Selected Seeds — Mexican Sour Gherkin, product 3174](https://www.johnnyseeds.com/vegetables/cucumbers/specialty-cucumbers/mexican-sour-gherkin-cucumber-seed-3174.html).
[^rhsplants-cucamelon]: [RHS Plants — Cucamelon, SD30001129](https://www.rhsplants.co.uk/plants/_/cucamelon/classid.2000024345/).
