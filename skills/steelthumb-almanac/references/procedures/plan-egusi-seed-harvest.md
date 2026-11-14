---
type: Procedure
title: Plan egusi fruit collection and seed processing
description: Maturity assessment and a partial collection plan, with food-processing decisions still open.
status: draft
sources:
- id: prota-egusi
  title: van der Vossen, Denton and El Tahir (2004) — Citrullus lanatus, PROTA
  resource: https://plantuse.plantnet.org/en/Citrullus_lanatus_(PROTA)
- id: benin-egusi
  title: Achigan-Dako, Fagbemissi, Avohou, Vodouhe, Coulibaly and Ahanchede (2008) — Importance and practices
    of Egusi crops in sociolinguistic areas in Benin
  resource: https://popups.uliege.be/1780-4507/index.php?id=3254
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: maturity
    kind: recommendation
    statement: Assess egusi fruit maturity from withering of its stalk and adjacent tendril.
    applicability:
      conditions: West African Citrullus seed-melon route in PROTA; older C. lanatus subsp. mucosospermus
        terminology. Not dessert watermelon or other egusi genera.
    evidence:
    - source_id: prota-egusi
      relation: supports
      locator: Harvesting, egusi paragraph
  - id: handling-observed
    kind: descriptive
    statement: The Benin survey describes fruit breakdown, seed extraction, washing, draining and sun
      drying as separate post-harvest operations.
    applicability:
      conditions: Observed/reported practices in the 2005 survey across egusi crops; not a validated household
        process.
    evidence:
    - source_id: benin-egusi
      relation: supports
      locator: Results 3.3, paragraph 24
  relations:
  - predicate: applies_to
    target: /crops/egusi-melon-seed.md
---

# Plan egusi fruit collection and seed processing

<a id="maturity"></a>
Assess egusi fruit maturity from withering of its stalk and adjacent tendril.[^prota-egusi]

<a id="handling-observed"></a>
The Benin survey describes fruit breakdown, seed extraction, washing, draining and sun drying as separate post-harvest operations.[^benin-egusi]

Before collection, identify who will perform seed extraction and drying, what food-handling method they will use, and how they will determine that the seed is ready for storage or cooking. A calendar duration in an ethnobotanical description does not supply a controlled fermentation process or a measured dry-seed endpoint.

Editorial collection adaptation: label candidate mature fruits, inspect the rest of the vine and fruit surface for premature damage, then use clean shears to detach confirmed mature fruit and lift it into a labeled container. This physical collection step is a proposed hand-scale method; it was not tested in the cited survey. Keep suspect damaged fruit distinguishable for assessment rather than assuming a dry stalk proves usable seed.

The sources describe breaking fruit and allowing pulp breakdown before washing out seed. This page does not turn that description into an executable fermentation recipe. Water quality, contamination control, separation/dehulling, final moisture, storage conditions and cooking parameters remain unresolved. Obtain a complete, locally applicable food-handling procedure before processing a household food batch. Old reused-chemical-container practices in the survey are not adopted.

Food seed and seed retained for future sowing have different handling goals. This collection does not provide an isolation distance, seed-storage guarantee, fermentation time or ready-to-eat claim. [Care checks](care-for-egusi-melon.md) · [Crop hub](../crops/egusi-melon-seed.md).


[^prota-egusi]: [van der Vossen, Denton and El Tahir (2004) — Citrullus lanatus, PROTA](https://plantuse.plantnet.org/en/Citrullus_lanatus_(PROTA)).
[^benin-egusi]: [Achigan-Dako, Fagbemissi, Avohou, Vodouhe, Coulibaly and Ahanchede (2008) — Importance and practices of Egusi crops in sociolinguistic areas in Benin](https://popups.uliege.be/1780-4507/index.php?id=3254).
