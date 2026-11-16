---
type: Procedure
title: 'Site, Establish, and Manage Pesticide-Free Linden Trees (Tilia spp.)'
description: 'Species verification (T. cordata, T. platyphyllos, T. × vulgaris vs. adulterants), shade-tree spatial clearance, roadside/systemic-pesticide buffer siting, and epicormic basal sucker management for edible linden blossom orchards.'
status: draft
sources:
  - id: ema_tiliae_report
    title: 'European Medicines Agency — Assessment Report on Tilia cordata, T. platyphyllos, T. × vulgaris flos'
    resource: 'https://www.ema.europa.eu/en/documents/herbal-report/draft-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-or-their-mixtures-flos-first-version_en.pdf'
  - id: ncsu_tilia_cordata
    title: 'NC State Extension Gardener Plant Toolbox — Tilia cordata (Littleleaf Linden)'
    resource: 'https://plants.ces.ncsu.edu/plants/tilia-cordata/'
  - id: ncsu_tilia_platyphyllos
    title: 'NC State Extension Gardener Plant Toolbox — Tilia platyphyllos (Large-Leaved Linden)'
    resource: 'https://plants.ces.ncsu.edu/plants/tilia-platyphyllos/'
  - id: rhs_edible_flowers
    title: 'Royal Horticultural Society — Edible Flowers (pesticide-free boundary and traffic-dust exclusion)'
    resource: 'https://www.rhs.org.uk/herbs/edible-flowers'
  - id: oda_bee_brochure
    title: 'Oregon Department of Agriculture — Protecting Pollinators & Linden (Tilia) Neonicotinoid Advisories'
    resource: 'https://www.oregon.gov/oda/Documents/Publications/PesticidesPARC/BeeBrochure.pdf'
  - id: umass_tilia_aphid
    title: 'UMass Extension — Linden Aphid (Eucallipterus tiliae) and Systemic Arboriculture Pesticides'
    resource: 'https://www.umass.edu/agriculture-food-environment/landscape/publications-resources/insect-mite-guide/eucallipterus-tiliae'
  - id: uk_trees_arn104
    title: 'UK Forestry Commission (ARN 104) — Epicormic Shoot and Sucker Management on Tilia (Lime Trees)'
    resource: 'https://www.trees.org.uk/Trees.org.uk/files/c4/c439d44f-19ef-4002-9ad3-4ba293650242.pdf'
  - id: rhs_tilia_platyphyllos
    title: 'Royal Horticultural Society — Tilia platyphyllos Plant Details'
    resource: 'https://www.rhs.org.uk/plants/18239/tilia-platyphyllos/details'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: select-clean-officinal-tilia
      kind: recommendation
      statement: 'Establish certified nursery stock of Tilia cordata, Tilia platyphyllos, or Tilia × vulgaris (never Tilia tomentosa, T. americana, or Citrus lime) under a strict zero non-food systemic ornamental pesticide boundary with documented absence of neonicotinoids.'
      quantity:
        property: clean_hold_period_minimum
        unit: days
        value: 90
      evidence:
        - source_id: ema_tiliae_report
          relation: supports
          locator: 'Botanical verification excluding T. tomentosa and T. americana stellate bracts'
        - source_id: oda_bee_brochure
          relation: supports
          locator: 'Warning against systemic neonicotinoid translocation in nursery/landscape Tilia'
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Edible flower zero non-food pesticide boundary and >=3-month nursery hold'
    - id: establish-wide-canopy-buffer
      kind: recommendation
      statement: 'Site trees in deep neutral-to-alkaline well-drained loam at least 18 m clear of neighboring canopies and setback from busy vehicle roads to accommodate 15–30 m shade-tree stature and avoid roadside exhaust particulates.'
      quantity:
        property: canopy_clearance_minimum
        unit: m
        value: 18
      evidence:
        - source_id: ncsu_tilia_platyphyllos
          relation: supports
          locator: '>60 ft spatial clearance, neutral-alkaline loam, 60–80 ft height'
        - source_id: ncsu_tilia_cordata
          relation: supports
          locator: '50–70 ft × 35–50 ft shade tree crown dimensions'
        - source_id: rhs_edible_flowers
          relation: supports
          locator: 'Exclusion of roadside traffic dust from edible blossoms'
    - id: manage-suckers-without-systemics
      kind: recommendation
      statement: 'Control vigorous basal epicormic trunk and root-collar suckers mechanically on schedule and prefer hairier-leaved Tilia platyphyllos or biological predator habitat rather than applying systemic aphid insecticides.'
      evidence:
        - source_id: uk_trees_arn104
          relation: supports
          locator: 'Periodic epicormic shoot and basal sucker management on Tilia'
        - source_id: umass_tilia_aphid
          relation: supports
          locator: 'Lower aphid severity on hairier T. platyphyllos than smooth T. cordata and non-food systemic insecticide list'
        - source_id: rhs_tilia_platyphyllos
          relation: supports
          locator: 'Establishment watering and structural cultivation of T. platyphyllos'
  relations:
    - predicate: applies_to
      target: /crops/linden-flower.md
---

# Procedure: Site, Establish, and Manage Pesticide-Free Linden Trees (*Tilia* spp.)

