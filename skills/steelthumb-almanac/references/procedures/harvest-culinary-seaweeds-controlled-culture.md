---
title: 'Harvest, diagnose & process culinary seaweeds safely'
type: Procedure
status: draft
description: Vegetative and seasonal harvesting, symptom diagnostics across tanks and longlines, water-blanching iodine reduction in sugar kelp, heavy-metal lot testing, and Vibrio/Bacillus/HAB food-safety controls.
sources:
- id: psrf_kelp
  title: 'Kelp Cultivation Handbook: Nursery and Seed Spool Preparation'
  author: Puget Sound Restoration Fund / Ocean Approved / CT Sea Grant
  year: 2023
  type: extension-manual
  resource: 'https://restorationfund.org/wp-content/uploads/2023/02/Binder2_PSRF-Kelp-Manual.pdf'
- id: maine_seagrant
  title: '2025 Aquaculture Fact Sheets: Kelp Farming'
  author: Maine Sea Grant
  year: 2025
  type: extension-fact-sheet
  resource: 'https://seagrant.umaine.edu/focus-areas/fisheries-and-aquaculture/2025-aquaculture-fact-sheets/'
- id: robles_ulva
  title: 'Biomass Productivity and Photosynthetic Activity in Ulva compressa (Chlorophyta) in Raceway Photobioreactors Under Stress Conditions'
  author: V. Robles-Carnero et al.
  year: 2024
  type: peer-reviewed-paper
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC11548550/'
- id: stedt_palmaria
  title: 'From waste to value: cultivating Palmaria palmata in liquid seafood side stream enhances its growth and nutritional composition'
  author: K. Stedt et al.
  year: 2025
  type: peer-reviewed-paper
  resource: 'https://research.chalmers.se/publication/549103/file/549103_Fulltext.pdf'
- id: nielsen_iodine
  title: 'Reducing the High Iodine Content of Saccharina latissima and Improving the Profile of Other Valuable Compounds by Water Blanching'
  author: C. W. Nielsen et al.
  year: 2020
  type: peer-reviewed-paper
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7278854/'
- id: shaughnessy_metals
  title: 'Evidence of elevated heavy metals concentrations in wild and farmed sugar kelp (Saccharina latissima) in New England'
  author: B. K. Shaughnessy, M. R. Jackson & J. E. K. Byrnes
  year: 2023
  type: peer-reviewed-paper
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC10582040/'
- id: roleda_iodine
  title: 'Iodine content in bulk biomass of wild-harvested and cultivated edible seaweeds: Inherent variations determine species-specific daily allowable consumption'
  author: M. Y. Roleda et al.
  year: 2018
  type: institutional-publication-summary
  resource: 'https://research.universityofgalway.ie/en/publications/iodine-content-in-bulk-biomass-of-wild-harvested-and-cultivated-e-3/'
- id: temanord_safety
  title: 'Seaweed in the Nordic countries: Food safety aspects'
  author: Nordic Council of Ministers (TemaNord 2022-564)
  year: 2022
  type: risk-assessment-report
  resource: 'https://pub.norden.org/temanord2022-564/temanord2022-564.pdf'
- id: fsai_safety
  title: 'Safety Considerations of Seaweed and Seaweed-Derived Foods Available on the Irish Market'
  author: Food Safety Authority of Ireland (FSAI)
  year: 2020
  type: risk-assessment-report
  resource: 'https://www.fsai.ie/getmedia/ab05b59a-786a-400c-9ed2-2e3ebbc04c72/safety-considerations-of-seaweed-and-seaweed-derived-foods-available-on-the-irish-market-(1).pdf?ext=.pdf'
