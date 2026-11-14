---
type: Procedure
title: Care for egusi melon and investigate decline
description: Ground-vine care with explicit weather and fruit-condition observations.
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
  - id: weed-access
    kind: recommendation
    statement: Weed before vines form ground cover, then limit movement through the crop to avoid damage.
    applicability:
      conditions: West African Citrullus seed-melon route in PROTA; older C. lanatus subsp. mucosospermus
        terminology. Not dessert watermelon or other egusi genera.
    evidence:
    - source_id: prota-egusi
      relation: supports
      locator: Management, first paragraph
  - id: wetness
    kind: descriptive
    statement: Excessive rain and humidity can promote leaf and fruit rot in seed melons.
    applicability:
      conditions: West African Citrullus seed-melon route in PROTA; older C. lanatus subsp. mucosospermus
        terminology. Not dessert watermelon or other egusi genera.
    evidence:
    - source_id: prota-egusi
      relation: supports
      locator: Ecology
  - id: input-observation
    kind: descriptive
    statement: Surveyed Benin growers reported no direct fertilizer or pesticide use on egusi.
    applicability:
      conditions: Reported 2005 practices across egusi species; not a universal no-input recommendation
        or nutrient trial.
    evidence:
    - source_id: benin-egusi
      relation: supports
      locator: Results 3.2, paragraph 23; Discussion 4.2, paragraph 34
  relations:
  - predicate: applies_to
    target: /crops/egusi-melon-seed.md
---

# Care for egusi melon and investigate decline

<a id="weed-access"></a>
Weed before vines form ground cover, then limit movement through the crop to avoid damage.[^prota-egusi]

<a id="wetness"></a>
Excessive rain and humidity can promote leaf and fruit rot in seed melons.[^prota-egusi]

<a id="input-observation"></a>
Surveyed Benin growers reported no direct fertilizer or pesticide use on egusi.[^benin-egusi]

Editorial observation and response route:

1. Map missing seedlings separately from vines that established and later declined. Inspect seed placement and moisture in gaps; inspect roots, stem bases and leaves on established affected plants. Do not assign the same cause to both patterns.
2. Compare wet and better-drained sections after rain. Record standing water, leaf lesions, stem injuries and soft fruit areas, including whether decline affects one fruit or the whole vine. Moisture context is a clue, not identification of a pathogen.
3. Arrange access before vines spread. Remove weeds carefully while reachable, avoiding damage to stems. Obtain regional plant-health advice for spreading lesions, unexplained wilt or rotting fruit rather than borrowing the old reference's chemical recipes.
4. Obtain local water and nutrient recommendations from site conditions and soil assessment. The survey's no-input practice does not prove that an unfamiliar plot needs no nutrients.
5. Record any change and compare subsequent growth and newly affected fruit. Preserve images and dates for diagnosis; do not describe source inspection as a successful treatment.

For the [harvest assessment](plan-egusi-seed-harvest.md), separate a withered stalk on a maturing fruit from broad premature vine collapse or fruit damage. A complete disease differential, irrigation schedule and nutrient plan remain research tasks. [Planting](plant-egusi-melon.md) · [Crop hub](../crops/egusi-melon-seed.md).


[^prota-egusi]: [van der Vossen, Denton and El Tahir (2004) — Citrullus lanatus, PROTA](https://plantuse.plantnet.org/en/Citrullus_lanatus_(PROTA)).
[^benin-egusi]: [Achigan-Dako, Fagbemissi, Avohou, Vodouhe, Coulibaly and Ahanchede (2008) — Importance and practices of Egusi crops in sociolinguistic areas in Benin](https://popups.uliege.be/1780-4507/index.php?id=3254).
