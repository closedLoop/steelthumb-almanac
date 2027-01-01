---
type: Procedure
title: Care for Bambara groundnut and investigate poor pod formation
description: Pod-zone access, genotype-sensitive timing and preliminary symptom checks.
status: draft
sources:
- id: prota-bambara
  title: PROTA — Vigna subterranea, species account
  resource: https://prota.prota4u.org/protav8.asp?g=pe&p=Vigna+subterranea
- id: mpumalanga-bambara-2012
  title: Bambara Groundnut — Mpumalanga DARDLA, January 2012
  resource: https://dardlea.mpg.gov.za/documents/publications/tips/bambara_nuts.pdf
- id: daff-bambara-2016
  title: Bambara Groundnuts — Department of Agriculture, Forestry and Fisheries, 2016
  resource: https://www.nda.gov.za/phocadownloadpap/Brochures_and_Production_Guidelines/Bambara.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: photoperiod
    kind: descriptive
    statement: Long days can delay pod initiation in some Bambara genotypes, with flowering also delayed
      in others.
    applicability:
      conditions: Genotype-dependent response; no universal critical day length.
    evidence:
    - source_id: prota-bambara
      relation: supports
      locator: Ecology
  - id: earth-up
    kind: descriptive
    statement: PROTA reports earthing up to cover young pods, often combined with weeding.
    applicability:
      conditions: Reported practice; timing and soil amount are not specified here.
    evidence:
    - source_id: prota-bambara
      relation: supports
      locator: Management
  - id: spot
    kind: descriptive
    statement: PROTA describes reddish-brown circular leaf spots and potentially merging lesions in its
      Cercospora account.
    applicability:
      conditions: Symptom description, not laboratory confirmation of a pathogen.
    evidence:
    - source_id: prota-bambara
      relation: supports
      locator: Diseases and pests
  - id: wilt
    kind: descriptive
    statement: PROTA describes vascular discoloration, yellowing and wilting in its Fusarium account.
    applicability:
      conditions: Possible disease pattern, not proof that any wilt is Fusarium.
    evidence:
    - source_id: prota-bambara
      relation: supports
      locator: Diseases and pests
  - id: mpumalanga-hoe
    kind: recommendation
    statement: Hoe twice, taking care not to damage flower stalks.
    applicability:
      conditions: Mpumalanga regional guidance, 2012.
    evidence:
    - source_id: mpumalanga-bambara-2012
      relation: supports
      locator: PDF p. 2, Lowveld Research Unit recommendations, hoeing bullet
  - id: mpumalanga-earth
    kind: recommendation
    statement: Earth up after flowers develop.
    applicability:
      conditions: Mpumalanga regional guidance, 2012.
    evidence:
    - source_id: mpumalanga-bambara-2012
      relation: supports
      locator: PDF p. 2, Lowveld Research Unit recommendations, earthing-up bullet
  - id: national-earthing-risk
    kind: descriptive
    statement: DAFF warns earthing up can increase Sclerotium rolfsii occurrence.
    applicability:
      conditions: DAFF South Africa, 2016; soil-grown Bambara.
    evidence:
    - source_id: daff-bambara-2016
      relation: supports
      locator: Printed p. 8 / PDF p. 14, Other cultivation practices — Earthing up
  relations:
  - predicate: applies_to
    target: /crops/bambara-groundnut.md
---

# Care for Bambara groundnut and investigate poor pod formation

Start with the chosen landrace, establishment plan and local water/nutrition guidance. This is an editorial observation and decision sequence, not a trial-tested global treatment schedule.

<a id="photoperiod"></a>
Long days can delay pod initiation in some Bambara genotypes, with flowering also delayed in others.[^prota-bambara]

<a id="earth-up"></a>
PROTA reports earthing up to cover young pods, often combined with weeding.[^prota-bambara]

<a id="spot"></a>
PROTA describes reddish-brown circular leaf spots and potentially merging lesions in its Cercospora account.[^prota-bambara]

<a id="wilt"></a>
PROTA describes vascular discoloration, yellowing and wilting in its Fusarium account.[^prota-bambara]


## Mpumalanga care branch

<a id="mpumalanga-hoe"></a>
Hoe **twice**, taking care not to damage flower stalks.[^mpumalanga-bambara-2012]

<a id="mpumalanga-earth"></a>
Earth up **after flowers develop**.[^mpumalanga-bambara-2012]

These are the leaflet's regional operations, not a quantified yield guarantee. It does not specify exact hoeing dates, mound height or soil amount. Confirm those operational details locally before covering the crop. Record weed stage, flowering and any disturbance; revisit plants to observe pod development. The general pod-zone cautions below still apply. No chemical option from the leaflet is imported.


<a id="national-earthing-risk"></a>
DAFF warns that earthing up can increase **Sclerotium rolfsii** occurrence.[^daff-bambara-2016]

This qualifies the regional practice; it supplies neither a risk percentage nor a diagnosis of a particular plant. Obtain local plant-health advice where this disease is suspected or previously identified before treating earthing up as routine. Retain observations of soil conditions and plant decline alongside any earthing operation. No disease-free outcome or treatment is inferred.

Distinguish no flowers, flowers without developing underground pods, and pods that formed but deteriorated. Record season, seed origin, soil condition and recent moisture. Inspect a small sample without treating the whole planting as a destructive test. Do not diagnose poor podding from the absence of aboveground bean pods.

Keep access to the pod zone when managing weeds. If using a locally supported earthing-up method, confirm its timing and amount before covering plants; the broad report above does not justify burying foliage or disturbing developing fruits. Observe later pod development after any management change.

For decline, distinguish soil moisture problems from leaf lesions and stem discoloration. Restore the [supported soil conditions](plant-bambara-groundnut.md) where deficient and seek local diagnosis for continuing wilt or spreading lesions. No fungicide, field burning or automatic insecticide schedule is inferred from an older source. Record subsequent leaves and pod condition rather than assuming damaged tissue will recover.

A flowering plant that fails to fill pods may need a better-adapted landrace or season; it does not automatically need more fertilizer. [Regional selection](../guides/bambara-groundnut-regional-selection.md) · [Harvest](harvest-bambara-groundnut.md) · [Crop](../crops/bambara-groundnut.md).


[^prota-bambara]: [PROTA — Vigna subterranea, species account](https://prota.prota4u.org/protav8.asp?g=pe&p=Vigna+subterranea).

[^mpumalanga-bambara-2012]: [Bambara Groundnut — Mpumalanga DARDLA, January 2012](https://dardlea.mpg.gov.za/documents/publications/tips/bambara_nuts.pdf).

[^daff-bambara-2016]: [Bambara Groundnuts — Department of Agriculture, Forestry and Fisheries, 2016](https://www.nda.gov.za/phocadownloadpap/Brochures_and_Production_Guidelines/Bambara.pdf).
