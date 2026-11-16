---
id: /crops/water-mimosa.md
title: 'Water Mimosa (Neptunia oleracea)'
type: Crop
status: draft
taxonomy:
  kingdom: Plantae
  family: Fabaceae
  genus: Neptunia
  species: Neptunia oleracea
common_names:
  - water mimosa
  - sensitive neptunia
  - water sensitive plant
  - phak krachet
  - rau nhut
  - keman air
steelthumb:
  ontology_version: '0.2'
  license: MIT
  crop_group: aquatic-and-specialty
  links:
    establish: /procedures/establish-water-mimosa.md
    harvest: /procedures/harvest-water-mimosa.md
    research: /sources/water-mimosa-research.md
  claims:
    - id: wm-aquatic-identity-vs-mimosa-pudica
      kind: descriptive
      statement: >-
        Edible water mimosa (Neptunia oleracea) is an unarmed, yellow-flowered
        tropical aquatic legume whose floating stems develop thick white
        spongy aerenchyma and fibrous nodal roots in standing water; it must be
        strictly distinguished from terrestrial Mimosa pudica (prickly stems,
        pink flowers, toxic L-mimosine) and closely related Neptunia plena
        (extrafloral petiole gland and 8-20 seeds per pod vs. 4-8 in N.
        oleracea).
      evidence:
        - source_id: usda-grin-neptunia
          relation: supports
          note: Confirms accepted taxonomy Neptunia oleracea Lour. (Fabaceae).
        - source_id: weeds-aus-neptunia
          relation: supports
          note: Details unarmed floating aerenchyma stems, 4-8 seeds/pod, and glandless petiole distinguishing N. oleracea from N. plena.
        - source_id: duke-mimosa-pudica
          relation: supports
          note: Documents prickly stems, trichomes, and round pink blooms of terrestrial Mimosa pudica.
        - source_id: cornell-mimosine
          relation: supports
          note: Documents mimosine toxicity in Mimosa pudica.
        - source_id: pmc-mimosine-toxicity
          relation: supports
          note: Confirms systemic L-mimosine toxicity.
    - id: wm-floating-aerenchyma-and-n2-fixation
      kind: descriptive
      statement: >-
        Floating stems of Neptunia oleracea rely on shallow calm freshwater to
        develop spongy buoyant white aerenchyma and symbiotic nitrogen-fixing
        root nodules (associated with Devosia neptuniae); when stranded on dry
        soil, plants revert to a non-spongy terrestrial form with a woody
        taproot and smaller leaves.
      evidence:
        - source_id: nparks-water-mimosa
          relation: supports
          note: Describes floating spongy stems versus rooted land-form morphology.
        - source_id: weeds-aus-neptunia
          relation: supports
          note: Confirms loss of spongy tissue and development of woody taproot on land.
        - source_id: pmc-devosia-symbiosis
          relation: supports
          note: Documents nitrogen-fixing root-nodule symbiosis in Neptunia natans (syn. N. oleracea).
        - source_id: fao-mimosa-rice
          relation: supports
          note: Demonstrates soil nitrogen enrichment in irrigated paddy intercropping with N. oleracea.
    - id: wm-biosecurity-containment
      kind: recommendation
      statement: >-
        Where permitted, cultivate water mimosa only in hydrologically isolated
        lined tubs, tanks, or closed ponds with zero overflow connection to
        streams, drains, or wetlands, and verify local biosecurity laws before
        acquiring propagules because escaped stem fragments form dense floating
        mats that block waterways, lower dissolved oxygen, and stimulate algal
        blooms via fixed nitrogen release (prohibited/restricted in Queensland
        and New South Wales, Australia).
      evidence:
        - source_id: qld-biosecurity-mimosa
          relation: supports
          note: Lists Category 2-5 restrictions under the Queensland Biosecurity Act 2014 and eutrophication/mat impacts.
        - source_id: nsw-weedwise-mimosa
          relation: supports
          note: Details regeneration from broken stem fragments and biosecurity containment duties in NSW.
    - id: wm-metal-and-parasite-sanitation
      kind: recommendation
      statement: >-
        Grow and harvest culinary water mimosa shoots exclusively in unpolluted
        freshwater free of industrial effluent or livestock runoff, and blanch
        or stir-fry pond-grown shoots rather than eating them raw: N. oleracea
        bioaccumulates dissolved heavy metals such as arsenic in its tissues,
        and raw wetland stems from snail-inhabited stagnant water can transmit
        encysted Fasciolopsis buski intestinal fluke metacercariae.
      evidence:
        - source_id: pmc-atabaki-arsenic
          relation: supports
          note: Demonstrates arsenic tolerance up to 30 ppm and active uptake/accumulation in N. oleracea tissues.
        - source_id: pmc-fasciolopsis-review
          relation: supports
          note: Documents Fasciolopsis buski transmission from raw contaminated freshwater vegetables in snail-bearing ponds.
        - source_id: pmc-zakaria-nutrition
          relation: supports
          note: Records young shoot tips as high-protein aquatic vegetables (29.61% DW crude protein) typically blanched or cooked.
