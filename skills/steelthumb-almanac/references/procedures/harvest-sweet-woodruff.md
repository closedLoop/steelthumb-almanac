---
type: Procedure
title: 'Harvest, Wilt, Dry, and Dose Sweet Woodruff Safely'
description: 'Spring harvest and controlled wilting/drying of Galium odoratum to release aromatic coumarin from melilotoside without damp mold dicoumarol spoilage, plus EFSA dosing limits and anticoagulant precautions.'
status: draft
sources:
  - id: uw-woodruff
    title: 'UW-Madison Horticulture Extension: Sweet Woodruff, Galium odorata'
    resource: https://hort.extension.wisc.edu/articles/sweet-woodruff-galium-odorata/
  - id: ncsu-woodruff
    title: 'NC State Extension Gardener Plant Toolbox: Galium odoratum'
    resource: https://plants.ces.ncsu.edu/plants/galium-odoratum/
  - id: pfaf-woodruff
    title: 'Plants For A Future: Galium odoratum'
    resource: https://pfaf.org/user/Plant.aspx?LatinName=Galium+odoratum
  - id: purdue-ho28
    title: 'Purdue Extension HO-28-W: Growing Herbs'
    resource: https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html
  - id: pmc-woodruff-coumarin
    title: 'Galium odoratum Chemistry, Melilotoside Hydrolysis to Coumarin, and Maibowle Safety (PMC13516820)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13516820/fullTextXML
  - id: pmc-coumarin-tdi
    title: 'Coumarin Hepatotoxicity, CYP2A6 Metabolism, and EFSA Tolerable Daily Intake (PMC9509535)'
    resource: https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9509535/fullTextXML
  - id: pmc-dicoumarol-mold
    title: 'Dicoumarol Formation in Spoiled Coumarin Plants and Hemorrhage (PMC1680139)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC1680139/
  - id: pmc-ruminant-coumarin
    title: 'Anaemia in Ruminants: Coumarin-Bearing Plants and Hemorrhagic Risk (PMC9495094)'
    resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC9495094/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/sweet-woodruff.md
  claims:
    - id: spring-cut-and-wilting-activation
      kind: recommendation
      statement: 'Snip clean, pest-free leafy stems right before or as white spring blossoms open, then wilt for several hours or dry gently because glycosidase hydrolysis during cell wilting converts odorless melilotosides into sweet vanilla-hay coumarin.'
      evidence:
        - source_id: pmc-woodruff-coumarin
          relation: supports
          locator: Melilotoside cleavage during wilting and drying for Maibowle/tea aroma
        - source_id: uw-woodruff
          relation: supports
          locator: Spring harvest and drying fragrance release
    - id: fast-ventilated-drying-reject-mold
      kind: recommendation
      statement: 'Dry wilted shoots quickly on single-layer shaded mesh with brisk airflow (never packed wet in tight bundles or stored in room-temperature oil), and immediately discard any darkened or musty-smelling material to avoid toxic dicoumarol formation.'
      evidence:
        - source_id: pmc-dicoumarol-mold
          relation: supports
          locator: Fungal spoilage conversion of coumarins into hemorrhagic dicoumarol
        - source_id: pmc-ruminant-coumarin
          relation: supports
          locator: Galium odoratum inclusion among hemorrhagic vitamin-K-antagonist coumarin species
        - source_id: purdue-ho28
          relation: supports
          locator: Shaded ventilated single-layer/small-bundle drying and botulism-oil warning
    - id: moderate-dosing-within-efsa-tdi
      kind: recommendation
      statement: 'Brief-steep small garnish quantities rather than strong daily medicinal teas so exposure remains well below the EFSA coumarin Tolerable Daily Intake of 0.1 mg/kg body weight/day (~6 mg/day for a 60 kg adult).'
      quantity:
        property: efsa_coumarin_tdi
        unit: mg/kg_bw/day
        value: 0.1
      evidence:
        - source_id: pmc-woodruff-coumarin
          relation: supports
          locator: Maibowle preparation and EFSA 0.1 mg/kg bw/day TDI limit
        - source_id: pmc-coumarin-tdi
          relation: supports
          locator: CYP2A6 slow-metabolizer hepatotoxicity basis of 0.1 mg/kg/day TDI
        - source_id: pfaf-woodruff
          relation: supports
          locator: Headache and dizziness warning from high intake
    - id: anticoagulant-and-medical-exclusions
      kind: recommendation
      statement: 'Do not serve sweet woodruff wine or infusions to people taking prescription anticoagulants (such as warfarin), with liver disease, or during pregnancy, preserving both the biochemical simple-coumarin vs 4-hydroxycoumarin distinction and extension warnings against high-dose blood-thinning.'
      evidence:
        - source_id: ncsu-woodruff
          relation: supports
          locator: Blood-thinning caution on large flower/herb consumption
        - source_id: pmc-woodruff-coumarin
          relation: qualifies
          locator: Chemical separation between simple coumarin and 4-hydroxycoumarin warfarin drugs
        - source_id: pmc-coumarin-tdi
          relation: supports
          locator: Reversible hepatotoxicity caution in susceptible livers
---

# Harvest, Wilt, Dry, and Dose Sweet Woodruff Safely

Use this workflow to harvest [sweet woodruff](../crops/sweet-woodruff.md), release its signature vanilla-hay fragrance via controlled wilting without mold spoilage, and keep culinary coumarin exposure safely bounded.

## 1. Harvest clean stems and trigger coumarin aroma by wilting

