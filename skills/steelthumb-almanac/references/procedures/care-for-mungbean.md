---
type: Procedure
title: Care for grain mungbean
description: Manage water and weeds, and investigate poor growth, leaf lesions and insect injury.
status: draft
sources:
- id: aciar-mungbean
  title: Martin, Montgomery, Yous and Rien — Mungbean production guide for Cambodian conditions, ACIAR
    MN214 (2020; released 2021)
  resource: https://www.aciar.gov.au/sites/default/files/2021-03/ART-MN214-2020-WEB.pdf
- id: tnau-mungbean
  title: TNAU — Greengram crop production (4 June 2013)
  resource: https://agritech.tnau.ac.in/agriculture/pulses_greengram.html
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: waterlogging
    kind: recommendation
    statement: Mungbean does not tolerate waterlogging; raised beds or hills improve drainage where it
      is expected.
    applicability:
      conditions: ACIAR Cambodian field production; rice-residue and soil-water context, not containers
        or sprouts.
    evidence:
    - source_id: aciar-mungbean
      relation: supports
      locator: p. 11, Waterlogging
  - id: nodules
    kind: recommendation
    statement: Check nodulation about 30 days after sowing, looking for active pink nodules.
    applicability:
      conditions: ACIAR Cambodian field production; rice-residue and soil-water context, not containers
        or sprouts.
    evidence:
    - source_id: aciar-mungbean
      relation: supports
      locator: p. 10, Rhizobial inoculants
    quantity:
      property: nodulation_check_time
      unit: day
      value: 30
      basis: Days after sowing; no minimum nodule count provided.
  - id: water-stage
    kind: recommendation
    statement: TNAU identifies flowering and pod formation as critical irrigation stages and advises avoiding
      standing water.
    applicability:
      conditions: TNAU Tamil Nadu field guidance dated 2013; not a universal calendar or current product
        label.
    evidence:
    - source_id: tnau-mungbean
      relation: supports
      locator: 6. Water management
  - id: weeding
    kind: recommendation
    statement: Without herbicide, TNAU calls for hand weeding at 15 and 30 days after sowing.
    applicability:
      conditions: TNAU Tamil Nadu field guidance dated 2013; not a universal calendar or current product
        label.
    evidence:
    - source_id: tnau-mungbean
      relation: supports
      locator: 8. Weed management
    quantity:
      property: hand_weeding_events
      unit: day
      min: 15
      max: 30
      basis: Two specified events after sowing, not a continuous daily interval.
  - id: bean-fly
    kind: descriptive
    statement: Bean-fly injury can include wilting seedlings and thickened stems cracked lengthwise just
      above the soil.
    applicability:
      conditions: ACIAR Cambodian mungbean field guidance; scouting clues require local confirmation,
        not a complete diagnosis.
    evidence:
    - source_id: aciar-mungbean
      relation: supports
      locator: p. 33, Bean fly
  - id: halo-blight
    kind: descriptive
    statement: Halo blight can show yellow halos around dark, water-soaked spots on young leaves; older
      leaves may lack halos.
    applicability:
      conditions: ACIAR Cambodian mungbean field guidance; scouting clues require local confirmation,
        not a complete diagnosis.
    evidence:
    - source_id: aciar-mungbean
      relation: supports
      locator: p. 30, Halo blight
  - id: bud-abortion
    kind: descriptive
    statement: Plants producing buds but no open flowers may have damaging sucking insects that cause
      bud abortion.
    applicability:
      conditions: ACIAR Cambodian mungbean field guidance; scouting clues require local confirmation,
        not a complete diagnosis.
    evidence:
    - source_id: aciar-mungbean
      relation: supports
      locator: p. 55, Integrated pest management
  - id: sampling
    kind: recommendation
    statement: Use a beat sheet between rows to identify and count insects; a sweep net better suits broadcast
      crops.
    applicability:
      conditions: Cambodian field monitoring; sampling area and local action threshold still need specification.
    evidence:
    - source_id: aciar-mungbean
      relation: supports
      locator: p. 55, Integrated pest management
  - id: beneficials
    kind: recommendation
    statement: Check both pests and beneficial insects before choosing an insect-control action.
    applicability:
      conditions: Cambodian field IPM; not a pesticide product or dose recommendation.
    evidence:
    - source_id: aciar-mungbean
      relation: supports
      locator: p. 32, Insect management tips; p. 55, Integrated pest management
  relations:
  - predicate: applies_to
    target: /crops/mungbean.md
