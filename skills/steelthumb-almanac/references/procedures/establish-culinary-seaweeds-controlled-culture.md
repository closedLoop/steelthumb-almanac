---
title: 'Establish culinary seaweeds in land tanks & marine nurseries'
type: Procedure
status: draft
description: Step-by-step establishment distinguishing land-based aerated tumble/recirculating Ulva and Palmaria seawater tanks from kelp spool nurseries, Pyropia conchocelis conditioning, and permitted coastal longlines.
sources:
- id: garcia_poza
  title: 'The Evolution Road of Seaweed Aquaculture: Cultivation Technologies and the Industry 4.0'
  author: S. García-Poza et al.
  year: 2020
  type: peer-reviewed-review
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC7560192/'
- id: psrf_kelp
  title: 'Kelp Cultivation Handbook: Nursery and Seed Spool Preparation'
  author: Puget Sound Restoration Fund / Ocean Approved / CT Sea Grant
  year: 2023
  type: extension-manual
  resource: 'https://restorationfund.org/wp-content/uploads/2023/02/Binder2_PSRF-Kelp-Manual.pdf'
- id: kim_whoi
  title: 'Opportunities, challenges and future directions of open-water seaweed aquaculture in the United States'
  author: J. K. Kim, M. S. Stekoll & C. Yarish
  year: 2019
  type: peer-reviewed-review
  resource: 'https://www2.whoi.edu/site/wp-content/uploads/sites/91/2020/04/Opportunities-challenges-and-future-directions-of-open-water-seaweed-aquaculture-in-the-United-States.pdf'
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
- id: mendoza_ulva
  title: 'Land-based drip-irrigated culture of Ulva compressa: The effect of culture platform design and nutrient concentration on biomass production and protein content'
  author: W. G. Mendoza et al.
  year: 2018
  type: peer-reviewed-paper
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6021086/'
- id: stedt_palmaria
  title: 'From waste to value: cultivating Palmaria palmata in liquid seafood side stream enhances its growth and nutritional composition'
  author: K. Stedt et al.
  year: 2025
  type: peer-reviewed-paper
  resource: 'https://research.chalmers.se/publication/549103/file/549103_Fulltext.pdf'
