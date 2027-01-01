---
type: Procedure
title: Plant and harvest couve using IAC field guidance
description: A São Paulo-oriented route starting with rooted transplants and retaining local soil and
  irrigation inputs.
status: draft
sources:
- id: iac-couve-2015
  title: 'Trani and colleagues, Instituto Agronômico — Couve de folha: do plantio à pós-colheita, Boletim
    Técnico IAC 214, 2015'
  resource: https://www.iac.sp.gov.br/media/publicacoes/iacbt214.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: spacing
    kind: recommendation
    statement: For single rows, use 80–100 cm between rows and 50–70 cm between plants.
    applicability:
      conditions: IAC 2015 Brazilian commercial couve-de-folha guidance, chiefly São Paulo; already-rooted,
        locally appropriate transplants in soil.
    evidence:
    - source_id: iac-couve-2015
      relation: supports
      locator: Printed page 9, section 4.1
    quantity:
      property: between_row_spacing
      unit: cm
      min: 80
      max: 100
      basis: Single-row commercial layout; within-row spacing 50–70 cm.
  - id: dry
    kind: descriptive
    statement: Water deficit can cause wilting and, with sun exposure, injury to leaves and shoots.
    applicability:
      conditions: IAC 2015 Brazilian commercial couve-de-folha guidance, chiefly São Paulo; already-rooted,
        locally appropriate transplants in soil.
    evidence:
    - source_id: iac-couve-2015
      relation: supports
      locator: Printed page 12, section 4.3
  - id: wet
    kind: descriptive
    statement: Excess moisture can cause root rot and favor disease.
    applicability:
      conditions: IAC 2015 Brazilian commercial couve-de-folha guidance, chiefly São Paulo; already-rooted,
        locally appropriate transplants in soil.
    evidence:
    - source_id: iac-couve-2015
      relation: supports
      locator: Printed page 12, section 4.3
  - id: first-harvest
    kind: descriptive
    statement: IAC places first leaf harvest two to three months after transplanting.
    applicability:
      conditions: IAC 2015 Brazilian commercial couve-de-folha guidance, chiefly São Paulo; already-rooted,
        locally appropriate transplants in soil.
    evidence:
    - source_id: iac-couve-2015
      relation: supports
      locator: Printed page 26, section 5
    quantity:
      property: time_to_first_harvest
      unit: month
      min: 2
      max: 3
      basis: After transplanting; not after sowing or cutting collection.
  - id: leaf-stage
    kind: recommendation
    statement: Select well-developed leaves meeting the intended market size; IAC gives 20–30 cm leaf
      length.
    applicability:
      conditions: IAC 2015 Brazilian commercial couve-de-folha guidance, chiefly São Paulo; already-rooted,
        locally appropriate transplants in soil.
    evidence:
    - source_id: iac-couve-2015
      relation: supports
      locator: Printed page 26, section 5
    quantity:
      property: harvest_leaf_length
      unit: cm
      min: 20
      max: 30
      basis: Market leaf-length guidance, not plant height.
  - id: pick
    kind: recommendation
    statement: Pull leaf stalks downward to detach them at their junction with the main stem.
    applicability:
      conditions: IAC 2015 Brazilian commercial couve-de-folha guidance, chiefly São Paulo; already-rooted,
        locally appropriate transplants in soil.
    evidence:
    - source_id: iac-couve-2015
      relation: supports
      locator: Printed page 27, section 5
  - id: repeat-harvest
    kind: descriptive
    statement: IAC describes picking developed market-size leaves from the same plant every 7–10 days.
    quantity:
      property: repeat_leaf_harvest_interval
      min: 7
      max: 10
      unit: day
      basis: Repeat picking on an established plant under IAC guidance; retain the separate market-size
        criterion, not a guarantee of readiness.
    applicability:
      conditions: IAC 2015 Brazilian commercial couve-de-folha guidance, chiefly São Paulo; already-rooted,
        locally appropriate transplants in soil.
    evidence:
    - source_id: iac-couve-2015
      relation: supports
      locator: Printed p. 26, section 5
  - id: axillary-shoots
    kind: recommendation
    statement: During harvest, remove the side shoots arising in leaf axils; IAC notes that these may
      be used to produce transplants.
    applicability:
      conditions: IAC 2015 Brazilian commercial couve-de-folha guidance, chiefly São Paulo; already-rooted,
        locally appropriate transplants in soil.
    evidence:
    - source_id: iac-couve-2015
      relation: supports
      locator: Printed p. 26, section 5
  relations:
  - predicate: applies_to
    target: /crops/collard.md