sources:
  - id: usda-grin-neptunia
    title: 'GRIN-Global: Neptunia oleracea Lour. taxonomy record'
    resource: https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25212
  - id: nparks-water-mimosa
    title: 'Singapore NParks Flora & Fauna Web: Neptunia oleracea'
    resource: https://www.nparks.gov.sg/florafaunaweb/flora/4/8/4844
  - id: weeds-aus-neptunia
    title: 'Weeds of Australia Lucid Key: Neptunia oleracea and Neptunia plena'
    resource: https://keyserver.lucidcentral.org/weeds/data/media/Html/neptunia_oleracea_and_neptunia_plena.htm
  - id: qld-biosecurity-mimosa
    title: 'Business Queensland: Water mimosa restricted invasive plant guide'
    resource: https://www.business.qld.gov.au/industries/farms-fishing-forestry/agriculture/biosecurity/plants/invasive/restricted/water-mimosa
  - id: nsw-weedwise-mimosa
    title: 'NSW DPI WeedWise: Water mimosa (Neptunia oleracea & N. plena)'
    resource: https://weeds.dpi.nsw.gov.au/Weed/Watermimosa
  - id: pmc-devosia-symbiosis
    title: 'Rivas et al. (2003): Devosia neptuniae nitrogen-fixing symbiosis with Neptunia natans'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC129907/
  - id: fao-mimosa-rice
    title: 'FAO Agroecology: Rice and water mimosa inter-cropping nitrogen study'
    resource: https://www.fao.org/agroecology/in-action/detail/effects-of-rice-and-water-mimosa-inter-cropping-on-crop-yield-nitrogen-uptake-and-soil-nitrogen-content/en
  - id: pmc-zakaria-nutrition
    title: 'Zakaria et al. (2023): Nutritional values of wild edible freshwater macrophytes'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC10348304/
  - id: pmc-atabaki-arsenic
    title: 'Atabaki et al. (2020): Water mimosa phytoremediation and arsenic accumulation'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7694506/
  - id: duke-mimosa-pudica
    title: 'Sarah P. Duke Gardens: Sensitive Plant (Mimosa pudica) profile'
    resource: https://gardens.duke.edu/garden-talk/sensitive-plant/
  - id: cornell-mimosine
    title: 'Cornell University Poisonous Plants: Mimosa pudica L-mimosine FAQ'
    resource: https://poisonousplants.ansci.cornell.edu/php/plants.php?action=faqs&num=151
  - id: pmc-mimosine-toxicity
    title: 'PMC (2025): Systemic toxicity of L-mimosine in non-rodent safety assessment'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC12791080/
  - id: pmc-fasciolopsis-review
    title: 'Wu et al. (2020): Fasciolopsis buski transmission and clinical review'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC7695077/
---

# Water Mimosa (*Neptunia oleracea*)

Water mimosa (*Neptunia oleracea* Lour., syn. *N. natans*, *N. prostrata*) is a pantropical, nitrogen-fixing floating legume cultivated across Southeast Asia for its crisp young stems and tender shoot tips[^usda-grin-neptunia][^pmc-zakaria-nutrition]. It is strictly distinct from the prickly, pink-flowered terrestrial weed *Mimosa pudica*, which produces toxic L-mimosine[^cornell-mimosine][^duke-mimosa-pudica].

## Quick Reference