- id: bell_vibrio
  title: 'Vibrio parahaemolyticus and related Vibrio hazards in coastal waters'
  author: D. Bell & N. Bott (et al.)
  year: 2021
  type: peer-reviewed-review
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8352540/'
- id: fao_seaweed
  title: 'A guide to the seaweed industry — Chapter 8: Seaweeds used as human food'
  author: D. J. McHugh (FAO Fisheries Technical Paper 441)
  year: 2003
  type: institutional-manual
  resource: 'https://www.fao.org/4/y4765e/y4765e0b.htm'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/culinary-seaweeds-controlled-culture.md
  claims:
  - id: claim-seaweed-diagnostics-disorders
    kind: recommendation
    statement: 'Diagnose tank and longline problems by tissue and water signals: hyposaline bleaching (7.5 PSU in Palmaria), noon dynamic photoinhibition at low Ulva density (<1.0 kg FW m-2) coupled with pH > 9, nursery diatom/ciliate films (GeO2 + media swap), and late-spring bryozoan Membranipora membranacea or filamentous epiphytes on kelp blades that accelerate fouling and elevate Cd and inorganic arsenic.'
    evidence:
    - source_id: stedt_palmaria
      relation: supports
      locator: 'Sec. 3.1.1: 7.5 PSU bleaching & negative SGR'
    - source_id: robles_ulva
      relation: supports
      locator: 'Abstract & Results: noon photoinhibition at pH > 9 alleviated at 1.0 kg FW m-2'
    - source_id: psrf_kelp
      relation: supports
      locator: 'Page 15 & Supplies: GeO2 diatom mitigation'
    - source_id: temanord_safety
      relation: supports
      locator: 'Biofouling section: Membranipora Cd & filamentous algae iAs spike'
  - id: claim-seaweed-blanching-iodine-reduction
    kind: recommendation
    statement: 'Water-blanch raw harvested Saccharina latissima at 45 to 80 °C for 30 to 300 s (e.g. 80 °C for 120 s drops mean iodine from 4,605 to 293 mg/kg DW) or soak in 32 °C water for 1 to 6 h (84-88% loss) and discard soak/blanch effluent to comply with safe dietary intake and France 2,000 mg/kg DW guidance while improving essential amino-acid and PUFA ratios.'
    quantity:
      property: kelp_blanch_temperature
      min: 45
      max: 80
      unit: C
    evidence:
    - source_id: nielsen_iodine
      relation: supports
      locator: 'Abstract & Intro: >=45 °C >=30 s, 80 °C 120 s (4605 -> 293 mg/kg DW); 32 °C soak 84-88%'
    - source_id: roleda_iodine
      relation: supports
      locator: 'Abstract: 32 mg DW raw S. latissima = 150 µg RDI'
    - source_id: fsai_safety
      relation: supports
      locator: 'Sec. 5.1.1: washing/cooking reduces iodine'
  - id: claim-seaweed-metal-blanch-limits
    kind: descriptive
    statement: 'Standard freshwater washing and hot-water blanching do NOT reliably remove all accumulated heavy metals (particularly tightly bound cadmium), while oven/air drying increases mg/kg DW concentration proportionally; trim older heavy-metal-rich blade bases where indicated and run finished-lot ICP-MS assays for Cd, inorganic As, Pb, and Hg.'
    evidence:
    - source_id: fsai_safety
      relation: supports
      locator: 'Executive Summary & 5.1.2: washing/cooking reduces some but not all metals'
    - source_id: shaughnessy_metals
      relation: supports
      locator: 'Abstract & Table 3: Cd and As concentrate at blade base and dried samples'
    - source_id: temanord_safety
      relation: supports
      locator: Processing effects on Cd vs iodine
  - id: claim-seaweed-microbial-biotoxin-kainic
    kind: recommendation
    statement: 'Enforce biological safety controls before food distribution: respect harmful algal bloom (HAB) marine biotoxin closures against epiphytic dinoflagellates (Prorocentrum lima, Gambierdiscus, Vulcanodinium), maintain strict harvest cold chain to curb Vibrio parahaemolyticus (>50x higher at 20-29 °C vs 10-18 °C), continuously chill blanched or moist products (<4 °C) so heat-resistant Bacillus spores do not germinate, dry thoroughly if storing ambient, and monitor kainic acid in Palmaria palmata.'
    evidence:
    - source_id: fsai_safety
      relation: supports
      locator: 'Sec. 5.2.1 & 5.2.3: dinoflagellate biotoxins & Vibrio 20-29 °C >=50x'
    - source_id: bell_vibrio
      relation: supports
      locator: Estuarine warm-water Vibrio risk
    - source_id: temanord_safety
      relation: supports
      locator: 'Microbial & Biotoxin sections: Bacillus continuous chill; kainic acid <=500 mg/kg DW in dulse'
---

# Harvest, diagnose & process culinary seaweeds safely

This procedure applies to [Culinary seaweeds controlled culture](../crops/culinary-seaweeds-controlled-culture.md). Macroalgae deteriorate within hours once removed from cool aerated seawater and—unlike terrestrial leafy greens—concentrate marine halogens, coastal heavy metals, epiphytic dinoflagellate biotoxins, and marine bacteria unless strictly screened and processed.

## 1. Harvest timing & cutting method