This procedure establishes unsprayed harvest trees for [Linden Flower](../crops/linden-flower.md) tisanes across temperate home orchards, hedgerows, and permaculture buffers.

## Step 1: Verify botanical species & zero systemic pesticide lineage

<a id="select-clean-officinal-tilia"></a>Order true named stock of ***Tilia cordata*** (small-leaved linden), ***Tilia platyphyllos*** (large-leaved linden), or ***Tilia × vulgaris*** (*T. × europaea*) — clearly separating them from *Citrus* lime fruit trees and from pharmacopoeial adulterants *Tilia tomentosa* and *Tilia americana* (spotted by dense `5–8`-rayed stellate hairs beneath bracts).[^ema_tiliae_report] **Enforce a zero non-food systemic ornamental pesticide boundary from nursery sourcing onward:** demand written nursery spray records proving zero soil-drench or trunk-injected neonicotinoids (imidacloprid, dinotefuran, thiamethoxam, clothianidin, acetamiprid) or organophosphates (acephate), since systemic insecticides persist across years in woody vascular sap and translocate straight into blossoms and nectar.[^oda_bee_brochure][^umass_tilia_aphid] Reject treated landscape stock; if minor unknown foliar care occurred outside systemic products, observe a strict **`>= 90-day`** pesticide-free hold and discard first-season buds before future edible harvest.[^rhs_edible_flowers]

## Step 2: Site full-scale shade trees off-road in moist neutral-alkaline loam

<a id="establish-wide-canopy-buffer"></a>Plant *Tilia* as a permanent **`15–30 m` shade tree**, granting at least **`18 m` (`>60 ft`)** horizontal crown spacing away from utility lines, foundations, and paved streets so lower harvestable limbs receive morning sun without catching highway brake/exhaust dust.[^ncsu_tilia_platyphyllos][^ncsu_tilia_cordata][^rhs_edible_flowers] Choose deep, moist, well-drained **neutral-to-alkaline loam** (`rhs_tilia_platyphyllos`, `ncsu_tilia_cordata`), planting dormant rootballs flush with the root flare and mulching the root zone broadly (off the bark collar) to moderate summer drought stress that fuels aphid honeydew flares.[^rhs_tilia_platyphyllos][^ncsu_tilia_cordata]

## Step 3: Manage epicormic suckers & linden aphid pressure safely

<a id="manage-suckers-without-systemics"></a>Trim vigorous **basal epicormic suckers** cleanly from trunks and root collars each year following Forestry Commission ARN 104 practices to keep lower stems open without wounding trunk cambium.[^uk_trees_arn104] Where linden aphid (*Eucallipterus tiliae*) pressure is chronically heavy, favor hairier-leaved ***T. platyphyllos*** over smoother-leaved *T. cordata*, encourage lacewing/lady-beetle habitat, and **never apply systemic soil drenches or trunk injections** listed in amenity shade-tree programs — toxic floral translocation permanently ruins the tree for edible tisane harvest and kills foraging bumblebees.[^umass_tilia_aphid][^oda_bee_brochure]

---

## References

[^ema_tiliae_report]: [European Medicines Agency — Assessment Report on Tilia cordata, T. platyphyllos, T. × vulgaris flos](https://www.ema.europa.eu/en/documents/herbal-report/draft-assessment-report-tilia-cordata-miller-tilia-platyphyllos-scop-tilia-x-vulgaris-heyne-or-their-mixtures-flos-first-version_en.pdf)
[^ncsu_tilia_cordata]: [NC State Extension Gardener Plant Toolbox — Tilia cordata (Littleleaf Linden)](https://plants.ces.ncsu.edu/plants/tilia-cordata/)
[^ncsu_tilia_platyphyllos]: [NC State Extension Gardener Plant Toolbox — Tilia platyphyllos (Large-Leaved Linden)](https://plants.ces.ncsu.edu/plants/tilia-platyphyllos/)
[^rhs_edible_flowers]: [Royal Horticultural Society — Edible Flowers (pesticide-free boundary and traffic-dust exclusion)](https://www.rhs.org.uk/herbs/edible-flowers)
[^oda_bee_brochure]: [Oregon Department of Agriculture — Protecting Pollinators & Linden (Tilia) Neonicotinoid Advisories](https://www.oregon.gov/oda/Documents/Publications/PesticidesPARC/BeeBrochure.pdf)
[^umass_tilia_aphid]: [UMass Extension — Linden Aphid (Eucallipterus tiliae) and Systemic Arboriculture Pesticides](https://www.umass.edu/agriculture-food-environment/landscape/publications-resources/insect-mite-guide/eucallipterus-tiliae)
[^uk_trees_arn104]: [UK Forestry Commission (ARN 104) — Epicormic Shoot and Sucker Management on Tilia (Lime Trees)](https://www.trees.org.uk/Trees.org.uk/files/c4/c439d44f-19ef-4002-9ad3-4ba293650242.pdf)
[^rhs_tilia_platyphyllos]: [Royal Horticultural Society — Tilia platyphyllos Plant Details](https://www.rhs.org.uk/plants/18239/tilia-platyphyllos/details)
