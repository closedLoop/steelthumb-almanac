---
type: Procedure
title: Wash and remove grit from whitened fonio
description: Separate floating debris and heavier grit before cooking already processed grain.
status: draft
sources:
- id: cruz-fonio2016
  title: Jean-François Cruz and Famoï Béavogui, with Djibril Dramé and Thierno Alimou Diallo — Fonio,
    an African cereal; CIRAD, 2016
  resource: https://www.feedipedia.org/sites/default/files/public/cruz_2016.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: sieve-limit
    kind: descriptive
    statement: Sieving can leave grit that is similar in size to fonio grains.
    applicability:
      conditions: Manual washing and degritting of already hulled and whitened fonio, as described in
        Cruz and Béavogui (2016); not paddy processing, disinfection or a quantified food-safety test.
    evidence:
    - source_id: cruz-fonio2016
      relation: supports
      locator: Printed p. 80, Washing and degritting before cooking, second paragraph
  - id: wash
    kind: recommendation
    statement: Agitate whitened grain in clean water to loosen adhering bran and dust.
    applicability:
      conditions: Manual washing and degritting of already hulled and whitened fonio, as described in
        Cruz and Béavogui (2016); not paddy processing, disinfection or a quantified food-safety test.
    evidence:
    - source_id: cruz-fonio2016
      relation: supports
      locator: Printed p. 80, washing paragraph
  - id: float
    kind: recommendation
    statement: Let grain settle, then pour off surface water carrying floating impurities; repeat washing
      as needed.
    applicability:
      conditions: Manual washing and degritting of already hulled and whitened fonio, as described in
        Cruz and Béavogui (2016); not paddy processing, disinfection or a quantified food-safety test.
    evidence:
    - source_id: cruz-fonio2016
      relation: supports
      locator: Printed p. 80, washing paragraph
  - id: transfer
    kind: recommendation
    statement: For grit separation, immerse washed grain in fresh clean water and slowly pour grain and
      water into a larger vessel.
    applicability:
      conditions: Manual washing and degritting of already hulled and whitened fonio, as described in
        Cruz and Béavogui (2016); not paddy processing, disinfection or a quantified food-safety test.
    evidence:
    - source_id: cruz-fonio2016
      relation: supports
      locator: Printed p. 80, degritting paragraph
  - id: retain-grit
    kind: recommendation
    statement: Leave the heavier sediment behind in the first vessel.
    applicability:
      conditions: Manual washing and degritting of already hulled and whitened fonio, as described in
        Cruz and Béavogui (2016); not paddy processing, disinfection or a quantified food-safety test.
    evidence:
    - source_id: cruz-fonio2016
      relation: supports
      locator: Printed p. 80, degritting paragraph
  - id: repeat
    kind: recommendation
    statement: Repeat separation until inspection finds no remaining grit among the grain.
    applicability:
      conditions: Manual washing and degritting of already hulled and whitened fonio, as described in
        Cruz and Béavogui (2016); not paddy processing, disinfection or a quantified food-safety test.
    evidence:
    - source_id: cruz-fonio2016
      relation: supports
      locator: Printed pp. 80–81, continuation of degritting paragraph
  - id: drain
    kind: recommendation
    statement: Use a fine sieve or cloth to separate washed grain from water before cooking.
    applicability:
      conditions: Manual washing and degritting of already hulled and whitened fonio, as described in
        Cruz and Béavogui (2016); not paddy processing, disinfection or a quantified food-safety test.
    evidence:
    - source_id: cruz-fonio2016
      relation: supports
      locator: Printed p. 81, first paragraph
  relations:
  - predicate: applies_to
    target: /crops/fonio.md
---

# Wash and remove grit from whitened fonio

Use this task for a known culinary [white-fonio](../crops/fonio.md) lot that has already been hulled and whitened. It addresses physical debris, not mold, chemicals or microbial contamination. It cannot turn treated planting seed or a suspect harvest into food. The [harvest and processing task](harvest-and-process-fonio.md) retains upstream drying, hulling and lot-assessment gaps.

Have clean food-contact vessels, including a larger receiving basin, clean water and a grain-retaining fine sieve or cloth. Replacing the source’s gourds with food-contact basins is an editorial home-scale adaptation. Ask an experienced processor to demonstrate the pour on a small portion before treating a whole lot; no vessel dimensions, flow rate or sieve mesh are specified here.

## Wash off light material

<a id="sieve-limit"></a>Sieving can leave grit that is similar in size to fonio grains.[^cruz-fonio2016]

<a id="wash"></a>Agitate whitened grain in clean water to loosen adhering bran and dust.[^cruz-fonio2016]

<a id="float"></a>Let grain settle, then pour off surface water carrying floating impurities; repeat washing as needed.[^cruz-fonio2016]

Keep discarded wash water separate from the receiving vessel used for cleaned grain. Observe which material leaves the vessel before repeating; pouring away grain during the washing stage is a process loss to investigate.

## Separate heavier grit

<a id="transfer"></a>For grit separation, immerse washed grain in fresh clean water and slowly pour grain and water into a larger vessel.[^cruz-fonio2016]

<a id="retain-grit"></a>Leave the heavier sediment behind in the first vessel.[^cruz-fonio2016]

<a id="repeat"></a>Repeat separation until inspection finds no remaining grit among the grain.[^cruz-fonio2016]

This is a different transfer from pouring off floating dirt: the grain now moves to the receiving vessel while heavy sediment stays behind. If sediment transfers too, stop and have the technique checked before continuing. Inspect the retained sediment and receiving grain, record losses and repeat observations. A fixed number of passes is not an acceptance test; the source makes operator skill central to separation. Visual absence of grit does not establish chemical or microbiological safety.

## Drain and hand off

<a id="drain"></a>Use a fine sieve or cloth to separate washed grain from water before cooking.[^cruz-fonio2016]

Proceed to the separate [steaming task](steam-fonio.md) for an accepted culinary lot. The source’s removal of surface water before cooking is not a dry-storage endpoint. This task supplies no wet-grain holding time, redrying method or safe shelf life. Resolve those separately if cooking is delayed or dry storage is intended.

[Source inspection and limits](../sources/fonio-cleaning-research.md). No observed household outcome or measured removal efficiency has been supplied.

[^cruz-fonio2016]: [Jean-François Cruz and Famoï Béavogui, with Djibril Dramé and Thierno Alimou Diallo — Fonio, an African cereal; CIRAD, 2016](https://www.feedipedia.org/sites/default/files/public/cruz_2016.pdf).
