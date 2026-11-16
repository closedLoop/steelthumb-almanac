---
type: Crop
title: 'Sweet Woodruff: Crop Profile'
description: 'Galium odoratum (Rubiaceae) shade woodland groundcover, spread containment and Oregon invasiveness, melilotoside-to-coumarin release during wilting/drying, moldy dicoumarol risk, EFSA dosing limits, and anticoagulant precautions.'
status: draft
sources:
  - id: itis-woodruff
    title: 'ITIS Report: Galium odoratum (L.) Scop. (TSN 502715)'
    resource: https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=502715
  - id: uw-woodruff
    title: 'UW-Madison Horticulture Extension: Sweet Woodruff, Galium odorata'
    resource: https://hort.extension.wisc.edu/articles/sweet-woodruff-galium-odorata/
  - id: ncsu-woodruff
    title: 'NC State Extension Gardener Plant Toolbox: Galium odoratum'
    resource: https://plants.ces.ncsu.edu/plants/galium-odoratum/
  - id: cornell-woodruff
    title: 'Cornell Home Gardening Growing Guide: Sweet Woodruff (Galium odoratum)'
    resource: https://gardening.cornell.edu/homegardening/scenea6bc.html
  - id: pfaf-woodruff
    title: 'Plants For A Future: Galium odoratum'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Galium+odoratum
  - id: uw-lawn-groundcovers
    title: 'UW-Madison Horticulture Extension: Alternatives to Lawn — Groundcovers'
    resource: https://hort.extension.wisc.edu/articles/alternatives-to-lawn-groundcovers/
  - id: purdue-ho28
    title: 'Purdue Extension HO-28-W: Growing Herbs'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html
  - id: pmc-woodruff-coumarin
    title: 'Galium odoratum Chemistry, Melilotoside Hydrolysis to Coumarin, and Maibowle Safety (PMC13516820)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13516820/fullTextXML
  - id: pmc-coumarin-tdi
    title: 'Coumarin Hepatotoxicity, CYP2A6 Metabolism, and EFSA Tolerable Daily Intake (PMC9509535)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9509535/fullTextXML
  - id: pmc-ruminant-coumarin
    title: 'Anaemia in Ruminants: Coumarin-Bearing Plants and Hemorrhagic Risk (PMC9495094)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9495094/
  - id: pmc-dicoumarol-mold
    title: 'Dicoumarol Formation in Spoiled Coumarin Plants and Hemorrhage (PMC1680139)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC1680139/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  claims:
    - id: rubiaceae-whorled-identity
      kind: descriptive
      statement: 'Sweet woodruff is Galium odoratum (L.) Scop. (syn. Asperula odorata L., TSN 502715) in the madder/coffee family Rubiaceae—not a Lamiaceae mint—forming 6-12 in tall spreading shade mats with whorls of 6-8 lance-shaped leaves and starry 4-petaled white spring flowers.'
      quantity:
        property: mature_plant_height
        unit: in
        min: 6
        max: 12
      evidence:
        - source_id: itis-woodruff
          relation: supports
          locator: TSN 502715 Rubiaceae accepted classification and Asperula odorata synonym
        - source_id: ncsu-woodruff
          relation: supports
          locator: Dimensions (0.5-1 ft tall, 1-2 ft spread) and whorled leaf/4-petal morphology
        - source_id: uw-woodruff
          relation: supports
          locator: Foliage whorls of 6-8 leaves, starry spring blooms, burred fruit
    - id: woodland-shade-and-ph-tolerance
      kind: descriptive
      statement: 'Plants thrive in partial to deep shade (tolerating black walnut juglone) on moist humus-rich soil across USDA Zones 4a-9b (to -25 C), yet burn in hot full sun, go dormant in dry spells, and span Acid (<6.0) to calcareous pH 4.3-8.3 preferences across sources.'
      evidence:
        - source_id: uw-woodruff
          relation: supports
          locator: Shade, humus-rich moisture, juglone tolerance, sun scorch, Zones 4a-9b
        - source_id: uw-lawn-groundcovers
          relation: supports
          locator: Heavy tree shade survival and low foot-traffic resilience
        - source_id: ncsu-woodruff
          relation: supports
          locator: Acid <6.0 preference and summer drought dormancy
        - source_id: cornell-woodruff
          relation: qualifies
          locator: pH 4.3-8.3 broad tolerance with slight-acid preference
        - source_id: pfaf-woodruff
          relation: contradicts
          locator: Calcareous preference and aversion to very acid soils
    - id: aggressive-spread-containment
      kind: recommendation
      statement: 'Contain vigorous rhizomatous and burr-seeded spread (rated invasive in Oregon) using physical root barriers, deciduous tree islands, high rotary mowing, or complete fork-loosening of soil because brittle stems snap off when pulled, leaving live underground rhizomes.'
      evidence:
        - source_id: uw-woodruff
          relation: supports
          locator: Oregon invasiveness, creeping rhizome rate, and brittle snap-off pulling failure
        - source_id: ncsu-woodruff
          relation: supports
          locator: Physical edging, bed confinement, and high rotary mowing containment
    - id: wilting-releases-free-coumarin
      kind: descriptive
      statement: 'Fresh intact Galium odoratum foliage is nearly scentless because coumarin is stored as bound cis- and trans-melilotoside glycosides; cellular disruption from wilting, bruising, or drying enzymatically liberates sweet hay-scented free coumarin.'
      evidence:
        - source_id: pmc-woodruff-coumarin
          relation: supports
          locator: Melilotoside glycosidase hydrolysis and lactonization during wilting/drying, ~0.05% EO
        - source_id: uw-woodruff
          relation: supports
          locator: Vanillin/coumarin scent development upon drying and wilting
    - id: rapid-mold-free-drying-prevents-dicoumarol
      kind: recommendation
      statement: 'Dry wilted shoots rapidly in thin dark-ventilated layers and discard any musty, damp, or moldy herb because fungal spoilage of coumarin-bearing plants generates hemorrhagic vitamin-K-antagonist dicoumarol.'
      evidence:
        - source_id: pmc-dicoumarol-mold
          relation: supports
          locator: Microbial conversion of plant coumarins to dicoumarol during damp spoilage
        - source_id: pmc-ruminant-coumarin
          relation: supports
          locator: Listing of Galium odoratum among coumarin plants causing vitamin-K-antagonist hemorrhage
        - source_id: purdue-ho28
          relation: supports
          locator: Rapid airy shaded drying and no fresh-herb-in-oil storage
    - id: coumarin-tdi-and-anticoagulant-caution
      kind: recommendation
      statement: 'Keep Maibowle and tisane dosing light and occasional within the EFSA Tolerable Daily Intake of 0.1 mg coumarin/kg body weight/day (~6 mg/day for a 60 kg adult), and avoid sweet woodruff with anticoagulant drugs, liver disease, or pregnancy—noting that pure simple coumarin is chemically distinct from 4-hydroxycoumarin warfarin while extension and clinical literature still flag blood-thinning and overdose risks.'
      quantity:
        property: efsa_coumarin_tdi
        unit: mg/kg_bw/day
        value: 0.1
      evidence:
        - source_id: pmc-woodruff-coumarin
          relation: supports
          locator: EFSA 0.1 mg/kg bw/day TDI, EU Reg 1334/2008, and simple coumarin vs 4-hydroxycoumarin distinction
        - source_id: pmc-coumarin-tdi
          relation: supports
          locator: Dog 10 mg/kg/day NOAEL / 100 TDI, CYP2A6 vs CYP1A2/2E1 hepatotoxicity, FDA direct-additive ban
        - source_id: ncsu-woodruff
          relation: qualifies
          locator: Warning that large flower/plant intake can cause blood-thinning effects
        - source_id: pfaf-woodruff
          relation: supports
          locator: High-dose headache/dizziness toxicity warning