- id: vanderloos_co2
  title: 'Are non-CCM macroalgae threatened by ocean acidification or helped by CO2 enrichment?'
  author: L. M. van der Loos et al.
  year: 2019
  type: peer-reviewed-paper
  resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC6342131/'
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
  - id: claim-seaweed-ulva-tank-params
    kind: recommendation
    statement: 'In land-based Ulva raceways or aerated tumble tanks, stock thalli at 0.6 to 1.0 kg FW m-2 (using ~1.0 kg FW m-2 after a 1-week acclimation to curb midday photoinhibition under high outdoor irradiance), circulate with paddlewheels or bottom aeration, pulse balanced inorganic N:P (e.g. 150 µM NH4NO3 + 18 µM KH2PO4 three times weekly in zero-exchange raceways), or use vertical drip racks at 150 to 200 µmol photons m-2 s-1 to cut seawater demand by ~80%.'
    quantity:
      property: ulva_raceway_stocking_density
      min: 0.6
      max: 1.0
      unit: kg FW m-2
    evidence:
    - source_id: robles_ulva
      relation: supports
      locator: 'Abstract & Sec. 2.2-4.2: 0.6-1.0 kg FW m-2 in 3000 L raceway, 150 µM NH4NO3 + 18 µM KH2PO4'
    - source_id: mendoza_ulva
      relation: supports
      locator: 'Abstract: 150-200 µmol m-2 s-1 drip vs submerged tumble using 20% seawater'
  - id: claim-seaweed-palmaria-tank-params
    kind: recommendation
    statement: 'Establish vegetative Palmaria palmata in clean 0.2 µm-filtered chilled seawater (approx. 11 to 16 °C, bottom-aerated bubbling at 2.0 to 2.5 g FW L-1) adjusted to 22.5 PSU optimal salinity (never below ~15 PSU; 7.5 PSU induces bleaching and biomass loss), 180 µmol photons m-2 s-1 (16:8 L:D), and ~40 µM NH4+ supply, cleaning tanks every ~3 days during recirculated nutrient feeds.'
    quantity:
      property: palmaria_optimal_salinity
      value: 22.5
      unit: PSU
    evidence:
    - source_id: stedt_palmaria
      relation: supports
      locator: 'Abstract & Sec. 2.1-3.1: 22.5 PSU, 180 µmol m-2 s-1, 40 µM NH4+, 15.8 °C'
  - id: claim-seaweed-co2-ph-physiology
    kind: descriptive
    statement: 'Dense Ulva spp. possess strong bicarbonate carbon-concentrating mechanisms (CCMs) and keep photosynthesizing even as raceway pH exceeds 9, whereas obligate dissolved-CO2 red macroalgae (non-CCM species) and kelp nurseries benefit directly from regulated CO2 sparging to hold pH near 7.0 to 9.0.'
    quantity:
      property: kelp_nursery_ph_range
      min: 7.0
      max: 9.0
      unit: pH
    evidence:
    - source_id: robles_ulva
      relation: supports
      locator: 'Abstract & Intro: Ulva bicarbonate assimilation at pH > 9'
    - source_id: vanderloos_co2
      relation: supports
      locator: CCM vs non-CCM CO2 physiological response
    - source_id: psrf_kelp
      relation: supports
      locator: 'pH section: 7.0 to 9.0 with CO2 gas control'
  - id: claim-seaweed-kelp-nursery-longline
    kind: recommendation
    statement: 'For coastal Saccharina latissima farming, prepare leached #15/#18 nylon-twine PVC spools (72 h + 48 h distilled soak, 100-200 ppm chlorine sanitization), pool wild fertile sori from 10-20 local blades to protect genetic diversity, inoculate at 1,000-5,000 motile spores/mL at 10-12 °C in darkness for 24 h, grow 3-5 weeks under PES or Guillard f/2 media (changed every 10-14 d plus GeO2 against diatoms, 25-50 rising to 80-100 µmol m-2 s-1 on 12:12 L:D), and outplant onto permitted 1,000-1,500 ft longlines suspended 6-8 ft deep before May-June warming.'
    quantity:
      property: kelp_nursery_max_duration
      min: 3
      max: 5
      unit: weeks
    evidence:
    - source_id: psrf_kelp
      relation: supports
      locator: 'pp. 1-15: spool prep, 10-20 blades, 1-5k spores/mL at 10-12 °C, GeO2, <=5 wk'
    - source_id: maine_seagrant
      relation: supports
      locator: 'Kelp Farming: 1000-1500 ft longlines at 6-8 ft depth Nov-May/June'
  - id: claim-seaweed-pyropia-conchocelis
    kind: descriptive
    statement: 'Pyropia / Porphyra net aquaculture requires conditioning the shell-boring or free-living conchocelis sporophyte phase under warm long/vegetative cycles, inducing conchosporangia at ~20 °C under short 8:16 L:D days (~40 µmol m-2 s-1), and triggering mass conchospore release after ~10 days by cooling to 15 °C at 60-100 µmol m-2 s-1 and 12:12 L:D before outplanting seeded nets.'
    quantity:
      property: pyropia_release_trigger_temp
      value: 15
      unit: C
    evidence:
    - source_id: kim_whoi
      relation: supports
      locator: 'pp. 5-6: 20 °C / 8:16 induction; 15 °C / 12:12 / 60-100 µmol spore release'
---

# Establish culinary seaweeds in land tanks & marine nurseries

This procedure applies to [Culinary seaweeds controlled culture](../crops/culinary-seaweeds-controlled-culture.md). Never conflate terrestrial greenhouse hydroponics with macroalgae systems: seaweeds require marine ionic salinity, strong boundary-layer agitation (air tumbling or tidal flow) so fronds do not self-shade or stagnate, and strictly biosecure broodstock sourcing.

## 1. Pre-start permitting & system selection

- **Land-based tanks/greenhouses**: Closed recirculated raceways, aerated V-bottom tumble tanks, or drip-irrigation racks generally fall under land-based aquaculture or agricultural greenhouse permitting—avoiding multi-year coastal seabed leasing—provided saline discharge is treated or zero-exchanged cleanly[^mendoza_ulva][^robles_ulva]. Keep wild local strains within native watersheds unless closed containment is legally authorized.
- **Coastal marine farms**: Obtain state/national aquaculture leases, navigation markings, and municipal/sanitation water clearances **before** settling kelp spools or seeding *Pyropia* nets[^maine_seagrant]. Collect kelp fertile sori from **`10–20` geographically local parent blades** to safeguard native population genetics[^psrf_kelp].

## 2. Pathway A — Land-based aerated tank & raceway setup (*Ulva*, *Palmaria*)

### *Ulva* spp. (sea lettuce: raceways, tumble tanks & drip racks)