- **Vegetative tank crops (*Ulva*, *Palmaria palmata*)**: Skim or clip excess fronds weekly to reset raceway stocking back to `0.6–1.0 kg FW m⁻²` (*Ulva*) or `2.0–2.5 g FW L⁻¹` (*Palmaria*). Leave basal/meristematic thallus margins intact so perennial tank stocks regenerate continuously without re-seeding[^robles_ulva][^stedt_palmaria][^fao_seaweed].
- **Seasonal coastal *Saccharina latissima* & *Pyropia***: Pull kelp longlines cleanly in **May–June** in cold-temperate waters **before** warming above `15–18 °C` triggers bryozoan fouling and tip erosion[^maine_seagrant]. Harvest *Pyropia* nets `2–3` times during cool winter–spring windows (`hand-picking` yields cleaner leaves than net-mower boats)[^fao_seaweed].
- **Fresh storage threshold**: Wet seaweed spoils rapidly—*Palmaria palmata* holds in clean running seawater for only a couple of days before degrading; sun-dry in thin layers within `6–8 h` or dehydrate/blanch-and-freeze within hours of landing[^fao_seaweed][^maine_seagrant].

## 2. Operational diagnostics matrix

<a id="claim-seaweed-diagnostics-disorders"></a>

| Observed Symptom | System & Cause | Diagnostic Check & Fix |
| --- | --- | --- |
| **Red *Palmaria* fronds turn pale/bleached and lose mass** | **Hyposaline shock** (`≤7.5 PSU` from excess freshwater make-up) or nutrient depletion[^stedt_palmaria]. | Check refractometer (`target 22.5–33 PSU`); verify `~40 µM NH4⁺` dosing and `11–16 °C` temperature[^stedt_palmaria]. |
| ***Ulva* Fv/Fm quantum yield dips sharply at solar noon + `pH > 9.0–9.5`** | **Dynamic noon photoinhibition & DIC drawdown** at low stocking density[^robles_ulva]. | Increase density toward `1.0 kg FW m⁻²` for 1-week self-shading acclimation or add `CO2`/shading cloth[^robles_ulva]. |
| **Brown slimy coating on kelp spools in nursery** | **Diatom/ciliate overgrowth** competing with microscopic sporophytes[^psrf_kelp]. | Inspect slide under microscope weekly; swap chilled sterile PES or f/2 media every `10–14 d` and dose `0.02–0.2 mL/L` saturated `GeO2`[^psrf_kelp]. |
| **Calcareous white crusts (*Membranipora*) or fuzzy red/brown fuzz on coastal kelp** | Late-spring **bryozoan & filamentous algal fouling** (elevates Cd and iAs!)[^temanord_safety]. | **Harvest cleanly and immediately** before May–June warming; segregate fouled biomass away from raw-food grades[^maine_seagrant][^temanord_safety]. |

## 3. Mandatory food-safety & postharvest processing controls

### Step A — Site, HAB biotoxin & blade-part segregation

<a id="claim-seaweed-metal-blanch-limits"></a>
<a id="claim-seaweed-microbial-biotoxin-kainic"></a>
- **Biotoxin screening**: Never harvest coastal longlines or nearshore tanks during harmful algal bloom (**HAB**) closures; opportunistic epiphytic dinoflagellates (*Prorocentrum lima*, *Gambierdiscus toxicus*, *Vulcanodinium rugosum*) adhere directly to kelp/red seaweed blades and deposit heat-stable diarrhetic/ciguatera/pinnatoxin compounds[^fsai_safety][^temanord_safety].
- **Basal kelp trimming & lot ICP-MS testing**: Because coastal *Saccharina latissima* concentrates cadmium and arsenic toward the **blade base** (with `88%` of dried farmed blade-base samples in New England exceeding EU `1 mg/kg` Cd feed limits even in permitted waters, while `iAs` stayed compliant)[^shaughnessy_metals], trim lower basal stipe-blade transition zones where warranted and test finished dried lots for **Cd, total & speciated inorganic As (`iAs`), Pb, and Hg**. Do not rely on washing or blanching to cleanse cadmium[^fsai_safety][^temanord_safety].

### Step B — Mandatory iodine reduction for *Saccharina latissima* (kelp)

<a id="claim-seaweed-blanching-iodine-reduction"></a>
- Raw sugar kelp carries **`~4,605 mg iodine/kg DW`** (up to `6,500 mg/kg DW`), far above France's `2,000 mg/kg DW` food cap and so dense that **`~32 mg` DW** fulfills the adult `150 µg/day` RDI while ordinary portions breach EFSA's `600 µg/day` tolerable upper intake[^nielsen_iodine][^roleda_iodine]. Protect consumers on **all** raw kelp intended for culinary eating:
  - **Hot-water blanching (preferred industrial protocol)**: Submerge fronds in freshwater at **`45–80 °C` for `30–300 s`** (**`80 °C` for `120 s` lowers iodine by ~`94%` to `293 mg/kg DW`** while preserving lipid quality, boosting omega-3:omega-6 and essential amino acid fractions)[^nielsen_iodine], OR
  - **Warm-water soak**: Steep at `32 °C` for `1–6 h` (`84–88%` iodine cut), **discarding all blanching/soaking water completely**[^nielsen_iodine][^fsai_safety]. Label species clearly and caution thyroid-sensitive, pregnant/breastfeeding consumers (`ANSES`)[^fsai_safety].

