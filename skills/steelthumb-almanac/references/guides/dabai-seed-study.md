---
type: Guide
title: Dabai seed-study material and timing
description: Interpreting seed identity, preparation and time origins before transferring
  experimental evidence.
status: draft
sources:
- id: masarip-dabai2020
  title: Aziela Masarip, Fui Ying Tsan and Darius El Pebrian (2020) — Germination
    of Canarium odontophyllum Seeds as Affected by Desiccation, Borneo Akademika 4(2):22–29
  resource: https://ir.uitm.edu.my/id/eprint/35341/1/35341.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: origin
    kind: descriptive
    statement: The study collected its fruit from a single tree in Serian, Sarawak.
    applicability:
      conditions: Masarip et al. 2020 experimental methods; not a validated home-nursery,
        food or storage procedure.
    evidence:
    - source_id: masarip-dabai2020
      relation: supports
      locator: §2.1 Fruit collection, pp. 23–24
  - id: material
    kind: descriptive
    statement: The experimental seed retained its endocarp; the true seed was not
      removed from that enclosure.
    applicability:
      conditions: Masarip et al. 2020 experimental methods; not a validated home-nursery,
        food or storage procedure.
    evidence:
    - source_id: masarip-dabai2020
      relation: supports
      locator: §2.2 Seed extraction, p. 24
  - id: soak
    kind: descriptive
    statement: Before extraction, the study soaked fruit in tap water for 3 days to
      soften the outer tissues.
    applicability:
      conditions: Masarip et al. 2020 experimental methods; not a validated home-nursery,
        food or storage procedure.
    evidence:
    - source_id: masarip-dabai2020
      relation: supports
      locator: §2.2 Seed extraction, p. 24
    quantity:
      property: experimental_fruit_soak_duration
      value: 3
      unit: day
      basis: Pre-extraction laboratory preparation; not seed storage duration or food
        preparation.
  - id: clock
    kind: descriptive
    statement: The abstract describes deterioration from four days after harvest,
      whereas the methods identify the four-day laboratory-held group as six days
      after harvest.
    applicability:
      conditions: Masarip et al. 2020 experimental methods; not a validated home-nursery,
        food or storage procedure.
    evidence:
    - source_id: masarip-dabai2020
      relation: supports
      locator: Abstract, p. 22; §2.2 Seed extraction, p. 24
---

# Dabai seed-study material and timing

Use this guide when evaluating seed evidence for [dabai](../crops/dabai.md). It clarifies what one experiment tested; it is not a sowing recipe or a storage recommendation.

## Identify the tested material

<a id="origin"></a>The study collected its fruit from a single tree in Serian, Sarawak.[^masarip-dabai2020] Do not treat this as a replicated comparison of regions or named cultivars.

<a id="material"></a>The experimental seed retained its endocarp; the true seed was not removed from that enclosure.[^masarip-dabai2020] Record what is actually present in a planting lot rather than using “seed” interchangeably for whole fruit, enclosed seed and exposed kernel. The study does not justify removing the protective enclosure in a home nursery.

<a id="soak"></a>Before extraction, the study soaked fruit in tap water for 3 days to soften the outer tissues.[^masarip-dabai2020] Keep this descriptive treatment separate from food handling. It does not establish a preferred nursery method, water-change schedule or acceptable microbial condition.

## Keep time origins explicit

<a id="clock"></a>The abstract describes deterioration from four days after harvest, whereas the methods identify the four-day laboratory-held group as six days after harvest.[^masarip-dabai2020] Retain both descriptions instead of silently harmonizing them. Record harvest, arrival, holding, extraction and sowing dates separately when comparing a local lot with an experiment. Seek clarification before using an elapsed-day value as a viability cutoff.

## Follow-up

Obtain an operational seed-sowing method with material preparation, depth, medium, drainage, moisture, temperature, emergence assessment and transplant readiness. The accessible abstract does not substitute for reviewing results tables and full methods before assigning a drying treatment or success rate. Neither apparent freshness nor a germination result is a food-quality test.

The [research record](../sources/dabai-research.md) identifies inspection limits. Existing [budding guidance](../procedures/patch-bud-dabai.md) is a separate propagation branch; seed evidence does not close its bud-break or aftercare gaps. No storage life, global germination guarantee or field outcome is supplied.

[^masarip-dabai2020]: [Aziela Masarip, Fui Ying Tsan and Darius El Pebrian (2020) — Germination of Canarium odontophyllum Seeds as Affected by Desiccation, Borneo Akademika 4(2):22–29](https://ir.uitm.edu.my/id/eprint/35341/1/35341.pdf).