<a id="claim-seaweed-ulva-tank-params"></a>
- **Water & vessel geometry**: Fill UV/microfiltered natural seawater (`~30–35 PSU`) or balanced artificial seawater in shallow paddlewheel raceways (`~10 cm` depth, e.g., `3,000 L` / `30 m²`) or bottom-aerated cylindrical/V-tanks so blades roll continuously through the photic zone[^robles_ulva][^garcia_poza].
- **Stocking & acclimation**: Stock **`0.6–1.0 kg FW m⁻²`** (`~1.0 kg FW m⁻²` optimal outdoors once acclimated for `1 week`, using mutual self-shading to prevent midday photoinhibition under intense solar PAR)[^robles_ulva].
- **Nutrients & zero-exchange pulsing**: Where effluent discharge is restricted, maintain near-zero water exchange and pulse inorganic nutrients evenly—e.g. `150 µmol L⁻¹ NH4NO3` and `18 µmol L⁻¹ KH2PO4` three times weekly achieved `100%` uptake efficiency and `4.80% d⁻¹` SGR (`8.10 g DW m⁻² d⁻¹`)[^robles_ulva].
- **Water-sparing drip alternative**: Vertically oriented racks misted with recirculated fertilized seawater (`2× N:P:K`, `150–200 µmol photons m⁻² s⁻¹`, `12:12 L:D`) yield `3–9% d⁻¹` (`27% DW` protein) while consuming **`~20%`** of the seawater volume needed by submerged tumble tanks (vs `8–11% d⁻¹` in submerged controls)[^mendoza_ulva].

### *Palmaria palmata* (vegetative land-tank dulse)

<a id="claim-seaweed-palmaria-tank-params"></a>
- **Bypassing spore bottlenecks**: Stock clean, epiphyte-free marginal proliferations from perennial wild or mother thalli at **`2.0–2.5 g FW L⁻¹`** in continuously bottom-aerated tanks—eliminating difficult coastal tetraspore seeding[^stedt_palmaria].
- **Salinity & chill control**: Blend `0.2 µm`-filtered deep seawater with clean freshwater to hold **`22.5 PSU`** (range `22.5–33 PSU` works well; **never drop to `7.5 PSU`**, which bleaches fronds and kills growth) alongside cool water **`~11–16 °C`**[^stedt_palmaria].
- **Lighting & ammonium feeding**: Illuminate at **`180 µmol photons m⁻² s⁻¹`** (`16:8 L:D`) and maintain roughly **`40 µM NH4⁺`** using clean mineral fertilizer or food-grade marine side-streams; renew batch tank water and scrub biofilm every **`3 days`** during intensive semi-batch enrichment[^stedt_palmaria].

### Carbonate chemistry (`pH` / `CO2`) across green vs red/brown tanks

<a id="claim-seaweed-co2-ph-physiology"></a>
Vigorous daytime photosynthesis strips dissolved `CO2` and drives tank pH above `9.0`. *Ulva* possesses high-affinity carbonic-anhydrase **bicarbonate CCM** pathways that sustain productivity at `pH > 9`[^robles_ulva][^vanderloos_co2], whereas non-CCM red seaweeds and kelp nursery tanks lose carbon-fixation efficiency unless aerated briskly or sparged with controlled food-grade `CO2` gas to keep pH within **`7.0–9.0`** (typically `~7.8–8.3`)[^psrf_kelp][^vanderloos_co2].

## 3. Pathway B — Nursery seeding & coastal longlines (*Saccharina*, *Pyropia*)

### *Saccharina latissima* indoor seed-spool nursery (`3–5 weeks`) & ocean outplanting