| Topic | Operational Guidance | Linked Docs & Notes |
|---|---|---|
| **Material** | Smooth, unarmed, floating *N. oleracea* nodal stem cuttings (`Neptunia` sect. `Neptunia`), verified free of prickly hairs or extrafloral petiole glands | Confirm identity against *M. pudica* and *N. plena*; [Research notes](../sources/water-mimosa-research.md) |
| **Site / Soil / Substrate** | Warm, sunny, calm still freshwater pond, paddy cell, or watertight lined container with flooded mineral soil or fertile Ultisol bed beneath shallow water | Avoid flowing creeks or flood-prone ditches where mats escape[^qld-biosecurity-mimosa] |
| **Planting / Spacing / Propagules** | Establish vegetatively by anchoring or floating segmented stem cuttings with intact nodes into flooded substrate; allow room for 1.5 m spreading rafts | Full workflow in [Establish water mimosa](../procedures/establish-water-mimosa.md) |
| **Care / Sanitation / Containment** | Maintain continuous standing water for buoyant spongy stem formation; contain all trimmed stem fragments and prevent livestock/wastewater entry | Nitrogen fixation reduces N fertilizer need[^pmc-devosia-symbiosis][^fao-mimosa-rice] |
| **Diagnostics / Investigate** | Thin woody terrestrial stems lacking white spongy floats -> water level dropped too low (re-flood cleanly); prickly/hairy stems or pink globular flowers -> discard immediately as misidentified *Mimosa pudica* | Compare glandless petiole & 4–8 seeds/pod against *N. plena*[^weeds-aus-neptunia] |
| **Harvest & Postharvest / Preparation** | Starting ~5 weeks after flooded establishment, snap young tender light-green terminal shoot tips cleanly above nodes; strip coarse outer spongy bark on older sections; chill promptly and cook/blanch | Full workflow in [Harvest water mimosa](../procedures/harvest-water-mimosa.md) |
| **Safety / Toxins / Lookalikes** | **NEVER** consume terrestrial *Mimosa pudica* (L-mimosine toxin); **NEVER** harvest from arsenic/heavy-metal-polluted or industrial runoff water; blanch/cook shoots from open ponds to neutralize *Fasciolopsis buski* cysts | Verify clean potable water source for fresh raw dips[^pmc-atabaki-arsenic][^pmc-fasciolopsis-review] |
| **Sources & Gaps** | Strong primary botany, nodulation, nutrition, arsenic phytoremediation, and Australian biosecurity law; missing verified minimum water temperature (°C) threshold for cold dormancy/dieback and North American US state restriction mapping | Detailed gap table in [Water mimosa research](../sources/water-mimosa-research.md) |

## Botanical Identity and Lookalike Separation

<a id="wm-aquatic-identity-vs-mimosa-pudica"></a>
Edible water mimosa (*Neptunia oleracea*) is an unarmed, yellow-flowered tropical aquatic legume whose floating stems develop thick white spongy aerenchyma and fibrous nodal roots in standing water; it must be strictly distinguished from terrestrial *Mimosa pudica* (prickly stems, pink flowers, toxic L-mimosine) and closely related *Neptunia plena* (extrafloral petiole gland and 8-20 seeds per pod vs. 4-8 in *N. oleracea*)[^usda-grin-neptunia][^weeds-aus-neptunia][^duke-mimosa-pudica][^cornell-mimosine][^pmc-mimosine-toxicity].

| Morphological Trait | Edible Water Mimosa (*Neptunia oleracea*) | Related Semi-Aquatic Lookalike (*Neptunia plena*) | Toxic Terrestrial Weed (*Mimosa pudica*) |
|---|---|---|---|
| **Stem armament & hairs** | Smooth, unarmed, prostrate floating stems up to 1.5 m long | Unarmed floating/prostrate aquatic stems | Prickly, bristly stems with sensory trichomes |
| **Floating spongy aerenchyma** | Thick white spongy tissue between nodes when floating | Forms spongy aerenchyma in standing water | Absent (strictly terrestrial) |
| **Petiole extrafloral gland** | Absent between or below lowest pinnae pair | Gland present just below or between lowest pinnae pair | Nectar gland lacking; thorny petioles |
| **Flower head & seed count** | Yellow globose head (30–50 flowers); flat pod with **4–8** seeds | Yellow flower head; flat pod with **8–20** seeds | Pink/lavender round fluffy heads |
| **Food-safety status** | Edible crisp young shoots (when grown in clean water) | Regulated invasive lookalike; avoid unverified confusion | **Toxic** L-mimosine non-protein amino acid (do not eat) |

## Aquatic Growth Form, Symbiosis, and Biosecurity

<a id="wm-floating-aerenchyma-and-n2-fixation"></a>
Floating stems of *Neptunia oleracea* rely on shallow calm freshwater to develop spongy buoyant white aerenchyma and symbiotic nitrogen-fixing root nodules (associated with *Devosia neptuniae*); when stranded on dry soil, plants revert to a non-spongy terrestrial form with a woody taproot and smaller leaves[^nparks-water-mimosa][^weeds-aus-neptunia][^pmc-devosia-symbiosis][^fao-mimosa-rice].

