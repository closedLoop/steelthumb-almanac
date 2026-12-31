---
type: Procedure
title: Harvest blackcurrants
description: Pick ripe fruit while preserving cultivar differences in bunch maturity.
status: draft
sources:
- id: ontario-black
  title: OMAFRA 22-033 — Growing Currants and Gooseberries for Home Gardens
  resource: https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf
- id: rhs-black
  title: RHS — How to grow blackcurrants
  resource: https://www.rhs.org.uk/fruit/blackcurrants/grow-your-own
- id: martat-currants
  title: Martat — Herukoiden kasvatus
  resource: https://www.martat.fi/puutarha/hyotykasvit/puutarhamarjat/herukoiden-kasvatus/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: pick
    kind: recommendation
    statement: Ontario describes picking blackcurrants individually.
    applicability:
      conditions: Hand harvest; choose ripe fruit, not redcurrant cluster instructions.
    evidence:
    - source_id: ontario-black
      relation: supports
      locator: Harvesting, PDF page 4
  - id: ripeness
    kind: recommendation
    statement: RHS uses black fruit as the picking cue.
    applicability:
      conditions: Black-fruited selections; observe the actual cultivar’s ripening pattern.
    evidence:
    - source_id: rhs-black
      relation: supports
      locator: Harvesting
  - id: finland-pick
    kind: recommendation
    statement: Martat describes picking currants as whole clusters or stripping berries.
    applicability:
      conditions: Finnish household currant guidance applied to ordinary ground-grown blackcurrant bushes;
        not a cultivar trial or container protocol.
    evidence:
    - source_id: martat-currants
      relation: supports
      locator: Sadonkorjuu ja käyttö — opening sentence
  relations:
  - predicate: applies_to
    target: /crops/blackcurrant.md
---

# Harvest blackcurrants

Entry: correctly identified black-fruited cultivar with fruit ready to inspect; have a clean collection container. This procedure does not promise a crop in the planting year or a universal calendar harvest date.

<a id="pick"></a>
Ontario describes picking blackcurrants individually.[^ontario-black]

<a id="ripeness"></a>
RHS uses black fruit as the picking cue.[^rhs-black]

Editorial sequence: inspect fruit across the bush, select ripe berries and pick them into the container without crushing. Return for berries that are not yet ripe. Record cultivar and picking date separately from any storage or preservation attempt.

RHS describes whole-bunch cutting for named modern selections that ripen together, while Ontario's general direction is individual picking.[^rhs-black][^ontario-black] This is a scope distinction, not evidence that every Ben Sarek bunch ripens simultaneously. Use individual selection here unless the actual cultivar's uniform bunch readiness is established.

If fruit is missing, inspect whether it was never set, dropped immature or disappeared near ripeness before attributing the loss. Refer growth/bud problems to [care](care-for-blackcurrant.md). Container winter survival, freezing, jam-making, shelf life and nutritional claims remain separate research topics. [Crop](../crops/blackcurrant.md).


[^ontario-black]: [OMAFRA 22-033 — Growing Currants and Gooseberries for Home Gardens](https://files.ontario.ca/omafra-growing-currants-and-gooseberries-for-home-gardens-22-033-en-2023-03-23.pdf).
[^rhs-black]: [RHS — How to grow blackcurrants](https://www.rhs.org.uk/fruit/blackcurrants/grow-your-own).

## Finnish ground branch

Use the identified cultivar and readiness checks above. The Finnish article supplies a physical harvest choice but does not validate uniform ripening for a named selection.

<a id="finland-pick"></a>
Martat describes picking currants as whole clusters or stripping berries.[^martat-currants]

Editorial application: use the individual-ripe-fruit sequence above when maturity varies; select whole clusters only after confirming their fruit is ready. The black-colour cue comes from RHS, not a Finnish cultivar trial. This combination is an explicit adaptation, not an independently validated Finnish harvest protocol. Keep selection, handling and outcome records separate. No fixed picking date, mechanized setting, freezer duration or preserving recipe is inferred from the article.

[Source inspection](../sources/blackcurrant-finnish-home-pruning-research.md).

[^martat-currants]: [Martat — Herukoiden kasvatus](https://www.martat.fi/puutarha/hyotykasvit/puutarhamarjat/herukoiden-kasvatus/).