---

# Sweet Woodruff (*Galium odoratum*)

**Sweet woodruff** (*Galium odoratum* (L.) Scop., syn. *Asperula odorata* L.) is a trailing shade-loving woodland perennial celebrated for starry spring white flower sprays and the classic sweet mowed-hay, vanilla aroma released only when its leaves wilt or dry—traditionally steeped lightly into German *Maiwein* (*Maibowle*) and tisanes.[^itis-woodruff][^uw-woodruff][^pmc-woodruff-coumarin]

## Botanical identity: Rubiaceae (not a mint)

<a id="rubiaceae-whorled-identity"></a>Although grouped in herb gardens near mint-family crops by culinary beverage use and squarish stems, *Galium odoratum* belongs to **Rubiaceae** (the coffee and madder family), **not Lamiaceae**.[^itis-woodruff] Tell them apart on sight: true mints (*Agastache*, *Monarda*, *Hyssopus*) carry opposite pairs of two leaves per node, whereas sweet woodruff produces **star-like whorls of `6–8` narrow dark green lance-shaped leaves** spaced along prostrate-to-upright `6–12 in` (`~20 cm`) stems, topped in May by flat cymes of tiny four-petaled white blooms followed by hooked-bristle burrs.[^uw-woodruff][^ncsu-woodruff][^cornell-woodruff]

