---
type: Guide
title: Naranjilla nutrition and yellowing decisions
description: Use soil and stage information before converting regional nutrient guidance into a treatment.
status: draft
sources:
- id: iniap-nutrition
  title: Franklin Valverde, Félix Bastidas and Jamil Cartagena — chapter 5, Nutrición, abonamiento y fertilización
    de la naranjilla; INIAP Manual Técnico 77, first edition 2010
  resource: https://repositorio.iniap.gob.ec/bitstreams/fdfc6fcb-7e28-4996-94d9-6b143adcec5c/download
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: testing
    kind: recommendation
    statement: INIAP bases an efficient nutrient plan for previously cultivated land on soil analysis
      and previous management.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Fertilización, printed p. 58 / PDF p. 18
  - id: table-scope
    kind: descriptive
    statement: The manual calls its first-year fertilizer table preliminary and derives it from 2008–2009
      work at Saloya and El Triunfo on juice naranjilla grafted onto S. hirtum.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Fertilización en el primer año, printed p. 59 / PDF p. 19
  - id: organic-credit
    kind: recommendation
    statement: INIAP says chemical fertilizer recommendations should be adjusted for nutrients supplied
      by organic amendments.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Época y forma de fertilización, printed p. 60 / PDF p. 20
  - id: leaf-stage
    kind: descriptive
    statement: The manual presents its preliminary leaf-analysis interpretation table for the beginning-of-harvest
      stage.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Análisis foliar, printed p. 61 / PDF p. 21, Cuadro 17
  - id: nitrogen-pattern
    kind: descriptive
    statement: The manual describes nitrogen deficiency as general yellowing that starts in mature lower
      leaves and extends toward younger leaves.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Síntomas visuales — Nitrógeno, printed p. 62 / PDF p. 22
  - id: magnesium-pattern
    kind: descriptive
    statement: The manual describes magnesium deficiency as yellowing between veins that generally appears
      first in mature leaves.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Magnesio, printed p. 63 / PDF p. 23
  - id: sulfur-pattern
    kind: descriptive
    statement: The manual describes sulfur deficiency as yellowing at growing points, contrasting it with
      its nitrogen pattern.
    applicability:
      conditions: INIAP 2010 Ecuadorian soil-grown naranjilla guidance; receiving laboratory and local
        interpretation must suit the site and sampling method.
    evidence:
    - source_id: iniap-nutrition
      relation: supports
      locator: Azufre, printed p. 63 / PDF p. 23
---

# Naranjilla nutrition and yellowing decisions

This guide supports [naranjilla / lulo](../crops/naranjilla.md) grown in field soil. It supplies an investigation path, not a universal fertilizer program. Complete the [soil-sampling task](../procedures/sample-naranjilla-soil.md) using a method accepted by the receiving laboratory.

## Interpret before calculating

<a id="testing"></a>
INIAP bases an efficient nutrient plan for previously cultivated land on soil analysis and previous management.[^iniap-nutrition]

<a id="table-scope"></a>
The manual calls its first-year fertilizer table preliminary and derives it from 2008–2009 work at Saloya and El Triunfo on juice naranjilla grafted onto S. hirtum.[^iniap-nutrition]

<a id="organic-credit"></a>
INIAP says chemical fertilizer recommendations should be adjusted for nutrients supplied by organic amendments.[^iniap-nutrition]

<a id="leaf-stage"></a>
The manual presents its preliminary leaf-analysis interpretation table for the beginning-of-harvest stage.[^iniap-nutrition]

Retain crop/rootstock identity, site history, soil test methods and units, crop stage and existing inputs. Obtain an interpretation that fits those records. The historical table separates soil-result classes, nutrient forms and an assumed planting density; a value per hectare cannot simply become grams of a commercial product per plant without those conversions and applicability decisions. In particular, do not equate phosphorus with P₂O₅, potassium with K₂O, or nutrient mass with fertilizer mass. This is a calculation boundary, not an alternative dose.

The chapter gives differing liming thresholds and rate formulations in different sections. Do not select or average them into a recommendation. A local laboratory's lime requirement and product information are needed before specifying an amendment. See the [source audit](../sources/naranjilla-nutrition-research.md) for the unresolved differences.

## Distinguish the observed yellowing pattern

<a id="nitrogen-pattern"></a>
The manual describes nitrogen deficiency as general yellowing that starts in mature lower leaves and extends toward younger leaves.[^iniap-nutrition]

<a id="magnesium-pattern"></a>
The manual describes magnesium deficiency as yellowing between veins that generally appears first in mature leaves.[^iniap-nutrition]

<a id="sulfur-pattern"></a>
The manual describes sulfur deficiency as yellowing at growing points, contrasting it with its nitrogen pattern.[^iniap-nutrition]

Use these source descriptions as comparison prompts, not visual proof of a deficiency. Record whether symptoms began on older or newer leaves, whether yellowing is general or between veins, and whether growth points, roots or the whole plant are declining. Photograph both affected and unaffected parts. Check recent watering, drainage, cultivation injury and changes in fertilizer or amendments before choosing a cause. These observations and comparison steps are editorial investigation guidance.

If soil results do not explain the pattern, seek locally appropriate plant/leaf analysis and diagnosis. Agree on leaf position and maturity, plant stage, sample handling and the interpretation standard before collecting tissue; the beginning-of-harvest table is not a nursery standard. Do not apply nitrogen merely because a leaf is yellow or magnesium merely because veins remain green. Mixed symptoms and unexpected rapid decline need broader investigation.

After a justified correction, record the input, date, conditions and subsequent new growth. No response interval, dose, assured recovery or retrospective diagnosis is established by this guide. The source itself labels other photographed disorders as probable nutrient problems needing further study.

## Still unfinished

A complete local nutrient schedule, nursery hygiene, transplant inputs, irrigation and pruning are not yet resolved. Food yield, tissue nutrient targets for every stage and hydro/aqua/aeroponic solution recipes remain outside this source's established scope. The [maintenance guide](naranjilla-maintenance-decisions.md) and [support procedure](../procedures/support-naranjilla.md) address separate tasks.


[^iniap-nutrition]: [Franklin Valverde, Félix Bastidas and Jamil Cartagena — chapter 5, Nutrición, abonamiento y fertilización de la naranjilla; INIAP Manual Técnico 77, first edition 2010](https://repositorio.iniap.gob.ec/bitstreams/fdfc6fcb-7e28-4996-94d9-6b143adcec5c/download).
