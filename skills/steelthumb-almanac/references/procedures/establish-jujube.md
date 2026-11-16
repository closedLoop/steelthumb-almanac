---
type: Procedure
title: "Establish, Graft, and Prune Jujube"
status: draft
sources:
  - id: nmsu_h330
    title: "NMSU Extension Guide H-330: Jujube - Chinese Date in New Mexico"
    resource: https://pubs.nmsu.edu/_h/H330/
  - id: nmsu_h335
    title: "NMSU Extension Guide H-335: Jujube (Ziziphus jujuba) Grafting"
    resource: https://pubs.nmsu.edu/_h/H335/index.html
  - id: nmsu_h337
    title: "NMSU Extension Guide H-337: Jujube Training and Pruning"
    resource: https://pubs.nmsu.edu/_h/H337/index.html
  - id: nmsu_h340
    title: "NMSU Extension Guide H-340: Jujube Cultivars in New Mexico"
    resource: https://pubs.nmsu.edu/_h/H340/index.html
  - id: tamu_jujube
    title: "Texas A&M AgriLife Extension: Jujubes - Easiest Tree Fruit for Home Gardeners"
    resource: https://mytexas.ag.tamu.edu/publications/jujubes-easiest-tree-fruit-for-home-gardeners/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  stage: establishment
  relations:
    - predicate: applies_to
      target: /crops/jujube.md
  claims:
    - id: establish-jujube-site-setback
      kind: recommendation
      statement: Site jujube trees in full sun, match late-ripening cultivars (such as Dongzao and Sherwood) only to USDA Zone 7 or warmer, and set spiny trees well away from sidewalks and lawns where mowed root suckers emerge.
      evidence:
        - source_id: tamu_jujube
          relation: supports
          locator: Full sun and walkway setback for thorns and suckers
        - source_id: nmsu_h340
          relation: supports
          locator: Zone 7+ requirement for Dongzao and Sherwood
    - id: establish-jujube-pollinizer-mix
      kind: recommendation
      statement: Interplant two or more cultivars with overlapping bloom and active insect pollination, and always pair pollen-sterile Zaocuiwang or cross-pollination-dependent Sugar Cane with pollen-fertile partners.
      evidence:
        - source_id: nmsu_h340
          relation: supports
          locator: Zaocuiwang pollen sterility note
        - source_id: nmsu_h330
          relation: supports
          locator: Multi-cultivar layout and Sugar Cane pollination
    - id: establish-jujube-rootstock-stratification
      kind: recommendation
      statement: Propagate sour jujube (Ziziphus spinosa) seedling rootstocks by soaking cleaned pits for 3 days, stratifying in moist sand (1:3 to 1:4) at 40 to 50 F for 3 months, and sowing 1 inch deep once soil exceeds 50 F.
      quantity:
        property: cold stratification duration
        value: 3
        unit: months
      evidence:
        - source_id: nmsu_h335
          relation: supports
          locator: Sour jujube seed soaking, 3-month 40-50 F stratification, 1-in seeding
    - id: establish-jujube-bark-whip-graft
      kind: recommendation
      statement: Graft single-bud primary-shoot scions onto rootstocks using slipping-bark grafting after budbreak (or dormant/active-season whip grafting on 1/4-to-3/8-inch matched diameters for stronger wind-resistant unions) rather than T-budding, because jujube has thin bark and wood 2 to 3 times harder than apple or peach.
      evidence:
        - source_id: nmsu_h335
          relation: supports
          locator: Thin bark, dense wood, and bark vs whip grafting instructions
    - id: establish-jujube-postgraft-stake-suckers
      kind: recommendation
      statement: Remove rootstock suckers continuously after grafting and planting, slit binding tape once shoots reach 4 to 6 inches, and tie new scion growth at 8 to 10 inches to a 4-foot stake to prevent wind breakage.
      quantity:
        property: binding slit shoot length
        min: 4
        max: 6
        unit: in
      evidence:
        - source_id: nmsu_h335
          relation: supports
          locator: Post-graft staking, binding slitting, and sucker removal
        - source_id: tamu_jujube
          relation: supports
          locator: Ongoing mowing and hoeing of basal root suckers
    - id: establish-jujube-two-cut-pruning
      kind: recommendation
      statement: Use single heading cuts to freeze vertical extension on primary limbs, and pair a heading cut with complete removal of the node's secondary branchlet ("two cuts sprout") only where new scaffold or lateral extension shoots are wanted.
      evidence:
        - source_id: nmsu_h337
          relation: supports
          locator: One-cut-stops vs two-cuts-sprout scaffold training protocol