<a id="wm-biosecurity-containment"></a>
Where permitted, cultivate water mimosa only in hydrologically isolated lined tubs, tanks, or closed ponds with zero overflow connection to streams, drains, or wetlands, and verify local biosecurity laws before acquiring propagules because escaped stem fragments form dense floating mats that block waterways, lower dissolved oxygen, and stimulate algal blooms via fixed nitrogen release (prohibited/restricted in Queensland and New South Wales, Australia)[^qld-biosecurity-mimosa][^nsw-weedwise-mimosa].

## Food-Safety and Water-Quality Safeguards

<a id="wm-metal-and-parasite-sanitation"></a>
Grow and harvest culinary water mimosa shoots exclusively in unpolluted freshwater free of industrial effluent or livestock runoff, and blanch or stir-fry pond-grown shoots rather than eating them raw: *N. oleracea* bioaccumulates dissolved heavy metals such as arsenic in its tissues, and raw wetland stems from snail-inhabited stagnant water can transmit encysted *Fasciolopsis buski* intestinal fluke metacercariae[^pmc-atabaki-arsenic][^pmc-fasciolopsis-review][^pmc-zakaria-nutrition].

For step-by-step pond/container setup, follow [Establish water mimosa](../procedures/establish-water-mimosa.md); for harvest timing, clean snapping above nodes, and postharvest preparation, follow [Harvest water mimosa](../procedures/harvest-water-mimosa.md).

[^usda-grin-neptunia]: USDA-ARS GRIN-Global Taxon #25212 (*Neptunia oleracea* Lour.) — https://npgsweb.ars-grin.gov/gringlobal/taxon/taxonomydetail?id=25212
[^nparks-water-mimosa]: Singapore NParks Flora & Fauna Web (*Neptunia oleracea*) — https://www.nparks.gov.sg/florafaunaweb/flora/4/8/4844
[^weeds-aus-neptunia]: Weeds of Australia Lucid Key Fact Sheet (*Neptunia oleracea* and *Neptunia plena*) — https://keyserver.lucidcentral.org/weeds/data/media/Html/neptunia_oleracea_and_neptunia_plena.htm
[^qld-biosecurity-mimosa]: Business Queensland Water mimosa restricted invasive plant profile — https://www.business.qld.gov.au/industries/farms-fishing-forestry/agriculture/biosecurity/plants/invasive/restricted/water-mimosa
[^nsw-weedwise-mimosa]: NSW DPI WeedWise Water mimosa (*Neptunia oleracea*, *N. plena*) — https://weeds.dpi.nsw.gov.au/Weed/Watermimosa
[^pmc-devosia-symbiosis]: Rivas et al. (2003), *Int. J. Syst. Evol. Microbiol.* / PMC129907 — https://pmc.ncbi.nlm.nih.gov/articles/PMC129907/
[^fao-mimosa-rice]: FAO Agroecology Rice-water mimosa intercropping study — https://www.fao.org/agroecology/in-action/detail/effects-of-rice-and-water-mimosa-inter-cropping-on-crop-yield-nitrogen-uptake-and-soil-nitrogen-content/en
[^pmc-zakaria-nutrition]: Zakaria et al. (2023), *PeerJ* / PMC10348304 — https://pmc.ncbi.nlm.nih.gov/articles/PMC10348304/
[^pmc-atabaki-arsenic]: Atabaki et al. (2020), *Int. J. Environ. Res. Public Health* / PMC7694506 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7694506/
[^duke-mimosa-pudica]: Sarah P. Duke Gardens Sensitive Plant (*Mimosa pudica*) profile — https://gardens.duke.edu/garden-talk/sensitive-plant/
[^cornell-mimosine]: Cornell University Poisonous Plants *Mimosa pudica* FAQ — https://poisonousplants.ansci.cornell.edu/php/plants.php?action=faqs&num=151
[^pmc-mimosine-toxicity]: PMC12791080 (2025) Systemic toxicity of L-mimosine in rabbits — https://pmc.ncbi.nlm.nih.gov/articles/PMC12791080/
[^pmc-fasciolopsis-review]: Wu et al. (2020), *Am. J. Trop. Med. Hyg.* / PMC7695077 — https://pmc.ncbi.nlm.nih.gov/articles/PMC7695077/
