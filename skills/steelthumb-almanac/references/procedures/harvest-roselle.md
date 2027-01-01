---
type: Procedure
title: Harvest roselle leaves or fleshy calyces
description: Pick the intended part and separate calyx from capsule without confusing food harvest with
  seed maturity.
status: draft
sources:
- id: uf-roselle
  title: Roselle — UF/IFAS Gardening Solutions
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/roselle/
- id: sese-roselle-culture
  title: Roselle Culture — Southern Exposure Seed Exchange
  resource: https://www.southernexposure.com/growing-guides/roselle-culture.pdf
- id: nparks-roselle
  title: Roselle — NParks GardeningSG, 25 April 2025
  resource: https://gardeningsg.nparks.gov.sg/gardening-resource-library/roselle/
- id: sare-roselle
  title: 'ONE11-151 final report: Impact of Production System and Cultivar on Yields of Roselle Leaves
    and Calyces — Richard VanVranken, Rutgers Cooperative Extension'
  resource: https://projects.sare.org/project-reports/one11-151/
- id: rutgers-roselle
  title: 'FS1298: Roselle Production and Marketing in New Jersey — Ayeni, Sanders, Rysanek and Melendez,
    October 2018'
  resource: https://njaes.rutgers.edu/fs1298/
- id: fao-roselle-2004
  title: 'Hibiscus: Post-Production Management for Improved Market Access — Anne Plotto, FAO, reviewed
    22 April 2004'
  resource: https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_Hibiscus.pdf
- id: reap-roselle-27
  title: Roselle — REAP Teaching Leaflet 27
  resource: https://reap-eastafrica.org/wp-content/uploads/2015/12/Roselle.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
  - id: calyx-ready
    kind: recommendation
    statement: UF/IFAS recommends picking calyces while tender and plump, before they turn brown.
    applicability:
      conditions: UF/IFAS Florida outdoor roselle; cultivar unspecified unless explicitly named.
    evidence:
    - source_id: uf-roselle
      relation: supports
      locator: Characteristics; Planting and Care
  - id: cut-calyx
    kind: recommendation
    statement: Southern Exposure snaps off tender full-grown calyces by hand and uses clippers when stems
      have hardened.
    applicability:
      conditions: Southern Exposure Central Virginia supplier guidance, including its Thai Red selection;
        not a controlled cultivar comparison.
    evidence:
    - source_id: sese-roselle-culture
      relation: supports
      locator: PDF p. 1, calyx harvest paragraph
  - id: separate
    kind: recommendation
    statement: NParks instructs growers to peel the edible calyx away from the hard seed capsule after
      cutting the fruit.
    applicability:
      conditions: NParks Singapore outdoor roselle guidance; cultivar unspecified.
    evidence:
    - source_id: nparks-roselle
      relation: supports
      locator: Harvesting
  - id: leaf-picking
    kind: descriptive
    statement: The SARE trials harvested leaves and shoots while retaining the main stems for regrowth.
    applicability:
      conditions: New Jersey research practice; not an optimized leaf-removal fraction.
    evidence:
    - source_id: sare-roselle
      relation: supports
      locator: Research, Materials and methods, 2013 plots
  - id: leaf-clock
    kind: recommendation
    statement: Rutgers starts leaf harvest as early as six weeks after transplanting or eight weeks after
      direct sowing, cutting shoots and branches for regrowth.
    applicability:
      conditions: Rutgers 2018 New Jersey leaf-production guidance; H. sabdariffa food types only, excluding
        its H. cannabinus Indian Green branch.
    evidence:
    - source_id: rutgers-roselle
      relation: supports
      locator: Leaf Harvest and Handling for the Market
    quantity:
      property: first_leaf_harvest_after_transplant
      unit: week
      value: 6
      basis: Earliest suggested transplant clock; eight-week direct-sow clock stays distinct.
  - id: clean-handling
    kind: recommendation
    statement: Use clean harvest tools and containers; any water used to wash roselle should be drinking-water
      quality.
    applicability:
      conditions: Rutgers 2018 New Jersey leaf-production guidance; H. sabdariffa food types only, excluding
        its H. cannabinus Indian Green branch.
    evidence:
    - source_id: rutgers-roselle
      relation: supports
      locator: Food Safety, items 3–4
  - id: keep-off-soil
    kind: recommendation
    statement: FAO advises keeping harvested calyces off soil and transporting them in clean containers.
    applicability:
      conditions: FAO 2004 harvest handling; not a complete drying or food-safety process.
    evidence:
    - source_id: fao-roselle-2004
      relation: supports
      locator: Printed p. 13, section 2.2
  - id: reap-calyx
    kind: recommendation
    statement: Pick tender, plump, fleshy fruits 15–20 days after flowering; remove
      the calyx by hand.
    applicability:
      conditions: REAP home-garden calyx harvest; cultivar unspecified.
    evidence:
    - source_id: reap-roselle-27
      relation: supports
      locator: PDF p. 2, Cultivation, second paragraph
  relations:
  - predicate: applies_to
    target: /crops/roselle.md
