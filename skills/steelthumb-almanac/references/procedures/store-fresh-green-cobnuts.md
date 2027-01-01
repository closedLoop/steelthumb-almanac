---
type: Procedure
title: Refrigerate fresh green cobnuts
description: A fresh-product handling branch distinct from ripe-nut drying and long-term
  storage.
status: draft
sources:
- id: kca-storing
  title: Kentish Cobnuts Association — How should I store cobnuts?; undated
  resource: https://kentishcobnutsassociation.org.uk/storing-nuts/
- id: kca-faq
  title: Kentish Cobnuts Association — Frequently Asked Questions; undated
  resource: https://kentishcobnutsassociation.org.uk/faqs/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: cold
    kind: recommendation
    statement: Refrigerate fresh green cobnuts in a ventilated container.
    applicability:
      conditions: Fresh green cobnuts in the Kentish Cobnuts Association handling
        context; retain cultivar identity, not a universal dried-hazelnut protocol.
    evidence:
    - source_id: kca-storing
      relation: supports
      locator: Opening green-harvest paragraph
  - id: turn
    kind: recommendation
    statement: Turn or shake the fresh nuts daily.
    applicability:
      conditions: Fresh green cobnuts in the Kentish Cobnuts Association handling
        context; retain cultivar identity, not a universal dried-hazelnut protocol.
    evidence:
    - source_id: kca-storing
      relation: supports
      locator: Opening green-harvest paragraph
  - id: husks
    kind: recommendation
    statement: Remove loose husks; leave green, firmly attached husks in place.
    applicability:
      conditions: Fresh green cobnuts in the Kentish Cobnuts Association handling
        context; retain cultivar identity, not a universal dried-hazelnut protocol.
    evidence:
    - source_id: kca-faq
      relation: supports
      locator: How should I store cobnuts?
  - id: ripening
    kind: descriptive
    statement: Picked green cobnuts do not continue ripening.
    applicability:
      conditions: Fresh green cobnuts in the Kentish Cobnuts Association handling
        context; retain cultivar identity, not a universal dried-hazelnut protocol.
    evidence:
    - source_id: kca-storing
      relation: supports
      locator: Second paragraph, on-tree ripening distinction
  relations:
  - predicate: applies_to
    target: /crops/corylus-maxima.md
  - predicate: applies_to
    target: /crops/european-hazelnut.md
---

# Refrigerate fresh green cobnuts

Start with freshly picked, identified nut-purpose stock intended for fresh green use. Retain cultivar and harvest date. This handling branch can be reached from [Corylus maxima filbert](../crops/corylus-maxima.md) and [European hazelnut](../crops/european-hazelnut.md), but common names do not resolve the cultivar or justify transfer to every hazelnut species. Confirm that this fresh-product use fits the actual stock.

Have a clean ventilated container, refrigerator and date label ready. This task begins after collection; it does not establish the picking action, a local harvest calendar or maturity of an unidentified nut.

## Sort, pack and check

<a id="husks"></a>
Remove loose husks; leave green, firmly attached husks in place.[^kca-faq]

<a id="cold"></a>
Refrigerate fresh green cobnuts in a ventilated container.[^kca-storing]

<a id="turn"></a>
Turn or shake the fresh nuts daily.[^kca-storing]

Label the batch and record its condition. Editorial check: inspect for condensation, mould or unusual odor when turning. Withhold questionable nuts from food; check ventilation and refrigeration history and seek local handling advice. Moving a deteriorating batch to a drier container is not a validated salvage treatment. No sensory inspection proves microbial safety.

## Decide the intended endpoint

<a id="ripening"></a>
Picked green cobnuts do not continue ripening.[^kca-storing]

Use this as fresh-produce handling, not a way to manufacture a fully ripe dry-nut harvest. The procedure supplies no exact refrigerator setpoint, storage duration or pathogen-kill step. Obtain a tested local temperature/duration recommendation before planning extended storage or sale.

The [Oregon collection and drying task](collect-and-dry-hazelnuts.md) starts from a different harvest branch; its endpoint must not be silently substituted for fresh green nuts. [Source comparison and unresolved harvest inputs](../sources/fresh-cobnut-handling-research.md) explain the remaining work. Roasting, preservation and physical picking need separately supported tasks.


[^kca-storing]: [Kentish Cobnuts Association — How should I store cobnuts?; undated](https://kentishcobnutsassociation.org.uk/storing-nuts/).

[^kca-faq]: [Kentish Cobnuts Association — Frequently Asked Questions; undated](https://kentishcobnutsassociation.org.uk/faqs/).
