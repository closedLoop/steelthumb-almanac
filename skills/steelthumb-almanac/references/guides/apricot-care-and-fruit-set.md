---
type: Guide
title: Apricot care and fruit-set investigation
description: Separate root-zone care, flowering failure and regional pruning risk.
status: draft
sources:
- id: usu-apricot
  title: Michael Caron, Taun Beddes and Brent Black — Apricots in the Home Garden, USU, November 2015
  resource: https://extension.usu.edu/yardandgarden/research/apricots-in-the-home-garden
- id: rhs-apricot
  title: RHS Advice Team — How to grow apricots
  resource: https://www.rhs.org.uk/fruit/apricots/grow-your-own
- id: uc-eutypa
  title: UC IPM — Eutypa Dieback
  resource: https://ipm.ucanr.edu/home-and-landscape/eutypa-dieback/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: water
    kind: recommendation
    statement: During establishment, keep soil moist but not soggy.
    applicability:
      conditions: Newly planted ground trees in the Utah advisory; frequency depends on soil and weather.
    evidence:
    - source_id: usu-apricot
      relation: supports
      locator: Irrigation
  - id: feed
    kind: recommendation
    statement: Do not fertilize newly transplanted apricots during their first year.
    applicability:
      conditions: USU home-orchard route; preplant correction of documented deficiencies is a separate
        decision.
    evidence:
    - source_id: usu-apricot
      relation: supports
      locator: Fertilization
  - id: fruit-set
    kind: recommendation
    statement: After flowering without fruit, investigate frost exposure and poor pollination.
    applicability:
      conditions: UK garden apricot; possible causes, not diagnosis from fruit absence alone.
    evidence:
    - source_id: rhs-apricot
      relation: supports
      locator: Problem Solving — Lack of fruit
  - id: ripening
    kind: descriptive
    statement: Cool conditions and insufficient sun can prevent fruit from ripening well.
    applicability:
      conditions: UK growing conditions; distinguish existing unripe fruit from failure to set.
    evidence:
    - source_id: rhs-apricot
      relation: supports
      locator: Problem Solving — Failure to ripen
  - id: pruning
    kind: recommendation
    statement: For California Eutypa prevention, prune apricots in July–August inland and August near
      the coast.
    applicability:
      conditions: UC home-and-landscape regional disease guidance; not universal calendar months.
    evidence:
    - source_id: uc-eutypa
      relation: supports
      locator: Solutions
---

# Apricot care and fruit-set investigation

Use after [bare-root planting](../procedures/plant-bare-root-apricot.md), with cultivar/rootstock and local nursery advice recorded.

<a id="water"></a>
During establishment, keep soil moist but not soggy.[^usu-apricot]

<a id="feed"></a>
Do not fertilize newly transplanted apricots during their first year.[^usu-apricot]

Editorial watering record: compare soil moisture, drainage and recent rain/application history before adding water. Use measured root-zone conditions to choose delivery; the source's calendar examples are not a universal runtime. Weak growth needs investigation of roots, moisture, pests and nutrition before adding feed. Later fertilizer need and dose remain soil/site inputs.

<a id="fruit-set"></a>
After flowering without fruit, investigate frost exposure and poor pollination.[^rhs-apricot]

<a id="ripening"></a>
Cool conditions and insufficient sun can prevent fruit from ripening well.[^rhs-apricot]

Editorial triage: first record whether the tree flowered. If flowers formed but fruit did not, compare bloom dates with frost and pollinator activity, and verify cultivar compatibility. If fruit formed then disappeared, investigate loss separately. If fruit persists but stays unripe, record light exposure and seasonal conditions. Lack of flowers requires a separate age, chilling and pruning-history assessment. None of these observations alone establishes the cause.

The [hand-pollination task](../procedures/hand-pollinate-apricot-uk.md) addresses pollen transfer when applicable; it cannot restore frost-killed flowers. Record subsequent fruit set and retained fruit rather than calling treatment effective immediately.

<a id="pruning"></a>
For California Eutypa prevention, prune apricots in July–August inland and August near the coast.[^uc-eutypa]

USU's winter pruning and RHS spring/summer pruning advice have different regional contexts. Obtain the applicable disease-aware schedule before cutting; this guide does not specify structural cuts. Gumming or branch wilt needs diagnosis rather than assuming Eutypa from one symptom. The [UK thinning task](../procedures/thin-apricot-fruit-uk.md) and [UK blossom-covering task](../procedures/protect-apricot-blossom-uk.md) now provide scoped actions. Other regional thinning, structural training and pest procedures remain open. [Source differences](../sources/apricot-research.md).


[^usu-apricot]: [Michael Caron, Taun Beddes and Brent Black — Apricots in the Home Garden, USU, November 2015](https://extension.usu.edu/yardandgarden/research/apricots-in-the-home-garden).
[^rhs-apricot]: [RHS Advice Team — How to grow apricots](https://www.rhs.org.uk/fruit/apricots/grow-your-own).
[^uc-eutypa]: [UC IPM — Eutypa Dieback](https://ipm.ucanr.edu/home-and-landscape/eutypa-dieback/).
