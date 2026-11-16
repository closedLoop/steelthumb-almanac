---
type: Procedure
title: "Establish and Prune Asian Persimmon"
status: draft
sources:
  - id: ucdavis_persimmon
    title: "UC Davis Fruit & Nut Research: Persimmon Crop Profile"
    resource: https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-473.pdf
  - id: tamu_persimmon
    title: "Texas A&M AgriLife Extension: Persimmons"
    resource: https://aggie-horticulture.tamu.edu/fruit-nut/wp-content/uploads/sites/6/2015/04/persimmons_2015.pdf
  - id: ucce_stanislaus_persimmon
    title: "UCCE Stanislaus County: Persimmon Care"
    resource: https://ucanr.edu/sites/default/files/2011-06/111656.pdf
  - id: ucce_pruning_2021
    title: "UCCE Master Gardeners: Fruit Trees Care and Maintenance - Winter Pruning"
    resource: https://ucanr.edu/sites/default/files/2021-03/346105.pdf
  - id: uf_nfrec_persimmon
    title: "UF/IFAS NFREC: Persimmon, a Profitable Alternative Tree Fruit Crop for Florida and the Southeast"
    resource: https://blogs.ifas.ufl.edu/jacksonco/2026/11/13/persimmon-a-profitable-alternative-tree-fruit-crop-for-florida-and-the-southeast/
  - id: uf_persimmon
    title: "UF/IFAS Gardening Solutions: Japanese Persimmon"
    resource: https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/japanese-persimmon/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  stage: establishment
  relations:
    - predicate: applies_to
      target: /crops/persimmon-asian.md
  claims:
    - id: establish-kaki-rootstock-match
      kind: recommendation
      statement: Select Diospyros virginiana rootstocks for humid or poorly drained southern soils, D. kaki seedlings in California orchards, and never bud Fuyu onto D. lotus because of graft incompatibility.
      evidence:
        - source_id: ucdavis_persimmon
          relation: supports
          locator: Rootstock selection and incompatibility warnings
        - source_id: uf_nfrec_persimmon
          relation: supports
          locator: D. virginiana wet-soil advantage and suckering tradeoff
        - source_id: tamu_persimmon
          relation: supports
          locator: Avoid D. lotus under Fuyu
    - id: establish-kaki-pollination-plan
      kind: recommendation
      statement: Keep Fuyu, Jiro, and Hachiya blocks isolated from male pollinizers such as Gailey if seedless market fruit are desired, or interplant Gailey at a 1-to-8 ratio when cultivating PVNA cultivars or maximizing set in high-drop sites.
      evidence:
        - source_id: ucdavis_persimmon
          relation: supports
          locator: Gailey 1:8 pollinizer ratio and Fuyu seeding risk
        - source_id: tamu_persimmon
          relation: qualifies
          locator: Seeded flesh darkening and quality effects by group
    - id: establish-kaki-scaffold-height
      kind: recommendation
      statement: Train young trees to an open-center vase of 3 to 4 wide-angled primary scaffolds (>45 degrees) with the lowest scaffold positioned 12 to 18 inches above ground.
      quantity:
        property: lowest primary scaffold height
        min: 12
        max: 18
        unit: in
      evidence:
        - source_id: ucce_stanislaus_persimmon
          relation: supports
          locator: Open-center training, 3-4 scaffolds at 12-18 inches
    - id: establish-kaki-nurse-branches
      kind: recommendation
      statement: Shorten twigs below the lowest scaffold to 4 to 6 inches as temporary nurse shoots to shade the young trunk from sunburn until canopy closure, then remove them once mature.
      quantity:
        property: lower trunk nurse-shoot length
        min: 4
        max: 6
        unit: in
      evidence:
        - source_id: ucce_stanislaus_persimmon
          relation: supports
          locator: Shortening lower shoots to 4-6 inches for trunk shade
    - id: establish-kaki-winter-pruning
      kind: recommendation
      statement: Conduct structural and maintenance pruning during winter dormancy rather than summer, preserving lateral fruit spurs on 1-year-old wood while selecting 2 to 3 secondary branches per scaffold and removing narrow-crotch, weak, or crossing growth.
      evidence:
        - source_id: ucce_pruning_2021
          relation: supports
          locator: Prune persimmon in winter only; fruiting on 1-yr wood
        - source_id: ucce_stanislaus_persimmon
          relation: supports
          locator: Secondary scaffolds, wide crotches, and spur retention
    - id: establish-kaki-sucker-and-water
      kind: recommendation
      statement: Water deeply on an infrequent dry-season schedule, avoid heavy excess nitrogen that triggers fruit drop, and remove D. virginiana rootstock suckers cleanly at or below soil level.
      evidence:
        - source_id: ucce_stanislaus_persimmon
          relation: supports
          locator: Deep monthly May-October dry-season irrigation
        - source_id: uf_persimmon
          relation: supports
          locator: Sucker suppression on D. virginiana rootstock
        - source_id: tamu_persimmon
          relation: supports
          locator: Excess nitrogen warning for fruit drop
