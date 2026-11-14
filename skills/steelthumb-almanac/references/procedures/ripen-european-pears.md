---
type: Procedure
title: Condition and ripen selected European pears
description: Separate Bartlett, Comice and Anjou conditioning from the warmer ripening stage.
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
  - id: sort
    kind: recommendation
    statement: Exclude bruised, insect-damaged or diseased fruit from storage.
    applicability:
      conditions: OSU home-orchard postharvest guidance for correctly identified, mature-picked European
        pears; selected cultivar branches only.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Storing apples and pears; PDF p.7
  - id: container
    kind: recommendation
    statement: Use clean ventilated boxes or unsealed/perforated plastic bags.
    applicability:
      conditions: OSU home-orchard postharvest guidance for correctly identified, mature-picked European
        pears; selected cultivar branches only.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Storing apples and pears; PDF p.7
  - id: bartlett
    kind: descriptive
    statement: Bartlett needs no cold-storage period before ripening in OSU’s table.
    applicability:
      conditions: OSU home-orchard postharvest guidance for correctly identified, mature-picked European
        pears; selected cultivar branches only. Bartlett only.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Table 2, Bartlett row; PDF p.6
  - id: comice
    kind: recommendation
    statement: Cold-condition Comice for at least four weeks before ripening.
    applicability:
      conditions: OSU home-orchard postharvest guidance for correctly identified, mature-picked European
        pears; selected cultivar branches only. Comice only.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Quality and ripening; PDF p.9
    quantity:
      property: minimum_cold_conditioning_duration
      unit: week
      value: 4
      basis: Minimum before ripening; not a maximum storage life.
  - id: anjou
    kind: recommendation
    statement: OSU lists two months of cold storage before ripening Green or Red Anjou.
    applicability:
      conditions: OSU home-orchard postharvest guidance for correctly identified, mature-picked European
        pears; selected cultivar branches only. Green or Red Anjou only.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Table 2, Green Anjou and Red Anjou rows; PDF p.6
    quantity:
      property: cold_conditioning_duration
      unit: month
      value: 2
      basis: Source calendar-month interval; not converted to fixed days.
  - id: cold
    kind: recommendation
    statement: OSU’s preferred cold-storage temperature is 30–32°F.
    applicability:
      conditions: OSU home-orchard postharvest guidance for correctly identified, mature-picked European
        pears; selected cultivar branches only.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Temperature; PDF p.7
    quantity:
      property: preferred_cold_storage_temperature
      unit: degF
      min: 30
      max: 32
      basis: Controlled cold storage; not room-temperature ripening.
  - id: warm
    kind: recommendation
    statement: For ripening, move pears to 60–70°F.
    applicability:
      conditions: OSU home-orchard postharvest guidance for correctly identified, mature-picked European
        pears; selected cultivar branches only.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Quality and ripening; PDF p.9
    quantity:
      property: ripening_temperature
      unit: degF
      min: 60
      max: 70
      basis: After required cultivar conditioning, or Bartlett without a required cold period.
  - id: duration
    kind: recommendation
    statement: OSU gives a ripening interval of three to ten days.
    applicability:
      conditions: OSU home-orchard postharvest guidance for correctly identified, mature-picked European
        pears; selected cultivar branches only.
    evidence:
    - source_id: osu-pear-harvest
      relation: supports
      locator: Quality and ripening; PDF p.9
    quantity:
      property: expected_ripening_duration
      unit: day
      min: 3
      max: 10
      basis: Indicative interval at stated ripening temperature; assess fruit rather than guarantee timing.
  relations:
  - predicate: applies_to
    target: ../crops/pear-european.md
---

# Condition and ripen selected European pears

## Prerequisites

Start with correctly identified Bartlett, Comice, Green Anjou or Red Anjou picked at the [mature but unripe stage](harvest-european-pears.md). Exclude Asian pears and the [Summercrisp exception](../guides/pear-material-and-harvest-type.md#summercrisp). Unknown cultivars need their own postharvest instructions.

Have clean containers, a thermometer and a controlled storage area capable of the chosen branch's temperatures. Verify equipment performance before committing the crop. If the cold target cannot be maintained, obtain guidance for the actual equipment; do not assume the same conditioning duration works at any household temperature.

## Sort and select the branch

<a id="sort"></a>
Exclude bruised, insect-damaged or diseased fruit from storage.[^osu-pear-harvest]

<a id="container"></a>
Use clean ventilated boxes or unsealed/perforated plastic bags.[^osu-pear-harvest]

<a id="bartlett"></a>
Bartlett needs no cold-storage period before ripening in OSU’s table.[^osu-pear-harvest]

<a id="comice"></a>
Cold-condition Comice for at least four weeks before ripening.[^osu-pear-harvest]

<a id="anjou"></a>
OSU lists two months of cold storage before ripening Green or Red Anjou.[^osu-pear-harvest]

Keep cultivar lots separate and label harvest date and start of conditioning. The Comice procedure follows the source prose's minimum; its table says one month. Do not add those periods together. Anjou months are retained as source calendar months rather than silently converted to days.

## Cold stage, where required

<a id="cold"></a>
OSU’s preferred cold-storage temperature is 30–32°F.[^osu-pear-harvest]

Editorial monitoring: record actual temperature, inspect for condensation, shriveling or decay, and separate deteriorating fruit from the sound lot. This procedure does not establish edibility of damaged fruit or validate frozen-fruit recovery. Cold-conditioning duration is not the fruit's maximum safe or quality storage life.

## Ripen and check

<a id="warm"></a>
For ripening, move pears to 60–70°F.[^osu-pear-harvest]

<a id="duration"></a>
OSU gives a ripening interval of three to ten days.[^osu-pear-harvest]

Check the [neck-softness cue](harvest-european-pears.md#neck) rather than declaring the batch ripe on a calendar date. Record the date each sampled fruit reaches eating ripeness. Fruit that remains hard beyond the expected interval needs review of cultivar identity, picking maturity and temperature history; extending warm holding indefinitely is not a demonstrated remedy. Internal breakdown or decay is a separate problem from failure to soften.

This is a ripening task, not a preservation recipe or long-term storage guarantee. Wash fruit as appropriate for its eventual preparation; no washing or canning method is supplied here. [Source inspection](../sources/pear-ripening-research.md) · [European pear hub](../crops/pear-european.md).


[^osu-pear-harvest]: [Ashley Thompson, Kelsey Galimba and Eliott Gloeb — Picking and storing apples and pears; OSU FS147](https://extension.oregonstate.edu/catalog/fs-147-picking-storing-apples-pears).