## Quick reference

| Topic | Operational Summary |
| --- | --- |
| **Material** | *Galium odoratum* (syn. *Asperula odorata*, Rubiaceae); whorled woodland groundcover with no close edible lookalikes in the mint genus.[^itis-woodruff][^uw-woodruff] |
| **Site, Soil & pH** | Part shade to dense tree shade (tolerates black walnut juglone); hardy Zones `4a–9b` (down to `-25 °C` / Zones `3–4` under snow). Moist humus-rich well-drained soil; tolerates clay and wide `pH 4.3–8.3` (see acid vs calcareous conflict below).[^uw-woodruff][^cornell-woodruff][^pfaf-woodruff] |
| **Planting & Spacing** | Divide creeping mats in spring or early autumn and set **`~12 in` (`1 ft`) apart** in leaf-mold shade; sow fresh July–August seed immediately (dried seed requires cold stratification).[^cornell-woodruff][^pfaf-woodruff] |
| **Care & Containment** | Keep moist through summer droughts to prevent browning/dormancy; **contain spread** actively (considered invasive in Oregon). Do not hand-pull brittle stems—loosen soil to extract intact rhizomes, edge beds, or mow borders high.[^uw-woodruff][^ncsu-woodruff] |
| **Diagnostics** | Crisp bleached edges -> excess full hot sun (move to shade). Premature browning collapse -> dry root stress (deep water; usually resprouts in cool moist autumn). Snap-off regrowth after weeding -> residual live rhizomes left beneath broken brittle shoots.[^uw-woodruff][^ncsu-woodruff][^cornell-woodruff] |
| **Harvest & Prep** | Cut clean leafy spring stems just before/at bloom; **wilt or rapid-dry in thin shaded airflow** so endogenous glycosidases convert odorless melilotosides to sweet **coumarin**; **discard damp/moldy leaf** (*dicoumarol* hazard).[^pmc-woodruff-coumarin][^pmc-dicoumarol-mold][^purdue-ho28] |
| **Safety & Toxins** | Respect **EFSA coumarin TDI `0.1 mg/kg bw/day`** (`~6 mg/day` for `60 kg` adult). **Use sparing culinary/tisane doses only**; avoid with **prescription anticoagulants (warfarin)**, **liver disease**, or **pregnancy**, and avoid excess doses (headache/hepatotoxicity).[^pmc-woodruff-coumarin][^pmc-coumarin-tdi][^ncsu-woodruff][^pfaf-woodruff] |
| **Related Guides** | [Establish & contain sweet woodruff](../procedures/establish-sweet-woodruff.md) · [Harvest, wilt & dose safely](../procedures/harvest-sweet-woodruff.md) · [Source notes](../sources/sweet-woodruff-research.md) |

