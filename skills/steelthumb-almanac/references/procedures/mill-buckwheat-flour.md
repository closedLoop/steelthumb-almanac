---
type: Procedure
title: Mill and sift common buckwheat for flour
description: A documented hand-mill flour method with equipment checks and a raw-flour cooking handoff.
status: draft
sources:
- id: bonsall-buckwheat
  title: Will Bonsall — Buckwheat; The Maine Organic Farmer & Gardener, Winter 2014–2015
  resource: https://www.mofga.org/resources/gardening/buckwheat-2/
- id: fda-raw-flour
  title: US Food and Drug Administration — Flour Is a Raw Food and Other Safety Facts
  resource: https://www.fda.gov/consumers/consumer-updates/flour-raw-food-and-other-safety-facts
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: mill
    kind: descriptive
    statement: Bonsall describes making common-buckwheat flour with a hand-cranked grain mill.
    applicability:
      conditions: Will Bonsall’s home flour method for common buckwheat, reported from Maine; adjustable
        hand-mill burrs, not intact-groat dehulling or Tartary buckwheat processing.
    evidence:
    - source_id: bonsall-buckwheat
      relation: supports
      locator: Grow the Right Variety; paragraph beginning That product can be made
  - id: adjust
    kind: descriptive
    statement: He slightly loosens the outer burr plate to grind kernels while leaving hull pieces relatively
      coarse.
    applicability:
      conditions: Will Bonsall’s home flour method for common buckwheat, reported from Maine; adjustable
        hand-mill burrs, not intact-groat dehulling or Tartary buckwheat processing.
    evidence:
    - source_id: bonsall-buckwheat
      relation: supports
      locator: Grow the Right Variety; paragraph beginning If I adjust
  - id: sift
    kind: descriptive
    statement: He sifts the milled material to remove most hull fragments.
    applicability:
      conditions: Will Bonsall’s home flour method for common buckwheat, reported from Maine; adjustable
        hand-mill burrs, not intact-groat dehulling or Tartary buckwheat processing.
    evidence:
    - source_id: bonsall-buckwheat
      relation: supports
      locator: Grow the Right Variety; paragraph beginning If I adjust
  - id: regrind
    kind: descriptive
    statement: For finer flour, he mills the sifted product again.
    applicability:
      conditions: Will Bonsall’s home flour method for common buckwheat, reported from Maine; adjustable
        hand-mill burrs, not intact-groat dehulling or Tartary buckwheat processing.
    evidence:
    - source_id: bonsall-buckwheat
      relation: supports
      locator: Grow the Right Variety; paragraph beginning If I adjust
  - id: small-batch
    kind: descriptive
    statement: Bonsall favors small batches because the flour retaining germ and bran is perishable.
    applicability:
      conditions: Will Bonsall’s home flour method for common buckwheat, reported from Maine; adjustable
        hand-mill burrs, not intact-groat dehulling or Tartary buckwheat processing.
    evidence:
    - source_id: bonsall-buckwheat
      relation: supports
      locator: Grow the Right Variety; paragraph beginning Because the germ and bran
  - id: raw
    kind: recommendation
    statement: FDA advises against eating or tasting uncooked flour, dough or batter.
    applicability:
      conditions: General raw-flour handling advice; no buckwheat-specific kill-step time or temperature
        established.
    evidence:
    - source_id: fda-raw-flour
      relation: supports
      locator: Opening advice; Flour Facts
  relations:
  - predicate: applies_to
    target: /crops/buckwheat.md
---

# Mill and sift common buckwheat for flour

This task follows [harvesting](harvest-buckwheat.md) and [drying common buckwheat](dry-buckwheat-grain.md). Start with identified, cleaned food-purpose grain, an adjustable grain mill suitable for it, a food sifter and clean collection vessels. Obtain the mill's operating and cleaning instructions before use. Grain rejected for deterioration is not made acceptable by this task.

The output is sifted flour for subsequent cooking, not intact groats or a ready-to-eat ingredient. The [processing guide](../guides/buckwheat-grain-and-regions.md#processing) explains that distinction. This method combines Bonsall's published experience with FDA's general flour-handling boundary; neither source tested the combined Almanac workflow.

## Check the equipment with a small portion

<a id="mill"></a>Bonsall describes making common-buckwheat flour with a hand-cranked grain mill.[^bonsall-buckwheat]

<a id="adjust"></a>He slightly loosens the outer burr plate to grind kernels while leaving hull pieces relatively coarse.[^bonsall-buckwheat]

Use the machine's permitted adjustment procedure. Editorial check: compare a small milled portion with the starting grain before processing the whole lot. Look separately at kernel fineness and hull-fragment size. The source supplies no burr-gap measurement, sifter mesh, throughput or extraction percentage. If the mill cannot produce the described separation, ask its maker about suitability rather than assigning an invented clearance.

## Separate and inspect

<a id="sift"></a>He sifts the milled material to remove most hull fragments.[^bonsall-buckwheat]

<a id="regrind"></a>For finer flour, he mills the sifted product again.[^bonsall-buckwheat]

Keep the sifted flour and retained coarse material separate. If coarse hull pieces pass through, compare the retained and passed fractions and review the sifter and mill setup. A different screen may change both flour recovery and hull carryover; the source does not establish a universal mesh. Record any adjustment and check the next portion before continuing. If acceptable separation cannot be achieved, arrange processing with a grain miller. This task promises neither complete hull removal nor a flour-yield ratio.

## Plan use and cleanup

<a id="small-batch"></a>Bonsall favors small batches because the flour retaining germ and bran is perishable.[^bonsall-buckwheat]

Label the grain lot and milling date. Match the quantity to an intended cooked recipe; storage packaging, conditions and keeping time still require a suitable food-storage source. Do not substitute the unground grain's moisture endpoint for a flour shelf-life guarantee.

<a id="raw"></a>FDA advises against eating or tasting uncooked flour, dough or batter.[^fda-raw-flour]

Check texture visually rather than tasting raw flour. Use an appropriate cooked preparation and its instructions; this page supplies no validated home flour heat-treatment shortcut or noodle recipe. Follow the mill's cleaning instructions after use and record the equipment, fraction handling and result if contributing a real report. No supplied garden or kitchen outcome is asserted.

[Crop hub](../crops/buckwheat.md) · [Inspected sources](../sources/buckwheat-research.md).

[^bonsall-buckwheat]: [Will Bonsall — Buckwheat; The Maine Organic Farmer & Gardener, Winter 2014–2015](https://www.mofga.org/resources/gardening/buckwheat-2/).

[^fda-raw-flour]: [US Food and Drug Administration — Flour Is a Raw Food and Other Safety Facts](https://www.fda.gov/consumers/consumer-updates/flour-raw-food-and-other-safety-facts).
