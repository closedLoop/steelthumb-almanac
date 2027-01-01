---
type: Procedure
title: Harvest cultivated rampion leaves and roots
description: Pre-flowering root selection and young-leaf collection, with conflicting French
  harvest advice retained.
status: draft
sources:
- id: aujardin-rampion
  title: Au Jardin — Raiponce légume, Campanula rapunculus; published 19 March 2020
  resource: https://www.aujardin.info/plantes/campanula-rapunculus.php
- id: aromantique-rampion
  title: Pépinière Arom’Antique — Campanule raiponce Bio; undated product page, Parnans, Drôme,
    France
  resource: https://www.plantearomatique.com/nos-plantes/83-155-campanule-raiponce-3.html
- id: jardiner-rampion
  title: 'Jardiner Malin — Campanule Raiponce : une fleur pour le jardin et le potager; webpage
    revision unspecified'
  resource: https://www.jardiner-malin.fr/fiche/raiponce-fleur.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: root-stage
    kind: descriptive
    statement: Au Jardin places root harvest before the flower stalk starts elongating.
    applicability:
      conditions: French garden guidance for cultivated Campanula rapunculus; no measured
        maturity diameter or quality trial.
    evidence:
    - source_id: aujardin-rampion
      relation: supports
      locator: Comment cultiver — Pour la culture en tant que légume, final paragraph
  - id: root-cycle
    kind: descriptive
    statement: Arom’Antique specifies roots from the first autumn or the following early spring,
      before flowering.
    applicability:
      conditions: French nursery guidance; calendar is not validated for Florida, Québec or
        other climates.
    evidence:
    - source_id: aromantique-rampion
      relation: supports
      locator: Cultiver la raiponce — Récolte, Racines
  - id: leaf-stage
    kind: descriptive
    statement: Arom’Antique advises picking young leaves as needed.
    applicability:
      conditions: No leaf number, repeat-picking interval or root-yield response established.
    evidence:
    - source_id: aromantique-rampion
      relation: supports
      locator: Cultiver la raiponce — Récolte, Feuilles
  - id: lifting
    kind: descriptive
    statement: Jardiner Malin describes gentle root lifting with a digging fork.
    applicability:
      conditions: Physical lifting advice; source calendar and self-seeding context differ
        from the selected pre-flowering route.
    evidence:
    - source_id: jardiner-rampion
      relation: supports
      locator: Récolte et conservation — Racines
  - id: timing-conflict
    kind: descriptive
    statement: Jardiner Malin places root harvest after the plant has had time to self-seed.
    applicability:
      conditions: Unresolved conflict with the pre-flowering accounts; not adopted as this
        task’s readiness cue.
    evidence:
    - source_id: jardiner-rampion
      relation: supports
      locator: Récolte et conservation — Racines
  relations:
  - predicate: applies_to
    target: /crops/rampion.md
---

# Harvest cultivated rampion leaves and roots

## Scope and preparation

Use identified cultivated [rampion](../crops/rampion.md), Campanula rapunculus, with its sowing date and stock label retained. This is a French-source pre-flowering root route, not a wild identification key or a transplant of French dates into another climate. Confirm local stage and intended root size with the seed producer before scheduling a large collection. The sources do not establish a minimum edible diameter or days to harvest.

Arrange a digging fork for roots, a clean collector, and a fresh-produce handling plan. The task ends at collection; it supplies no washing, storage or preservation endpoint. Decide which plants are for roots and which are being retained for flowers or seed; do not promise both purposes from the same harvested root.

## Choose the part and stage

<a id="root-stage"></a>Au Jardin places root harvest before the flower stalk starts elongating.[^aujardin-rampion]

<a id="root-cycle"></a>Arom’Antique specifies roots from the first autumn or the following early spring, before flowering.[^aromantique-rampion]

For this route, inspect the planting for a low leafy rosette versus an elongating flower stalk. This is an editorial stage check on already identified stock, not a diagnostic identification feature. Calendar and appearance alone do not establish root size. If stalk elongation has begun, set those plants aside from this route and seek producer guidance; this exclusion is not a claim that they become poisonous or that late roots cannot be used.

<a id="leaf-stage"></a>Arom’Antique advises picking young leaves as needed.[^aromantique-rampion]

For leaves, select young material from the identified planting and pick a small batch into the collector. The small-batch approach is editorial: no safe repeat-harvest fraction or combined leaf/root production schedule is established. Keep plants used for repeated leaf picking identifiable so their later root results are not confused with untouched plants.

## Lift roots and follow up

1. Select a small, locally assessed pre-flowering sample before harvesting the bed.
2. <a id="lifting"></a>Jardiner Malin describes gentle root lifting with a digging fork.[^jardiner-rampion] Editorial implementation: work beside the selected plant, loosen the surrounding soil with the fork, then ease the root free. The sources supply no fork offset or working depth; do not invent a fixed distance. If the root resists or breaks, stop and inspect soil resistance, tine contact and remaining root position before attempting the next plant.
3. Keep broken or visibly deteriorated material separate for assessment. This sorting does not establish food safety. Record date, plant stage, root dimensions and whether damage occurred during lifting, then transfer the collected material to the planned handling process.
4. Compare the next small sample after any locally advised technique change. If roots are too small for the intended use, ask the producer about the stock, sowing date and local season before expanding harvest. No cause or corrective fertilizer rate is established by small roots alone.

## Timing conflict and remaining work

<a id="timing-conflict"></a>Jardiner Malin places root harvest after the plant has had time to self-seed.[^jardiner-rampion]

The accounts therefore do not form one consistent lifecycle instruction. This task explicitly selects the earlier stage and borrows only the physical lifting method; that combination has not been trialed here. Ask the suppliers to distinguish first-year vegetable harvest from older self-seeding plants. The [source record](../sources/rampion-research.md#harvest-follow-up) preserves inspection scope and exclusions.

Local root-size criteria, the effect of repeated leaf removal, post-flowering quality and food handling remain unresolved. No container, greenhouse or soilless harvest performance, measured yield or real garden outcome is asserted.

[^aujardin-rampion]: [Au Jardin — Raiponce légume, Campanula rapunculus; published 19 March 2020](https://www.aujardin.info/plantes/campanula-rapunculus.php).

[^aromantique-rampion]: [Pépinière Arom’Antique — Campanule raiponce Bio; undated product page, Parnans, Drôme, France](https://www.plantearomatique.com/nos-plantes/83-155-campanule-raiponce-3.html).

[^jardiner-rampion]: [Jardiner Malin — Campanule Raiponce : une fleur pour le jardin et le potager; webpage revision unspecified](https://www.jardiner-malin.fr/fiche/raiponce-fleur.html).