## Woodland culture, pH disagreements, and spread containment

<a id="woodland-shade-and-ph-tolerance"></a>Sweet woodruff outperforms turf grass beneath shallow-rooted maple, oak, and even **black walnut (*Juglans*) canopies** because it endures both deep dryish tree shade and walnut juglone toxicity (`uw-woodruff`, `uw-lawn-groundcovers`), though it collapses under heavy foot traffic and scorches in bright afternoon sun.[^uw-woodruff][^uw-lawn-groundcovers][^ncsu-woodruff] During prolonged summer drought it shuts down into browning dormancy and rebounds when cool rains return.[^uw-woodruff][^cornell-woodruff] Regional pH guidance genuinely disagrees and is preserved here without forcing a midpoint: NC State lists `Acid (<6.0)` and Cornell describes a slightly acidic preference across `pH 4.3–8.3`, whereas European PFAF notes *G. odoratum* thrives on moist **calcareous** woodland mull and dislikes strongly acid soils—implying humus moisture and shade matter more than hitting an exact pH point.[^ncsu-woodruff][^cornell-woodruff][^pfaf-woodruff]

<a id="aggressive-spread-containment"></a>Because slender underground rhizomes race outward in damp leaf mold and hooked fruit catch on fur and tools, *Galium odoratum* is **classified invasive in Oregon** and readily escapes unedged forest borders.[^uw-woodruff] Slow heavy competition by edging planting pockets beneath bounded tree rings, relying on denser shade/clay where growth moderates, or mowing creeping runners cleanly off lawn edges with a **rotary mower set high** (`ncsu-woodruff`).[^ncsu-woodruff] Never try to weed an unwanted patch solely by tugging stems—brittle shoots break cleanly at soil level leaving live rhizomes behind—instead lift the soil matrix thoroughly with a garden fork to extract whole white-orange root runners.[^uw-woodruff]

## Wilting coumarin chemistry, mold risk, and dosing limits

<a id="wilting-releases-free-coumarin"></a>Growing sweet woodruff leaves carry very little vanilla-hay scent on the living plant because the aromatic molecule stays sequestered inside vacuoles as non-volatile glycosides (**cis- and trans-melilotoside**).[^pmc-woodruff-coumarin] Once sprigs are **cut, wilted, bruised, or air-dried**, lost cellular integrity brings plant beta-glucosidase enzymes into contact with melilotosides, cleaving glucose and spontaneously closing the lactone ring into free **coumarin** alongside tiny essential-oil fractions (`~0.05%`).[^pmc-woodruff-coumarin][^uw-woodruff]

<a id="rapid-mold-free-drying-prevents-dicoumarol"></a>**Rapid clean drying is non-negotiable**: drying conditions alter final melilotoside-to-coumarin conversion (`pmc-woodruff-coumarin`), whereas **slow damp curing or fungal molding** on coumarin-containing herbs converts harmless free coumarin into **dicoumarol**, an irreversible vitamin-K-antagonist hemorrhage toxin documented across spoiled *Melilotus* and flagged for *Galium odoratum* (`pmc-dicoumarol-mold`, `pmc-ruminant-coumarin`).[^pmc-woodruff-coumarin][^pmc-dicoumarol-mold][^pmc-ruminant-coumarin] Dry clean stems swiftly in shallow shaded screen layers (`purdue-ho28`), never bundle soaking-wet foliage tightly, discard any darkened or musty sprigs immediately, and never bottle fresh sprigs in room-temperature oil.[^purdue-ho28][^pmc-dicoumarol-mold]