<a id="spring-cut-and-wilting-activation"></a>1. **Pick dry pre-bloom to early-bloom shoots**: On a dry morning after dew evaporates, shear upright `4–6 in` whorled green tips right before or as starry white blossoms open (leaving basal runners to regenerate).[^uw-woodruff][^pmc-woodruff-coumarin][^purdue-ho28] Inspect closely and rinse off soil grit if stems grew near muddy mulch, patting bone-dry before curing.
2. **Why wilting matters before infusing**: Fresh undamaged leaves smell faintly grassy because coumarin is stored inside plant cells as odorless glycosides (**cis- and trans-melilotoside**).[^pmc-woodruff-coumarin] Spread cut stems in a clean single layer in shaded, breezy air to **wilt slightly (`several hours to 1 day`) before fresh *Maibowle* steeping**, or dry crisp—lost cell integrity enables endogenous glycosidases to cleave melilotosides and liberate sweet hay-scented free **coumarin**.[^pmc-woodruff-coumarin][^uw-woodruff]

## 2. Rapid drying and absolute mold exclusion (*dicoumarol* guard)

<a id="fast-ventilated-drying-reject-mold"></a>1. **Spread thin, dry fast in shade**: Dry remaining harvest on fine mesh screens or tiny loose sprigs hung in warm shaded ventilation (`purdue-ho28`), turning gently if layering exceeds one stem deep so ambient humidity cannot stall drying.[^purdue-ho28][^pmc-woodruff-coumarin] Drying speed and temperature measurably alter residual melilotoside vs free coumarin ratios.[^pmc-woodruff-coumarin]
2. **Zero tolerance for damp, dark, or musty leaf**: If any pile sweats, turns dark brown/slimy, or smells faintly musty/fermented, **discard the entire batch immediately**. Fungal spoilage converts harmless coumarins in *Galium odoratum* and sweet clover (*Melilotus*) into **dicoumarol**, an unpredictable vitamin-K-antagonist hemorrhage poison.[^pmc-dicoumarol-mold][^pmc-ruminant-coumarin] Store crisp, sweet-smelling dried herb inside dry dark glass jars—never preserve fresh wilted stems in culinary oil (*C. botulinum* risk).[^purdue-ho28]

## 3. Culinary dosing ceiling & anticoagulant drug precautions

<a id="moderate-dosing-within-efsa-tdi"></a>1. **Keep dosing moderate (`< 0.1 mg coumarin/kg bw/day`)**: EFSA limits coumarin exposure to **`0.1 mg/kg body weight/day`** (`~6 mg/day` for a `60 kg` adult) to protect against CYP1A2/CYP2E1 epoxide hepatotoxicity—especially elevated in people with lower CYP2A6 detoxification activity.[^pmc-coumarin-tdi][^pmc-woodruff-coumarin] Traditional *Maibowle* steeps just a **few small wilted sprigs briefly (`~15–30 minutes`)** in chilled white wine and removes the herb rather than boiling down concentrated medicinal decoctions; excessive intake triggers headache, nausea, or stupor (`pfaf-woodruff`), and purified coumarin is prohibited as a food additive in the US and restricted across EU foods.[^pmc-woodruff-coumarin][^pmc-coumarin-tdi][^pfaf-woodruff]

<a id="anticoagulant-and-medical-exclusions"></a>2. **Anticoagulant & medical exclusions**: While Kiel phytochemists highlight that un-spoiled **simple coumarin** differs structurally from 4-hydroxycoumarin anticoagulants (`warfarin`, `dicoumarol`), **NC State Extension warns that eating large amounts of flowers/herb exerts blood-thinning effects**, and undetectable minor spoilage or liver enzyme competition poses real risk.[^pmc-woodruff-coumarin][^ncsu-woodruff][^pmc-ruminant-coumarin] **Avoid sweet woodruff completely if taking warfarin or other anticoagulants/antiplatelets, during pregnancy, or with known liver disease.**[^pmc-coumarin-tdi][^ncsu-woodruff]

## Sources

[^uw-woodruff]: UW-Madison Horticulture Extension: Sweet Woodruff, *Galium odorata* — <https://hort.extension.wisc.edu/articles/sweet-woodruff-galium-odorata/>
[^ncsu-woodruff]: NC State Extension Gardener Plant Toolbox: *Galium odoratum* — <https://plants.ces.ncsu.edu/plants/galium-odoratum/>
[^pfaf-woodruff]: Plants For A Future: *Galium odoratum* — <https://pfaf.org/user/Plant.aspx?LatinName=Galium+odoratum>
[^purdue-ho28]: Purdue Extension HO-28-W: Growing Herbs — <https://ag.purdue.edu/department/hla/extension/extension-publications-library/ext-pubs/ho-28-w.html>
[^pmc-woodruff-coumarin]: *Galium odoratum* Chemistry, Melilotoside Hydrolysis to Coumarin, and *Maibowle* Safety (PMC13516820) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC13516820/fullTextXML>
[^pmc-coumarin-tdi]: Coumarin Hepatotoxicity, CYP2A6 Metabolism, and EFSA Tolerable Daily Intake (PMC9509535) — <https://www.ebi.ac.uk/europepmc/webservices/rest/PMC9509535/fullTextXML>
[^pmc-dicoumarol-mold]: Dicoumarol Formation in Spoiled Coumarin Plants and Hemorrhage (PMC1680139) — <https://pmc.ncbi.nlm.nih.gov/articles/PMC1680139/>
[^pmc-ruminant-coumarin]: Anaemia in Ruminants: Coumarin-Bearing Plants and Hemorrhagic Risk (PMC9495094) — <https://pmc.ncbi.nlm.nih.gov/articles/PMC9495094/>
