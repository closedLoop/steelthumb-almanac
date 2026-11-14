---
type: Guide
title: 'Arugula microgreens: Brazilian subirrigation evidence'
description: Folha Larga tray fill, timing and substrate-dependent feeding evidence from Porto Alegre.
status: draft
sources:
- id: wieth-arugula-2021
  title: Wieth, Pinheiro and Duarte (2021), Commercial substrates and nutrient concentrations in the production
    of arugula microgreens
  resource: https://revistas.unal.edu.co/index.php/agrocol/article/download/87290/79731
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: material
    kind: descriptive
    statement: The Porto Alegre experiment used Sakata Folha Larga arugula seed.
    applicability:
      conditions: Folha Larga (Sakata) arugula microgreens; UFRGS Porto Alegre greenhouse experiment,
        sowing dated February 2018 in methods; not a universal home protocol.
    evidence:
    - source_id: wieth-arugula-2021
      relation: supports
      locator: Materials and methods, printed page 6
  - id: fill
    kind: descriptive
    statement: Seeds were placed on approximately 1 cm of prewetted substrate in base-perforated trays.
    applicability:
      conditions: Folha Larga (Sakata) arugula microgreens; UFRGS Porto Alegre greenhouse experiment,
        sowing dated February 2018 in methods; not a universal home protocol.
    evidence:
    - source_id: wieth-arugula-2021
      relation: supports
      locator: Materials and methods, printed page 6
    quantity:
      property: substrate_fill_depth
      unit: cm
      value: 1
      basis: Approximate layer; tray dimensions separately reported as 14 × 21 × 1.5 cm.
  - id: density
    kind: descriptive
    statement: The reported sowing density was 0.10 kg/m².
    applicability:
      conditions: Folha Larga (Sakata) arugula microgreens; UFRGS Porto Alegre greenhouse experiment,
        sowing dated February 2018 in methods; not a universal home protocol.
    evidence:
    - source_id: wieth-arugula-2021
      relation: supports
      locator: Materials and methods, printed page 6
    quantity:
      property: seed_mass_per_area
      unit: kg/m2
      value: 0.1
      basis: Seed mass per tray surface area; not mass per tray or an optimized density.
  - id: dark
    kind: descriptive
    statement: Trays remained paper-covered in darkness for the first three days after sowing, then were
      uncovered after germination.
    applicability:
      conditions: Folha Larga (Sakata) arugula microgreens; UFRGS Porto Alegre greenhouse experiment,
        sowing dated February 2018 in methods; not a universal home protocol.
    evidence:
    - source_id: wieth-arugula-2021
      relation: supports
      locator: Materials and methods, printed page 7
    quantity:
      property: initial_dark_period
      unit: day
      value: 3
      basis: Experimental handling; not a tested optimum blackout duration.
  - id: irrigation
    kind: descriptive
    statement: Subirrigation ran for 15 minutes per hour from 08:00 to 18:00, with two additional nighttime
      irrigations.
    applicability:
      conditions: Folha Larga (Sakata) arugula microgreens; UFRGS Porto Alegre greenhouse experiment,
        sowing dated February 2018 in methods; not a universal home protocol.
    evidence:
    - source_id: wieth-arugula-2021
      relation: supports
      locator: Materials and methods, printed pages 6–7
    quantity:
      property: daytime_irrigation_on_time
      unit: min/h
      value: 15
      basis: Reported daytime operation; nighttime start times and duration unresolved.
  - id: stage
    kind: descriptive
    statement: Harvest began when 80% of seedlings had early primary-leaf development with turgid cotyledons;
      scissors cut at substrate level.
    applicability:
      conditions: Folha Larga (Sakata) arugula microgreens; UFRGS Porto Alegre greenhouse experiment,
        sowing dated February 2018 in methods; not a universal home protocol.
    evidence:
    - source_id: wieth-arugula-2021
      relation: supports
      locator: Materials and methods, printed page 7
    quantity:
      property: harvest_stage_fraction
      unit: '%'
      value: 80
      basis: Fraction of seedlings at the stated leaf stage; not germination percentage.
  - id: interval
    kind: descriptive
    statement: Reported harvest occurred 8–11 days after sowing.
    applicability:
      conditions: Folha Larga (Sakata) arugula microgreens; UFRGS Porto Alegre greenhouse experiment,
        sowing dated February 2018 in methods; not a universal home protocol.
    evidence:
    - source_id: wieth-arugula-2021
      relation: supports
      locator: Materials and methods, printed page 7
    quantity:
      property: observed_harvest_interval
      unit: day
      min: 8
      max: 11
      basis: Across experimental treatments; not a guaranteed date for other conditions.
  - id: fertility-interaction
    kind: descriptive
    statement: The study found that substrate and nutrient-solution concentration interacted in their
      effects on shoot fresh and dry mass.
    applicability:
      conditions: Folha Larga (Sakata) arugula microgreens; UFRGS Porto Alegre greenhouse experiment,
        sowing dated February 2018 in methods; not a universal home protocol.
    evidence:
    - source_id: wieth-arugula-2021
      relation: supports
      locator: Results and discussion, printed page 7; Table 2, page 8
  - id: s3-comparison
    kind: descriptive
    statement: For S10 Beifiur organic substrate, fresh mass at half-strength solution differed from full-strength,
      but water-only did not differ significantly from either.
    applicability:
      conditions: Folha Larga (Sakata) arugula microgreens; UFRGS Porto Alegre greenhouse experiment,
        sowing dated February 2018 in methods; not a universal home protocol.
    evidence:
    - source_id: wieth-arugula-2021
      relation: supports
      locator: Table 2, printed page 8, S3 fresh-mass row and uppercase-letter key