<a id="coumarin-tdi-and-anticoagulant-caution"></a>**Dosing ceiling and drug interactions**:
- **EFSA TDI (`0.1 mg/kg bw/day`)**: Regulators set an adult-equivalent Tolerable Daily Intake of **`~6 mg/day` for a `60 kg` adult** (dog hepatotoxicity NOAEL `10 mg/kg/day` ÷ `100` safety factor), because people with reduced **CYP2A6** detoxification shunt more coumarin through **CYP1A2 / CYP2E1** into liver-injuring 3,4-epoxide metabolites (`pmc-coumarin-tdi`, `pmc-woodruff-coumarin`).[^pmc-coumarin-tdi][^pmc-woodruff-coumarin] Isolated coumarin is banned as a direct food additive by the US FDA (`pmc-coumarin-tdi`), and EU Regulation 1334/2008 limits coumarin-rich herbs in commercial foods (`pmc-woodruff-coumarin`), while PFAF records headache and dizziness from high herb intake.[^pmc-coumarin-tdi][^pmc-woodruff-coumarin][^pfaf-woodruff]
- **Anticoagulant drug caution**: Biochemical reviews (`PMC13516820`) highlight that pure simple coumarin lacks the 4-hydroxycoumarin ring needed for direct vitamin-K blockade like warfarin or mold-formed dicoumarol; **nonetheless**, NC State Extension explicitly warns *"Flowers can have a blood-thinning effect if eaten in large amounts"* and veterinary/toxicology references group *G. odoratum* alongside hemorrhagic coumarin plants.[^pmc-woodruff-coumarin][^ncsu-woodruff][^pmc-ruminant-coumarin] Keep home *Maibowle* and infusion soaking brief and sporadic (small garnish amounts only), and **avoid sweet woodruff completely alongside prescription anticoagulants (e.g., warfarin), antiplatelet therapy, hepatic impairment, or pregnancy**.[^pmc-woodruff-coumarin][^pmc-coumarin-tdi][^ncsu-woodruff]

## Sources and references

[^itis-woodruff]: ITIS Report: *Galium odoratum* (L.) Scop. (TSN 502715) — <https://www.itis.gov/servlet/SingleRpt/SingleRpt?search_topic=TSN&search_value=502715>
[^uw-woodruff]: UW-Madison Horticulture Extension: Sweet Woodruff, *Galium odorata* — <https://hort.extension.wisc.edu/articles/sweet-woodruff-galium-odorata/>
[^ncsu-woodruff]: NC State Extension Gardener Plant Toolbox: *Galium odoratum* — <https://plants.ces.ncsu.edu/plants/galium-odoratum/>
[^cornell-woodruff]: Cornell Home Gardening Growing Guide: Sweet Woodruff (*Galium odoratum*) — <https://gardening.cornell.edu/homegardening/scenea6bc.html>
[^pfaf-woodruff]: Plants For A Future: *Galium odoratum* — <https://pfaf.org/user/Plant.aspx?LatinName=Galium+odoratum>
[^uw-lawn-groundcovers]: UW-Madison Horticulture Extension: Alternatives to Lawn — Groundcovers — <https://hort.extension.wisc.edu/articles/alternatives-to-lawn-groundcovers/>
[^purdue-ho28]: Purdue Extension HO-28-W: Growing Herbs — <https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html>
[^pmc-woodruff-coumarin]: *Galium odoratum* Chemistry, Melilotoside Hydrolysis to Coumarin, and *Maibowle* Safety (PMC13516820) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13516820/fullTextXML>
[^pmc-coumarin-tdi]: Coumarin Hepatotoxicity, CYP2A6 Metabolism, and EFSA Tolerable Daily Intake (PMC9509535) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9509535/fullTextXML>
[^pmc-ruminant-coumarin]: Anaemia in Ruminants: Coumarin-Bearing Plants and Hemorrhagic Risk (PMC9495094) — <https://pmc.ncbi.nlm.nih.gov/articles/PMC9495094/>
[^pmc-dicoumarol-mold]: Dicoumarol Formation in Spoiled Coumarin Plants and Hemorrhage (PMC1680139) — <https://pmc.ncbi.nlm.nih.gov/articles/PMC1680139/>