---

# Plant and harvest couve using IAC field guidance

## Before planting

Obtain labeled, healthy, rooted couve transplants suitable for the local season and site. Confirm acclimation and planting readiness with the nursery. Have a prepared soil bed, water and local soil-test/fertilizer directions. This route starts after rooting; it does not authorize planting an unrooted shoot or turn every hybrid into a cutting-propagated clone.

Use the [Brazilian guide](../guides/couve-brazil.md) to distinguish planting materials. For root-ball planting depth and watering-in, follow the maintained [Epagri transplant step](raise-couve-seedlings.md#plant). Combining that regional step with IAC layout and harvest is an editorial synthesis, not a tested package. Rooted shoots with a different root-ball configuration need nursery-specific depth guidance.

## Layout and observation

<a id="spacing"></a>
For single rows, use 80–100 cm between rows and 50–70 cm between plants.[^iac-couve-2015]

<a id="dry"></a>
Water deficit can cause wilting and, with sun exposure, injury to leaves and shoots.[^iac-couve-2015]

<a id="wet"></a>
Excess moisture can cause root rot and favor disease.[^iac-couve-2015]

Choose within the spacing range for the actual cultivar, site and harvest purpose; the double-row alternative is not combined with it. Fertilizer selection/dose and irrigation amount require local soil, product and weather inputs. This page supplies no universal daily volume or fertigation formula.

Editorial moisture check: compare dry soil with saturated soil and examine drainage before responding to wilt. Correct the identified irrigation issue under the local plan, then record whether leaf condition and new growth recover. Persistent collapse or lesions require plant-health diagnosis; a symptom is not proof of one cause. Do not keep watering wet soil merely because leaves are limp.

## Harvest established plants

<a id="first-harvest"></a>
IAC places first leaf harvest two to three months after transplanting.[^iac-couve-2015]

<a id="leaf-stage"></a>
Select well-developed leaves meeting the intended market size; IAC gives 20–30 cm leaf length.[^iac-couve-2015]

<a id="pick"></a>
Pull leaf stalks downward to detach them at their junction with the main stem.[^iac-couve-2015]

The calendar estimate is a planning aid, not a requirement to strip a poorly established plant. Observe leaf development and plant recovery between pickings; this procedure does not guarantee a fixed yield or growing-season length. The US [younger-leaf texture guidance](harvest-collards.md#readiness) has a different picking emphasis and is not silently substituted for this market-leaf target.

## Repeat picking and side shoots

<a id="repeat-harvest"></a>
IAC describes picking developed market-size leaves from the same plant every 7–10 days.[^iac-couve-2015]

<a id="axillary-shoots"></a>
During harvest, remove the side shoots arising in leaf axils; IAC notes that these may be used to produce transplants.[^iac-couve-2015]

Treat the interval as source-specific planning guidance alongside actual leaf development. Record each picking separately; do not strip an underdeveloped plant merely to meet the calendar. The source does not specify a minimum retained leaf count or a maximum number of leaves per picking.

The leaf-stalk removal action above is not a demonstrated method for detaching propagation shoots. Obtain a practical shoot-removal and rooting method before collecting planting material. The [IAC nursery reference](../guides/couve-brazil.md#shoot-container) and [Rio Branco experimental nursery](../guides/couve-acre-shoot-nursery.md) retain different methods and unresolved inputs.

Editorial follow-up: if repeated picking leaves little new harvestable growth, compare the retained canopy, recent harvest record and water/root condition before increasing picking or fertilizer. Seek local assessment of stalled or damaged plants and record subsequent recovery; this is an investigation sequence, not proof that one cause or remedy has been identified.

Record cultivar, transplant date, irrigation changes, harvest stage and recovery. Market washing, sanitation, packaging and cold-chain operation need separate guidance; no storage process is created here.

[Crop hub](../crops/collard.md) · [Brazilian context](../guides/couve-brazil.md) · [Sources](../sources/collard-research.md).


[^iac-couve-2015]: [Trani and colleagues, Instituto Agronômico — Couve de folha: do plantio à pós-colheita, Boletim Técnico IAC 214, 2015](https://www.iac.sp.gov.br/media/publicacoes/iacbt214.pdf).
