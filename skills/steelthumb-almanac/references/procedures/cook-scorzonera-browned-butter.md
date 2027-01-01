---
type: Procedure
title: Cook scorzonera with browned butter, egg and parsley
description: An attributed Swedish recipe using root tenderness and sensory butter-browning cues.
status: draft
sources:
- id: barany-scorzonera
  title: Sigrid Bárány — Svartrot med brynt smör, hackat ägg och persilja; Köket/Nyhetsmorgon, undated
  resource: https://www.koket.se/nyhetsmorgon/sigrid-barany/svartrot-med-brynt-smor--hackat-agg-och-persilja
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: ingredients
    kind: recommendation
    statement: Use 500 g scorzonera, 2 eggs, 2 msk chopped fresh parsley and 50 g butter.
    applicability:
      conditions: Bárány recipe; cultivated roots.
    evidence:
    - source_id: barany-scorzonera
      relation: supports
      locator: Ingredients
  - id: prepare
    kind: recommendation
    statement: Hard-boil and cool the eggs; peel roots, cut into roughly 10 cm lengths and hold in cold
      water.
    applicability:
      conditions: Bárány recipe; cultivated roots.
    evidence:
    - source_id: barany-scorzonera
      relation: supports
      locator: Method steps 1–2
  - id: boil
    kind: recommendation
    statement: Boil roots in lightly salted water for about 10 minutes or until soft, then drain.
    applicability:
      conditions: Bárány recipe; cultivated roots.
    evidence:
    - source_id: barany-scorzonera
      relation: supports
      locator: Method step 3
  - id: butter
    kind: recommendation
    statement: Brown butter in a saucepan until foaming subsides and it smells caramel-like.
    applicability:
      conditions: Bárány recipe; cultivated roots.
    evidence:
    - source_id: barany-scorzonera
      relation: supports
      locator: Method, brown-butter step
  - id: finish
    kind: recommendation
    statement: Mix chopped eggs with parsley, place over the roots, spoon on browned butter and serve
      immediately.
    applicability:
      conditions: Bárány recipe; cultivated roots.
    evidence:
    - source_id: barany-scorzonera
      relation: supports
      locator: Method, assembly steps
  relations:
  - predicate: applies_to
    target: /crops/scorzonera.md
---

# Cook scorzonera with browned butter, egg and parsley

This task follows Sigrid Bárány's recipe published by Köket for Nyhetsmorgon. Start with identified, food-quality cultivated [scorzonera](../crops/scorzonera.md), cleaned of garden soil. It is a named contemporary recipe, not evidence that every Swedish household or region prepares the crop this way.

Have a peeler, knife, bowl, saucepan for roots, a separate pan for butter, a strainer and serving dish. Use your established hard-boiled-egg method; the source names that prerequisite without supplying a timed egg-cooking protocol. Its `msk` measure is retained as a Swedish recipe tablespoon; no chopped-parsley mass conversion is inferred. Salt is called for in the method without a measured dose.

## Prepare and cook

<a id="ingredients"></a>
Use 500 g scorzonera, 2 eggs, 2 msk chopped fresh parsley and 50 g butter.[^barany-scorzonera]

<a id="prepare"></a>
Hard-boil and cool the eggs; peel roots, cut into roughly 10 cm lengths and hold in cold water.[^barany-scorzonera]

<a id="boil"></a>
Boil roots in lightly salted water for about 10 minutes or until soft, then drain.[^barany-scorzonera]

<a id="butter"></a>
Brown butter in a saucepan until foaming subsides and it smells caramel-like.[^barany-scorzonera]

<a id="finish"></a>
Mix chopped eggs with parsley, place over the roots, spoon on browned butter and serve immediately.[^barany-scorzonera]

Editorial implementation: choose enough water and a pan that accommodate the root pieces. Check a representative piece with a fork; if still firm, continue cooking and recheck rather than assuming the approximate time is sufficient for every root thickness. Drain before assembly. Arrange the components so the dish can be served when finished.

The butter instructions give sensory cues, not a measured burner setting or universal browning duration. Follow the pan's progress rather than assigning the root-boiling time to the butter. Record actual root size, cooking result and any deviations when adapting the recipe. A household outcome has not been supplied.

This task ends at serving. Storage, reheating, substitutions, commercial holding and shelf life are not established. Keep it separate from the [white-salsify purée](cook-salsify-puree.md), which is another recipe for another crop.

[Source inspection](../sources/scorzonera-cooking-research.md).

[^barany-scorzonera]: [Sigrid Bárány — Svartrot med brynt smör, hackat ägg och persilja](https://www.koket.se/nyhetsmorgon/sigrid-barany/svartrot-med-brynt-smor--hackat-agg-och-persilja), Köket/Nyhetsmorgon; publication date unspecified.