### Step C — Pathogen, spore-former & chemical-toxin cold chain

- ***Vibrio* control in fresh coastal harvests**: *Vibrio parahaemolyticus* counts on coastal macroalgae run **`≥50×` higher in warm water (`20–29 °C`)** than cold water (`10–18 °C`)[^fsai_safety][^bell_vibrio]. Chill fresh-eaten seaweeds immediately below `4 °C` in potable wash/iced storage, or heat/dry thoroughly (`Vibrio` is sensitive to cooking and low water activity)[^fsai_safety].
- ***Bacillus spp.* continuous cold chain after blanching**: Heat-resistant **spore-forming *Bacillus spp.*** survive mild blanching (`45–80 °C`) cleanly and outgrow rapidly in moist warm packages[^temanord_safety]. **Immediately quench blanched kelp in chilled potable water and freeze or keep continuously `<4 °C`** (or dry immediately to shelf-stable `<10–12%` moisture)[^temanord_safety].
- **Dulse *kainic acid* & shellfish allergens**: Monitor dried *Palmaria palmata* lots for neurotoxic **kainic acid** (variable concentrations up to `500 mg/kg DW` reported in Denmark)[^temanord_safety], and inspect co-farmed harvests for hitchhiking amphipods, snails, and bivalve/crustacean **allergens** during potable freshwater rinsing[^temanord_safety][^fsai_safety].

[^psrf_kelp]: Puget Sound Restoration Fund / Ocean Approved / CT Sea Grant (2023), *Kelp Cultivation Handbook*, https://restorationfund.org/wp-content/uploads/2023/02/Binder2_PSRF-Kelp-Manual.pdf
[^maine_seagrant]: Maine Sea Grant (2025), *2025 Aquaculture Fact Sheets: Kelp Farming*, https://seagrant.umaine.edu/focus-areas/fisheries-and-aquaculture/2025-aquaculture-fact-sheets/
[^robles_ulva]: Robles-Carnero, V. et al. (2024), *Biomass Productivity and Photosynthetic Activity in Ulva compressa in Raceway Photobioreactors Under Stress Conditions*, Plants, https://pmc.ncbi.nlm.nih.gov/articles/PMC11548550/
[^stedt_palmaria]: Stedt, K. et al. (2025), *Cultivating Palmaria palmata in liquid seafood side stream enhances its growth and nutritional composition*, Algal Research 92, https://research.chalmers.se/publication/549103/file/549103_Fulltext.pdf
[^nielsen_iodine]: Nielsen, C. W. et al. (2020), *Reducing the High Iodine Content of Saccharina latissima by Water Blanching*, Foods, https://pmc.ncbi.nlm.nih.gov/articles/PMC7278854/
[^shaughnessy_metals]: Shaughnessy, B. K., Jackson, M. R. & Byrnes, J. E. K. (2023), *Evidence of elevated heavy metals concentrations in wild and farmed sugar kelp in New England*, Sci. Rep., https://pmc.ncbi.nlm.nih.gov/articles/PMC10582040/
[^roleda_iodine]: Roleda, M. Y. et al. (2018), *Iodine content in bulk biomass of wild-harvested and cultivated edible seaweeds*, Food Chemistry 254, https://research.universityofgalway.ie/en/publications/iodine-content-in-bulk-biomass-of-wild-harvested-and-cultivated-e-3/
[^temanord_safety]: Nordic Council of Ministers (2022), *Seaweed in the Nordic countries: Food safety aspects*, TemaNord 2022:564, https://pub.norden.org/temanord2022-564/temanord2022-564.pdf
[^fsai_safety]: Food Safety Authority of Ireland (FSAI) (2020), *Safety Considerations of Seaweed and Seaweed-Derived Foods Available on the Irish Market*, https://www.fsai.ie/getmedia/ab05b59a-786a-400c-9ed2-2e3ebbc04c72/safety-considerations-of-seaweed-and-seaweed-derived-foods-available-on-the-irish-market-(1).pdf?ext=.pdf
[^bell_vibrio]: Bell, D. & Bott, N. (2021), *Vibrio parahaemolyticus and related Vibrio hazards in coastal waters*, Front. Microbiol., https://pmc.ncbi.nlm.nih.gov/articles/PMC8352540/
[^fao_seaweed]: McHugh, D. J. (2003), *A guide to the seaweed industry — Chapter 8: Seaweeds used as human food*, FAO Fisheries Technical Paper 441, https://www.fao.org/4/y4765e/y4765e0b.htm