---

# Arugula microgreens: Brazilian subirrigation evidence

Use this guide to compare a regional experimental system with the [supplier substrate route](../procedures/grow-arugula-microgreens.md) and [Milan floating experiment](arugula-microgreens-floating-evidence.md). These are separate designs, not interchangeable steps. The crop hub is [arugula microgreens](../crops/arugula-microgreens.md).

## Trial conditions and observations

<a id="material"></a>
The Porto Alegre experiment used Sakata Folha Larga arugula seed.[^wieth-arugula-2021]

<a id="fill"></a>
Seeds were placed on approximately 1 cm of prewetted substrate in base-perforated trays.[^wieth-arugula-2021]

<a id="density"></a>
The reported sowing density was 0.10 kg/m².[^wieth-arugula-2021]

<a id="dark"></a>
Trays remained paper-covered in darkness for the first three days after sowing, then were uncovered after germination.[^wieth-arugula-2021]

<a id="irrigation"></a>
Subirrigation ran for 15 minutes per hour from 08:00 to 18:00, with two additional nighttime irrigations.[^wieth-arugula-2021]

<a id="stage"></a>
Harvest began when 80% of seedlings had early primary-leaf development with turgid cotyledons; scissors cut at substrate level.[^wieth-arugula-2021]

<a id="interval"></a>
Reported harvest occurred 8–11 days after sowing.[^wieth-arugula-2021]

<a id="fertility-interaction"></a>
The study found that substrate and nutrient-solution concentration interacted in their effects on shoot fresh and dry mass.[^wieth-arugula-2021]

<a id="s3-comparison"></a>
For S10 Beifiur organic substrate, fresh mass at half-strength solution differed from full-strength, but water-only did not differ significantly from either.[^wieth-arugula-2021]

## What the experiment changes

There is now a measured substrate-layer example for a named arugula cultivar. It does not establish that the same depth works in a hand-watered tray using another medium. Tray height and fill depth remain distinct. The irrigation schedule depends on this closed subirrigation arrangement; it is not a household misting interval.

The nutrient comparison supports checking the medium before deciding whether to add fertilizer. It does not establish a universal percentage of a commercial fertilizer label. The experiment’s nutrient formulation differs from the Milan study’s Hoagland solution; “half strength” has no shared meaning between the two recipes. The statistical result above is not proof that water-only and fertilizer treatments are equivalent.

## Before adapting this system

Retain cultivar, exact medium and pretreatment, source water, complete nutrient formulation and solution-management records. Resolve reservoir volume, working irrigation depth, renewal/top-up rules and nighttime timing. The paper’s named substrates were laboratory-autoclaved; substituting untreated household media changes the experiment. This guide does not provide an autoclave procedure or imply that its treatment establishes food safety.

For weak establishment, first distinguish seeds failing to emerge from seedlings failing to anchor. Inspect seed distribution, medium contact and moisture; do not assume fertilizer deficiency from low yield alone. This is an editorial investigation sequence, not a tested rescue. Follow the [shared microgreen handling guide](microgreen-water-and-handling.md) for contamination concerns. Record the next crop’s emergence, losses, harvest leaf stage and fresh mass after a documented change.

Complete home replication remains partial. Artificial-light settings, year-round performance, aquaponics and aeroponics were not tested here. See [source discrepancies and unresolved inputs](../sources/arugula-brazil-research.md) before adopting numbers from the study.


[^wieth-arugula-2021]: [Wieth, Pinheiro and Duarte (2021), Commercial substrates and nutrient concentrations in the production of arugula microgreens](https://revistas.unal.edu.co/index.php/agrocol/article/download/87290/79731).
