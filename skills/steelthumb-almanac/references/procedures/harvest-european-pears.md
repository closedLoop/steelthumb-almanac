---
type: Procedure
title: Harvest mature European pears
description: Select the correct maturity stage and remove accessible fruit without confusing picking with
  eating ripeness.
status: draft
sources:
- id: osu-pear-harvest
  title: Ashley Thompson, Kelsey Galimba and Eliott Gloeb — Picking and storing apples and pears; OSU
    FS147
  resource: https://extension.oregonstate.edu/catalog/fs-147-picking-storing-apples-pears
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: stage
    kind: recommendation
    statement: Pick European summer and winter pears when mature but not yet ripe.
    applicability:
      conditions: Identified European pears; exclude Asian types and named exceptions.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Picking apples and pears — Pears
  - id: color
    kind: descriptive
    statement: Bosc and Starkrimson do not supply the green-to-yellow harvest color cue described for
      Bartlett.
    applicability:
      conditions: Named cultivar comparison, not all pear colors.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Pears — Color
  - id: pick
    kind: recommendation
    statement: Cradle the fruit and tilt it from hanging vertically toward horizontal; mature pears usually
      release.
    applicability:
      conditions: Accessible European pear hand harvest.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Pears — Ease of separation
  - id: bosc
    kind: descriptive
    statement: Bosc remains difficult to detach from its spur.
    applicability:
      conditions: Bosc pears; easy release is not a reliable compulsory cue.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Pears — Ease of separation
  - id: drop
    kind: recommendation
    statement: Do not use fruit drop as a key pear maturity indicator.
    applicability:
      conditions: European pear harvest decisions.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Pears — Fruit drop
  - id: neck
    kind: descriptive
    statement: At eating ripeness, the pear neck yields to gentle thumb pressure.
    applicability:
      conditions: European off-tree ripening; not the picking threshold.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: How do I know when a pear is ripe?
  relations:
  - predicate: applies_to
    target: ../crops/pear-european.md
---

# Harvest mature European pears

## Prerequisites

Use an identified [European pear](../crops/pear-european.md) and local cultivar maturity information. Confirm the [harvest-type exceptions](../guides/pear-material-and-harvest-type.md) first. Have a collection container and a cultivar-specific postharvest plan; cold conditioning is not identical for all pears. This task covers accessible hand harvest, not ladder operation or bulk storage design.

## Assess maturity

<a id="stage"></a>
Pick European summer and winter pears when mature but not yet ripe.[^osu-pear-harvest]

<a id="color"></a>
Bosc and Starkrimson do not supply the green-to-yellow harvest color cue described for Bartlett.[^osu-pear-harvest]

Editorial check: combine local cultivar timing with the applicable maturity observations, rather than relying on a calendar imported from another region. If identity or maturity remains uncertain, seek cultivar-specific advice before picking the entire tree.

## Pick

<a id="pick"></a>
Cradle the fruit and tilt it from hanging vertically toward horizontal; mature pears usually release.[^osu-pear-harvest]

<a id="bosc"></a>
Bosc remains difficult to detach from its spur.[^osu-pear-harvest]

<a id="drop"></a>
Do not use fruit drop as a key pear maturity indicator.[^osu-pear-harvest]

Support the fruit during the motion and inspect the picked sample for damage. The Bosc exception does not authorize pulling forcefully at the spur; obtain practical cultivar-specific help if fruit cannot be removed cleanly. Record picking date and observed release behavior.

## Postharvest handoff

<a id="neck"></a>
At eating ripeness, the pear neck yields to gentle thumb pressure.[^osu-pear-harvest]

Keep harvest maturity and eating ripeness as separate observations. Confirm the chosen cultivar's conditioning and storage requirements before bulk picking; this page supplies no universal cold duration or guarantee that room-temperature holding alone will work. If fruit remains hard or develops internal breakdown, retain the cultivar, harvest timing and temperature history for investigation. Damaged or decaying fruit is not declared edible by a softness test.

[Inspected sources](../sources/pear-research.md). Continue with [Bartlett, Comice or Anjou conditioning and ripening](ripen-european-pears.md) when applicable. Other cultivars, preservation and long-term storage remain separate research tasks.


[^osu-pear-harvest]: [Ashley Thompson, Kelsey Galimba and Eliott Gloeb — Picking and storing apples and pears; OSU FS147](https://extension.oregonstate.edu/catalog/fs-147-picking-storing-apples-pears).
