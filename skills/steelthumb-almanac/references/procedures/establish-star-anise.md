---
type: Procedure
title: Propagate and Establish Star Anise Trees
description: Voucher verification, 3-day recalcitrant seed handling or clonal cuttings/layering, nursery shade transition, acid humus-rich siting, and chlorosis/drainage diagnostics for Illicium verum.
status: draft
sources:
- id: icraf-illicium
  title: 'Orwa et al. (2009), Agroforestree Database Species Profile: Illicium verum Hook.f. (CIFOR-ICRAF PDF)'
  resource: https://apps.worldagroforestry.org/treedb/AFTPDFS/Illicium_verum.PDF
- id: prosea-illicium
  title: 'Vu Ngoc Lo, PROSEA Monograph: Illicium verum Hook.f. (Pl@ntUse)'
  resource: https://plantuse.plantnet.org/en/Illicium_verum_(PROSEA)
- id: ncsu-illicium-anisatum
  title: 'NC State Extension Gardener Plant Toolbox: Illicium anisatum (Poison Warning)'
  resource: https://plants.ces.ncsu.edu/plants/illicium-anisatum/
- id: pfaf-illicium
  title: 'Plants For A Future (PFAF): Illicium verum Hook.f.'
  resource: https://pfaf.org/user/Plant.aspx?LatinName=Illicium+verum
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/star-anise.md
  claims:
  - id: verify-mother-species-before-propagation
    kind: recommendation
    statement: Verify botanical species identity against an authenticated Illicium verum mother tree (never plant unverified nursery "star anise" cultivars, as all other Illicium species including ornamental Japanese I. anisatum are toxic).
    evidence:
    - source_id: ncsu-illicium-anisatum
      relation: supports
      locator: Ornamental I. anisatum cultivars and warning that non-verum species are toxic
    - source_id: prosea-illicium
      relation: supports
      locator: Historical homonym I. anisatum Lour. vs toxic I. anisatum L. and mother-tree sourcing
  - id: sow-recalcitrant-seed-fresh-or-clone
    kind: recommendation
    statement: Harvest mature brown seeds from vigorous 15–20 year trees, soak for 6 hours in 35–37 °C warm water, and sow within 3 days into shaded acid nursery beds—because recalcitrant star anise seed dies if dried below 30% moisture (store temporarily only at ~40% moisture and 5–10 °C in moist sand)—then transplant 4-leaf seedlings at 25 cm spacing after 1–1.5 years for another 3 years under light shade before field planting; alternatively root August half-ripe wood cuttings in mist frames or early-spring layers (~18 months).
    quantity:
      property: maximum days after harvest to sow fresh seed safely
      value: 3
      unit: days
    evidence:
    - source_id: prosea-illicium
      relation: supports
      locator: 15–20 yr mother trees, sow <=3 days, 6 h at 35–37 °C soak, 4-leaf stage 25 cm transplant, 3 yr nursery duration
    - source_id: icraf-illicium
      relation: supports
      locator: Recalcitrant <30% moisture death, 40% MC / 5–10 °C moist sand storage, ~40% germination, grafting/cuttings
    - source_id: pfaf-illicium
      relation: supports
      locator: Early-spring layering (~18 mo) and August half-ripe wood cuttings with winter frost protection
  - id: site-in-deep-acid-loam-avoid-limestone
    kind: recommendation
    statement: Prepare well-drained deep (>=120 cm) acid humus-rich sandy loam or loam (pH 4.0–6.0, >=2% organic matter) in cool humid subtropical sites (12–18 °C annual mean, 1000–2400 mm rainfall, avoiding alkaline limestone ridges and standing ravine water); space pure orchards 4 × 5 m (420 trees/ha) up to 5–7 m, or plant 3–4 m agroforestry rows shaded initially by companion crops while keeping young transplants mulched and weeded.
    quantity:
      property: minimum rooting soil depth recommended
      value: 120
      unit: cm
    evidence:
    - source_id: icraf-illicium
      relation: supports
      locator: '>=120 cm deep soil, pH 4–6, >=2% humus, no limestone or wet ravines, 4 × 5 m vs 3–4 m spacing'
    - source_id: prosea-illicium
      relation: supports
      locator: 5–7 m field spacing, manured holes, weeding, end-of-rains mulching, ~7 kg manure + N at rains
  - id: manage-juvenile-shade-and-diagnose-chlorosis
    kind: recommendation
    statement: Maintain filtered shade for seedlings and young transplants for the first 1–4 years before letting mature crowns enter full upper sunlight, protect cool-zone young plants against winter freezes below -5 to -10 °C, and if trees yellow chlorotically or stagnate, inspect soil pH/calcareous limestone presence, root-zone waterlogging, and Radopholus similis root-lesion injury before applying nutrients.
    evidence:
    - source_id: icraf-illicium
      relation: supports
      locator: Juvenile shade tolerance vs mature sun demand, limestone failure, and wet ravine decline
    - source_id: pfaf-illicium
      relation: supports
      locator: First-winter frost protection and sheltered -5 to -10 °C limits
    - source_id: prosea-illicium
      relation: supports
      locator: Nursery shade protection and Radopholus similis nematode note