<a id="claim-seaweed-kelp-nursery-longline"></a>
1. **Clean & leach twine spools**: Wind `#15` (`~300 ft`) or `#18` (`~230 ft`) nylon twine onto `3-inch Sch-40 PVC` sleeves (`13 inches` tall); soak in warm biodegradable soap (`1 h`), rinse `3×`, sanitize in `100–200 ppm` chlorine (`12 h`), air-dry, then **leach dyes/surfactants** for `72 h` (plus `48 h` recommended) in distilled freshwater baths before sodium carbonate wash and drying[^psrf_kelp].
2. **Release & settle zoospores**: Wipe `10–20` mature dark-brown wild sori clean, chill at `4–5 °C`, desiccate ~`4 h` until tissue leaves a brown spore print on paper towel, then immerse in chilled **`10 °C` sterile seawater** (`0.2 µm`/UV)[^psrf_kelp]. Count spore density and motility via hemocytometer and inoculate spools in chilled **`10–12 °C`** sterile seawater at **`1,000–5,000 motile spores/mL`** in total darkness for **`24 hours`**[^psrf_kelp].
3. **Incubate sporophytes (`≤5 weeks`)**: Transfer spools to aerated cold-room tanks (`~10 °C`) fed `10–20 mL/L` **Provasoli's Enriched Seawater (PES) or Guillard's f/2** (changed every `10–14 days`) plus `0.02–0.2 mL/L` saturated **germanium dioxide (`GeO2`)** if diatom blooms appear under microscopy[^psrf_kelp]. Ramp cool-white lighting from **`25–50 µmol photons m⁻² s⁻¹`** (weeks 1–2) to **`80–100 µmol photons m⁻² s⁻¹`** (weeks 3–4) on `12:12 L:D` while keeping airstones off direct twine contact[^psrf_kelp].
4. **Outplant before biofouling**: When germling blades reach visible `~1–2 mm` fuzz (weeks 3–5, avoiding prolonged nursery hold past `5 weeks`), unwind twine spirally onto **`1,000–1,500 ft` coastal longlines** suspended **`6–8 ft` below surface** during November–December for spring growth[^psrf_kelp][^maine_seagrant].

### *Pyropia* / *Porphyra* (laver/nori) shell-conchocelis trigger

<a id="claim-seaweed-pyropia-conchocelis"></a>
- Grow vegetative **conchocelis** filaments (in clean mollusk shells or free-living aerated flasks) under cool-moderate light; switch to **`~20 °C`**, short **`8:16 L:D`**, and low irradiance (`~40 µmol photons m⁻² s⁻¹`) to mature conchosporangia, then **drop temperature to `15 °C`** at **`12:12 L:D`** and **`60–100 µmol photons m⁻² s⁻¹`** to induce mass conchospore release after ~`10 days` onto `1.5 × 18 m` seeding nets before winter–spring coastal grow-out[^kim_whoi][^fao_seaweed].

[^psrf_kelp]: Puget Sound Restoration Fund / Ocean Approved / CT Sea Grant (2023), *Kelp Cultivation Handbook*, https://restorationfund.org/wp-content/uploads/2023/02/Binder2_PSRF-Kelp-Manual.pdf
[^kim_whoi]: Kim, J. K., Stekoll, M. S. & Yarish, C. (2019), *Opportunities, challenges and future directions of open-water seaweed aquaculture in the United States*, Phycologia 58(5), https://www2.whoi.edu/site/wp-content/uploads/sites/91/2020/04/Opportunities-challenges-and-future-directions-of-open-water-seaweed-aquaculture-in-the-United-States.pdf
[^maine_seagrant]: Maine Sea Grant (2025), *2025 Aquaculture Fact Sheets: Kelp Farming*, https://seagrant.umaine.edu/focus-areas/fisheries-and-aquaculture/2025-aquaculture-fact-sheets/
[^robles_ulva]: Robles-Carnero, V. et al. (2024), *Biomass Productivity and Photosynthetic Activity in Ulva compressa in Raceway Photobioreactors Under Stress Conditions*, Plants, https://pmc.ncbi.nlm.nih.gov/articles/PMC11548550/
[^mendoza_ulva]: Mendoza, W. G. et al. (2018), *Land-based drip-irrigated culture of Ulva compressa*, PLoS ONE, https://pmc.ncbi.nlm.nih.gov/articles/PMC6021086/
[^stedt_palmaria]: Stedt, K. et al. (2025), *Cultivating Palmaria palmata in liquid seafood side stream enhances its growth and nutritional composition*, Algal Research 92, https://research.chalmers.se/publication/549103/file/549103_Fulltext.pdf
[^vanderloos_co2]: van der Loos, L. M. et al. (2019), *Are non-CCM macroalgae threatened by ocean acidification or helped by CO2 enrichment?*, Front. Mar. Sci., https://pmc.ncbi.nlm.nih.gov/articles/PMC6342131/
[^fao_seaweed]: McHugh, D. J. (2003), *A guide to the seaweed industry — Chapter 8: Seaweeds used as human food*, FAO Fisheries Technical Paper 441, https://www.fao.org/4/y4765e/y4765e0b.htm
[^garcia_poza]: García-Poza, S. et al. (2020), *The Evolution Road of Seaweed Aquaculture: Cultivation Technologies and the Industry 4.0*, Int. J. Environ. Res. Public Health, https://pmc.ncbi.nlm.nih.gov/articles/PMC7560192/