---

# Establish, Graft, and Prune Jujube

Applies to [Jujube](../crops/jujube.md).

## Site selection and pollinizer pairing

<a id="establish-jujube-site-setback"></a>Select an open full-sun site with deep drainage (soil pH 5.0–8.5) and match cultivar season length to local heat: reserve late cultivars such as `Dongzao` and `Sherwood` for USDA Zone 7 or warmer, choosing early short-season selections such as `Alcalde #1`, `Honeyjar`, or `Russian 2` for cooler Season 6b limits [^nmsu_h340]. Keep trees—especially spiny cultivars like `Sugar Cane` and `Chico`—well back from paved walks and play lawns so thorns and shallow root suckers stay manageable [^tamu_jujube] [^nmsu_h340].

<a id="establish-jujube-pollinizer-mix"></a>Avoid single-cultivar blocks: interplant at least two distinct cultivars that bloom concurrently during the May–July flowering window and maintain insect habitat for pollination [^nmsu_h330]. Never plant `Zaocuiwang` (no viable pollen) or `Sugar Cane` without a pollen-fertile neighbor [^nmsu_h340] [^nmsu_h330].

## Rootstock propagation, grafting, and staking

<a id="establish-jujube-rootstock-stratification"></a>To raise *Ziziphus spinosa* sour jujube seedling rootstocks, clean pits thoroughly, soak seeds for 3 days with daily water changes, stratify in damp sand (1:3 to 1:4 by volume) at 40 to 50°F for 3 months with air holes, and sow 1 inch deep once soil warms past 50°F [^nmsu_h335].

<a id="establish-jujube-bark-whip-graft"></a>Collect 1-year-old primary shoots (5–8 usable nodes per stick; secondary branchlets are too thin) for single-bud scions [^nmsu_h335]. Skip conventional T-budding because jujube bark is thin and wood is 2 to 3 times harder than apple or peach; instead use **whip grafting** on matching 1/4-to-3/8-inch wood (stronger wind-resistant union, dormant or active season) or **bark grafting** a few weeks after budbreak once cambium bark slips cleanly, sealing top cut ends in dry climates [^nmsu_h335].

<a id="establish-jujube-postgraft-stake-suckers"></a>Rub off emerging rootstock buds immediately after grafting, slit wrap tape once scion growth hits 4 to 6 inches, and loosely tie shoots reaching 8 to 10 inches to a 4-foot bamboo stake so high winds do not snap the young union [^nmsu_h335]. Maintain a weed-free root zone and mow or hoe out root suckers promptly throughout the life of the tree [^tamu_jujube] [^nmsu_h335].

## Scaffold training ("one cut stops, two cuts sprout")

<a id="establish-jujube-two-cut-pruning"></a>Form structural scaffolds during dormant pruning by applying the species-specific **two-cut** rule: heading a primary branch alone seals off apical extension (`"one cut stops"`), whereas cutting both the primary tip to a node and removing the persistent secondary lateral at that node activates the quiescent indeterminate bud below the cut (`"two cuts sprout"`) to build outward limbs [^nmsu_h337]. Preserve non-crowded mother spurs on older scaffolds, as deciduous fruiting branchlets emerge from them each spring [^nmsu_h337].

[^nmsu_h330]: NMSU Extension Guide H-330: *Jujube: Chinese Date in New Mexico* (https://pubs.nmsu.edu/_h/H330/)
[^nmsu_h335]: NMSU Extension Guide H-335: *Jujube (Ziziphus jujuba) Grafting* (https://pubs.nmsu.edu/_h/H335/index.html)
[^nmsu_h337]: NMSU Extension Guide H-337: *Jujube Training and Pruning* (https://pubs.nmsu.edu/_h/H337/index.html)
[^nmsu_h340]: NMSU Extension Guide H-340: *Jujube Cultivars in New Mexico* (https://pubs.nmsu.edu/_h/H340/index.html)
[^tamu_jujube]: Texas A&M AgriLife Extension: *Jujubes: Easiest Tree Fruit for Home Gardeners* (https://mytexas.ag.tamu.edu/publications/jujubes-easiest-tree-fruit-for-home-gardeners/)