---
Follow this procedure to authenticate planting stock, germinate recalcitrant seed or root vegetative cuttings, and establish long-lived [Star Anise](../crops/star-anise.md) trees on acidic, non-calcareous soils.

## 1. Authenticate Planting Material Before Propagating

<a id="verify-mother-species-before-propagation"></a>Never harvest seed or cuttings from unverified ornamental `"anise trees"` in parks or landscape beds—only ***Illicium verum*** is culinary star anise, whereas garden ornamentals such as Japanese anise (*I. anisatum*) and Florida anise (*I. floridanum*) are poisonous.[^ncsu-illicium-anisatum] Confirm voucher records or mature whole 8-beak sweet-anethole pods from 15–20 year true *I. verum* trees before sourcing propagules, and ignore confusing old literature homonyms (*I. anisatum* Lour., non L.).[^prosea-illicium]

## 2. Germinate Fresh Recalcitrant Seed or Root Clonal Cuttings

<a id="sow-recalcitrant-seed-fresh-or-clone"></a>- **Recalcitrant seed protocol (expect 6–10 years to economic fruiting):**
  1. Extract plump mature brown seeds from freshly picked *I. verum* pods—never oven-dry or store on open shelves, because viability collapses once moisture drops below **30%** (short-term storage requires ~**40% seed moisture at 5–10 °C** in damp sand or charcoal, watching closely for mold).[^icraf-illicium]
  2. Within **3 days** of extraction, soak seeds **6 hours in 35–37 °C warm water** and sow in shaded humid nursery beds (expect ~40% germination).[^prosea-illicium][^icraf-illicium]
  3. After **1–1.5 years** (at the 4-leaf stage), prick seedlings **25 cm** apart into secondary shaded nursery beds and grow on for roughly **3 additional years** before permanent field planting.[^prosea-illicium]
- **Vegetative propagation alternatives:** Take **half-ripe wood cuttings in August** in a shaded mist frame, graft scions onto verified *I. verum* seedlings, or **layer low shoots in early spring** (layers take ~**18 months** to root well); overwinter rooted young clones under frost-protected glass for at least their first cold season.[^pfaf-illicium][^icraf-illicium]

## 3. Site on Deep Acid Loam and Space for Canopy Transition

<a id="site-in-deep-acid-loam-avoid-limestone"></a>- **Check soil chemistry & drainage first:** Choose sheltered slopes or uplands with **>=120 cm deep, well-drained sandy loam or loam** at **pH 4.0–6.0** and **>=2% organic matter** (`12–18 °C` mean temp, `1000–2400 mm` annual rainfall). **Never plant on limestone/alkaline soils (`pH >6.5`) or in stagnant valley bottoms/ravines.**[^icraf-illicium][^prosea-illicium]
- **Planting holes & spacing:** Set manured holes at **4 × 5 m** (420 trees/ha pure stands) to **5–7 m** spacing, or plant **3–4 m** rows intercropped under light companion crops (tea, mandarin, *Camellia oleifera*) while saplings establish.[^icraf-illicium][^prosea-illicium]

## 4. Nurture Juvenile Shade Transition and Diagnose Decline

<a id="manage-juvenile-shade-and-diagnose-chlorosis"></a>- **Nurse-shade-to-sun management:** Keep nursery seedlings and 1–4 year field transplants shaded from scorching sun (and sheltered below **-5 to -10 °C** against winter walls in marginal temperate Zone 7–10 microclimates), gradually opening overstory shade once trunks thicken because fruiting trees become light-demanding.[^icraf-illicium][^pfaf-illicium]
- **Routine feeding & mulch:** Weed rings around bases cleanly, apply **~7 kg well-rotted farm manure per tree** plus supplemental nitrogen at rainy-season onset, and spread thick organic mulch as the rainy season ends.[^prosea-illicium]
- **Failure check (stunting / leaf yellowing):** Before piling on fertilizer, test soil pH and limestone bedrock proximity first (`>pH 6.0` halts *I. verum*), check subsoil waterlogging, and inspect fine roots for lesion nematode damage (*Radopholus similis*).[^icraf-illicium][^prosea-illicium]

---
[^icraf-illicium]: Orwa, C. et al. (2009). Agroforestree Database: *Illicium verum* Hook.f. (CIFOR-ICRAF). https://apps.worldagroforestry.org/treedb/AFTPDFS/Illicium_verum.PDF
[^prosea-illicium]: Vu Ngoc Lo. *Illicium verum* (PROSEA). Pl@ntUse. https://plantuse.plantnet.org/en/Illicium_verum_(PROSEA)
[^ncsu-illicium-anisatum]: NC State Extension Gardener Plant Toolbox. *Illicium anisatum* (Japanese Anise Tree). https://plants.ces.ncsu.edu/plants/illicium-anisatum/
[^pfaf-illicium]: Plants For A Future (PFAF). *Illicium verum* Hook.f. https://pfaf.org/user/Plant.aspx?LatinName=Illicium+verum