---

# Establish and Prune Asian Persimmon

Applies to [Asian persimmon](../crops/persimmon-asian.md).

## Site, rootstock, and pollination layout

<a id="establish-kaki-rootstock-match"></a>Match nursery rootstock to local drainage and cultivar choice before planting: use *Diospyros virginiana* where heavy, damp soils or Phytophthora root rot occur (accepting persistent root suckering), *D. kaki* seedlings in uniform well-drained orchards, and avoid *D. lotus* under `Fuyu` or related PCNA types that fail at the union [^ucdavis_persimmon] [^uf_nfrec_persimmon] [^tamu_persimmon].

<a id="establish-kaki-pollination-plan"></a>Decide on pollination before layout: `Fuyu`, `Jiro`, and `Hachiya` set parthenocarpic (seedless) crops cleanly without pollinizers, and unwanted cross-pollination creates dark seeds inside crisp `Fuyu` fruit; by contrast, PVNA types such as `Maru` or `Hyakume` need a staminate cultivar such as `Gailey` (roughly 1 pollinizer per 8 main trees) to sweeten flesh on the tree [^ucdavis_persimmon] [^tamu_persimmon].

## Open-center scaffold training

<a id="establish-kaki-scaffold-height"></a>Select 3 to 4 primary scaffold limbs radiating evenly around the trunk, starting the lowest scaffold 12 to 18 inches above the soil surface and spreading narrow crotches below 45° with toothpicks or spreaders so heavy fruit loads will not split brittle wood [^ucce_stanislaus_persimmon].

<a id="establish-kaki-nurse-branches"></a>During the establishment year, stub temporary twigs below the lowest scaffold back to 4 to 6 inches instead of flush-cutting them; their foliage feeds the caliper and shades tender bark from sunburn until the main canopy closes, after which they are removed cleanly [^ucce_stanislaus_persimmon].

## Dormant pruning, irrigation, and sucker control

<a id="establish-kaki-winter-pruning"></a>Perform maintenance and structural pruning strictly in winter while trees are dormant—not in summer—establishing 2 to 3 secondary branches on each primary scaffold while preserving short fruiting spurs and 1-year-old wood that gives rise to spring flowering shoots [^ucce_pruning_2021] [^ucce_stanislaus_persimmon].

<a id="establish-kaki-sucker-and-water"></a>Deliver deep, infrequent soakings during dry months rather than frequent shallow sprinkling, keep nitrogen applications moderate so excess vegetative vigor does not provoke premature fruit drop, and cut *D. virginiana* rootstock suckers off cleanly at their point of origin before they overtake the scion [^ucce_stanislaus_persimmon] [^uf_persimmon] [^tamu_persimmon].

[^ucdavis_persimmon]: UC Davis Fruit & Nut Research: *Persimmon Crop Profile* (https://fruitsandnuts.ucdavis.edu/sites/g/files/dgvnsk12441/files/391-473.pdf)
[^tamu_persimmon]: Texas A&M AgriLife Extension: *Persimmons* (https://aggie-horticulture.tamu.edu/fruit-nut/wp-content/uploads/sites/6/2015/04/persimmons_2015.pdf)
[^ucce_stanislaus_persimmon]: UCCE Stanislaus County: *Persimmon Care* (https://ucanr.edu/sites/default/files/2011-06/111656.pdf)
[^ucce_pruning_2021]: UCCE Master Gardeners: *Fruit Trees: Care and Maintenance - Winter Pruning* (https://ucanr.edu/sites/default/files/2021-03/346105.pdf)
[^uf_nfrec_persimmon]: UF/IFAS NFREC: *Persimmon: A Profitable Alternative Tree Fruit Crop for Florida and the Southeast* (https://blogs.ifas.ufl.edu/jacksonco/2026/11/13/persimmon-a-profitable-alternative-tree-fruit-crop-for-florida-and-the-southeast/)
[^uf_persimmon]: UF/IFAS Gardening Solutions: *Japanese Persimmon* (https://gardeningsolutions.ifas.ufl.edu/plants/edibles/fruits/japanese-persimmon/)