---

# Care for grain mungbean

<a id="waterlogging"></a>
Mungbean does not tolerate waterlogging; raised beds or hills improve drainage where it is expected.[^aciar-mungbean]

<a id="nodules"></a>
Check nodulation about 30 days after sowing, looking for active pink nodules.[^aciar-mungbean]

<a id="water-stage"></a>
TNAU identifies flowering and pod formation as critical irrigation stages and advises avoiding standing water.[^tnau-mungbean]

<a id="weeding"></a>
Without herbicide, TNAU calls for hand weeding at 15 and 30 days after sowing.[^tnau-mungbean]

Retain the [sowing record](sow-mungbean.md). Check soil moisture before irrigation and record rainfall; a critical stage does not establish a universal dose. The Tamil Nadu interval schedule and Cambodian stage-based irrigation are not merged into a calendar.

For weak or yellow growth, distinguish saturated soil from a well-drained root zone and inspect nodulation on a sample plant. This investigation is an editorial use of the separate source clues, not proof of a single cause. Record nodule appearance, seed treatment and inoculant history; seek local soil/plant diagnosis before adding nutrients. Root decay or unexplained decline still requires local diagnosis. No complete fertilizer recipe is supplied.

## Inspect symptoms and insects

<a id="bean-fly"></a>
Bean-fly injury can include wilting seedlings and thickened stems cracked lengthwise just above the soil.[^aciar-mungbean]

<a id="halo-blight"></a>
Halo blight can show yellow halos around dark, water-soaked spots on young leaves; older leaves may lack halos.[^aciar-mungbean]

<a id="bud-abortion"></a>
Plants producing buds but no open flowers may have damaging sucking insects that cause bud abortion.[^aciar-mungbean]

<a id="sampling"></a>
Use a beat sheet between rows to identify and count insects; a sweep net better suits broadcast crops.[^aciar-mungbean]

<a id="beneficials"></a>
Check both pests and beneficial insects before choosing an insect-control action.[^aciar-mungbean]

Use these as comparison clues. For wilt, inspect the stem base as well as soil drainage; for leaf lesions, record whether young and older leaves differ. For failed flowering, inspect buds and insects rather than assuming nutrition is the cause. These task branches are editorial applications of the cited descriptions, not confirmed diagnoses.

Record growth stage, affected parts, distribution, photographs and insect counts using the same sampling effort at each visit. Seek local identification and a crop-stage-specific action threshold before treatment, then record new damage separately from old scars. A count without sampled area or effort cannot be compared reliably with a field threshold.

The manual's monitoring text shifts from flowering on page 55 to early budding on page 56 as the point for more frequent checks. That difference is retained in [source notes](../sources/mungbean-research.md); no single precise schedule is adopted here. No calendar spray, current pesticide label or complete pest-control program is established by these scouting steps.

Follow later growth and [pod development](harvest-mungbean.md). [Crop hub](../crops/mungbean.md).


[^aciar-mungbean]: [Martin, Montgomery, Yous and Rien — Mungbean production guide for Cambodian conditions, ACIAR MN214 (2020; released 2021)](https://www.aciar.gov.au/sites/default/files/2021-03/ART-MN214-2020-WEB.pdf).
[^tnau-mungbean]: [TNAU — Greengram crop production (4 June 2013)](https://agritech.tnau.ac.in/agriculture/pulses_greengram.html).
