---
type: Procedure
title: Harvest basil microgreens for immediate use
description: Leaf-stage readiness, clean cutting and consumer handling; extended storage remains unresolved.
status: draft
sources:
- id: usu_microgreens
  title: Grow Your Own Microgreens — Utah State University Extension
  resource: https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf
- id: rutgers_fs1283
  title: 'Ultra-Niche Crops Series: Basil Postharvest Handling and Food Safety — Rutgers Cooperative Extension
    (FS1283)'
  resource: https://extension.rutgers.edu/fs1283
- id: sdsu_microgreens
  title: Growing Microgreens at Home (SDSU)
  resource: https://extension.sdstate.edu/growing-microgreens-home
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/basil-microgreens.md
  claims:
  - id: harvest-at-first-true-leaf
    kind: recommendation
    statement: Use appearance of the first true leaves as a harvest cue.
    applicability:
      conditions: General USU microgreen guidance applied to basil; the source also permits earlier harvest.
        This route selects the visible first-leaf cue, not a fixed cultivar harvest day.
    evidence:
    - source_id: usu_microgreens
      relation: supports
      locator: Harvest, PDF p. 2
  - id: clean-cut
    kind: recommendation
    statement: Wash hands before harvesting and cut above the growing medium with clean scissors or a
      knife.
    applicability:
      conditions: General SDSU home-microgreen handling applied to basil; not a commercial sanitation
        protocol.
    evidence:
    - source_id: sdsu_microgreens
      relation: supports
      locator: Keeping it Safe; Harvest and Storage
  - id: chilling-safe-storage-54-55f
    kind: descriptive
    statement: Rutgers FS1283 gives 55 °F storage guidance for fresh-market basil; it does not establish
      a validated storage regime for basil microgreens.
    evidence:
    - source_id: rutgers_fs1283
      relation: supports
      locator: How often should basil be harvested?; At what temperature should basil be stored?
    applicability:
      conditions: 'Source-scope distinction: individual leaves, stems and whole plants in the Rutgers
        herb guidance, not an identified microgreen cultivar storage trial.'
---

# Harvest basil microgreens for immediate use

Use this task for [basil microgreens](../crops/basil-microgreens.md). Prepare clean cutting tools and a food container. Consult the [water and handling guide](../guides/microgreen-water-and-handling.md) before harvest.

<a id="mucilage-vs-pathogen-diagnostics"></a>
## Check the crop first

Use the [seedling-failure guide](../guides/microgreen-seedling-failure.md) for abnormal growth and the [suspect-crop response](../guides/microgreen-water-and-handling.md#mold-disposition) for suspected contamination. This task does not diagnose a pathogen from color or appearance. Stored blackening cannot by itself distinguish chilling injury from decay or justify warming suspect material for use.

<a id="harvest-at-first-true-leaf"></a>
1. **Check the leaf stage**: USU permits harvest when first true leaves appear or sooner; this route uses the visible first-true-leaf cue.[^usu_microgreens] Record sowing and harvest dates separately. A combined range from different cultivars and growing setups is not a readiness test.

<a id="clean-cut"></a>
2. **Cut above the medium**: Wash hands and use clean scissors or a knife.[^sdsu_microgreens] Keep the harvested portion separate from the growing medium and suspect material using the handling guide above.

3. **Prepare for use**: Follow the maintained [consumer-rinsing instruction](../guides/microgreen-water-and-handling.md#consumer-washing) and [raw-meat separation guidance](../guides/microgreen-water-and-handling.md#raw-meat-separation).

## Follow-up

Editorial record: seed identity/lot, leaf stage, harvest date, visible losses and handling history. Recheck the growing route if readiness is uneven; use the failure guide for persistent abnormalities. This task covers harvest for immediate use, not a validated holding period or commercial shipping plan.

<a id="chilling-safe-storage-54-55f"></a>
## Extended storage remains unresolved

Rutgers FS1283 gives 55 °F storage guidance for fresh-market basil leaves, stems and whole plants.[^rutgers_fs1283] It does not establish a microgreen-specific optimum or safe duration. The [primary-study scope](../sources/basil-microgreens-research.md#light-study-stage) also distinguishes detached older leaves from microgreen shoots. Obtain stage-, cultivar- and package-matched evidence with explicit quality and safety endpoints before adopting an extended storage regime.

[^usu_microgreens]: [USU, Grow Your Own Microgreens, Harvest, PDF p. 2](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf).
[^sdsu_microgreens]: [SDSU, Growing Microgreens at Home, Keeping it Safe and Harvest and Storage](https://extension.sdstate.edu/growing-microgreens-home).
[^rutgers_fs1283]: [Rutgers FS1283, Basil Postharvest Handling and Food Safety](https://extension.rutgers.edu/fs1283).