---

# Harvest roselle leaves or fleshy calyces


Have labeled food roselle, clean scissors/clippers or a knife, clean collection containers and a plan for prompt use or an independently supported postharvest process. Select the leaf or calyx branch before cutting.

<a id="calyx-ready"></a>
UF/IFAS recommends picking calyces while tender and plump, before they turn brown.[^uf-roselle]

<a id="cut-calyx"></a>
Southern Exposure snaps off tender full-grown calyces by hand and uses clippers when stems have hardened.[^sese-roselle-culture]

<a id="separate"></a>
NParks instructs growers to peel the edible calyx away from the hard seed capsule after cutting the fruit.[^nparks-roselle]

<a id="leaf-picking"></a>
The SARE trials harvested leaves and shoots while retaining the main stems for regrowth.[^sare-roselle]

<a id="leaf-clock"></a>
Rutgers starts leaf harvest as early as six weeks after transplanting or eight weeks after direct sowing, cutting shoots and branches for regrowth.[^rutgers-roselle]

<a id="clean-handling"></a>
Use clean harvest tools and containers; any water used to wash roselle should be drinking-water quality.[^rutgers-roselle]

<a id="keep-off-soil"></a>
FAO advises keeping harvested calyces off soil and transporting them in clean containers.[^fao-roselle-2004]


## REAP calyx branch

<a id="reap-calyx"></a>
Pick **tender, plump, fleshy fruits 15–20 days after flowering**, removing the calyx by hand.[^reap-roselle-27]

The clock starts at flowering, not sowing, and accompanies an observed readiness cue. Record the actual material and stage; this does not establish a fixed maturity date for every cultivar. Follow the clean-handling steps above. REAP's separate medicinal and drying statements are not a food-storage validation or treatment recommendation here.

## Follow-up and boundaries

For a small leaf harvest, selective picking with stems retained is an editorial adaptation of the repeated-harvest research. No precise cutting height or safe maximum removal fraction was established. Record the material taken and observe regrowth before another substantial cut. Leaf stripping cannot be assumed to preserve the same calyx yield; use separately labeled plants if comparing purposes.

For calyces, inspect swelling and tenderness, detach as supported, and separate the capsule. Revisit plants for later usable calyces without claiming a fixed number of harvests. Track quality separately from mass; leaves, woody stems, whole fruits and separated calyces are different yield bases.

Seed saving is a later endpoint than tender calyx harvest. This procedure does not give a final seed-drying or germination-quality protocol. It also does not complete calyx dehydration, cold-storage shelf life, tea preparation, canning or medicinal dosing. Rutgers's published Fahrenheit/Celsius storage pair is inconsistent; no numeric cold-storage target is copied from it. Obtain a current tested process for the intended product before storage or sale.

[Care](care-for-roselle.md) · [Crop](../crops/roselle.md) · [Evidence limits](../sources/roselle-research.md).


[^uf-roselle]: [Roselle — UF/IFAS Gardening Solutions](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/roselle/).
[^sese-roselle-culture]: [Roselle Culture — Southern Exposure Seed Exchange](https://www.southernexposure.com/growing-guides/roselle-culture.pdf).
[^nparks-roselle]: [Roselle — NParks GardeningSG, 25 April 2025](https://gardeningsg.nparks.gov.sg/gardening-resource-library/roselle/).
[^sare-roselle]: [ONE11-151 final report: Impact of Production System and Cultivar on Yields of Roselle Leaves and Calyces — Richard VanVranken, Rutgers Cooperative Extension](https://projects.sare.org/project-reports/one11-151/).
[^rutgers-roselle]: [FS1298: Roselle Production and Marketing in New Jersey — Ayeni, Sanders, Rysanek and Melendez, October 2018](https://njaes.rutgers.edu/fs1298/).
[^fao-roselle-2004]: [Hibiscus: Post-Production Management for Improved Market Access — Anne Plotto, FAO, reviewed 22 April 2004](https://www.fao.org/fileadmin/user_upload/inpho/docs/Post_Harvest_Compendium_-_Hibiscus.pdf).

[^reap-roselle-27]: [Roselle — REAP Teaching Leaflet 27](https://reap-eastafrica.org/wp-content/uploads/2015/12/Roselle.pdf).

For Sudanese calyx-separation tools, see [historical evidence and unresolved operating inputs](../guides/roselle-sudan-peeling-evidence.md). That review does not replace the harvest-stage instructions or supply a commissioned tool protocol.
