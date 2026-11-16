---
type: Procedure
title: 'Harvest, store, preserve, and safely prepare Agaricus bisporus (button, cremini, portobello)'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/button-cremini-portobello.md
  claims:
    - id: harv-bcp-veil-maturity-criterion
      kind: recommendation
      statement: 'Judge harvest timing for button, cremini, and portobello stages by how intact or open the partial veil is rather than by cap diameter, harvesting white button and cremini grades with tight/closed or barely stretching veils (pink to light tan gills where visible) before caps soften or shed spores (up to 40 million spores per hour from a 3-inch open cap).'
      evidence:
        - source_id: psu_basic_agaricus
          relation: supports
        - source_id: psu_seeding
          relation: supports
        - source_id: psu_preserve
          relation: supports
    - id: harv-bcp-res-doubling-rate
      kind: descriptive
      statement: 'During the Rapidly Expanding Stage (RES) of a flush, fruiting bodies double in size every 24 hours, requiring daily picking rounds across 2 to 4 day harvest windows within 7 to 10 day flush cycles.'
      quantity:
        property: res_doubling_period
        value: 24
        unit: hour
      evidence:
        - source_id: psu_basic_agaricus
          relation: supports
    - id: harv-bcp-cold-storage-breathable
      kind: recommendation
      statement: 'Refrigerate unwashed harvested mushrooms promptly near 4 degrees C in vented original containers or paper bags rather than sealed plastic bags; uncoated Agaricus bisporus fruiting bodies hold marketable quality for 5 to 7 days under refrigeration versus only 1 to 3 days at 20 to 25 degrees C, and lose saleability once moisture loss reaches 5 to 10 percent.'
      quantity:
        property: ambient_shelf_life_maximum
        min: 1
        max: 3
        unit: day
      evidence:
        - source_id: pmc_fresh_preservation
          relation: supports
        - source_id: psu_preserve
          relation: qualifies
    - id: harv-bcp-agaritine-thermal-reduction
      kind: recommendation
      statement: 'Cook Agaricus bisporus before regular ingestion and discard boiling water or soaking liquids if used: 5 minutes of oil pan-frying reduces fresh agaritine (typically 200 to 450 mg/kg, concentrated in cap skin and gills) to roughly 34 percent of baseline, microwaving to one-third, and 5 minutes of boiling extracts about 50 percent into broth plus 20 to 25 percent degradation (around 10 percent left in solid flesh after 60 to 120 minutes).'
      quantity:
        property: boiled_solid_agaritine_leached_to_broth_5min
        value: 50
        unit: percent
      evidence:
        - source_id: vscht_agaritine_cooking
          relation: supports
    - id: harv-bcp-home-preservation-botulism
      kind: recommendation
      statement: 'Never unpickled water-bath can Agaricus bisporus because fresh mushrooms are low-acid foods with botulism risk; use a calibrated pressure canner for non-marinated jars, steam-blanch 5 minutes (slices) or 9 minutes (quarters/buttons) before freezing, or dehydrate trimmed slices 8 to 10 hours without blanching.'
      quantity:
        property: dehydrator_drying_duration
        min: 8
        max: 10
        unit: hour
      evidence:
        - source_id: psu_preserve
          relation: supports
sources:
  - id: psu_basic_agaricus
    title: 'Penn State Extension: Basic Procedures for Agaricus Mushroom Growing'
    resource: 'https://extension.psu.edu/basic-procedures-for-agaricus-mushroom-growing'
  - id: psu_seeding
    title: 'Penn State Extension: Seeding Substrate and Management of Growing Agaricus bisporus'
    resource: 'https://extension.psu.edu/seeding-substrate-and-management-of-growing-agaricus-bisporus'
  - id: psu_ipm_organic
    title: 'Penn State Extension: Basic IPM Practices for Organic Mushroom Farms — Bacterial and Viral Diseases'
    resource: 'https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms'
  - id: psu_preserve
    title: 'Penn State Extension: Preparing and Preserving Mushrooms'
    resource: 'https://extension.psu.edu/preparing-and-preserving-mushrooms'
  - id: pmc_fresh_preservation
    title: 'PMC8465629: Fresh Mushroom Preservation Techniques'
    resource: 'https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/'
  - id: vscht_agaritine_cooking
    title: 'Schulzova et al. (2002): Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom'
    resource: 'https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf'
---

This harvest and postharvest procedure applies to **[button, cremini, and portobello mushrooms (*Agaricus bisporus*)](../crops/button-cremini-portobello.md)** (cultivated fungi fruiting bodies, not true plants).

## Purpose

Time daily harvests by veil development for distinct white button, cremini, and portobello markets, protect cuticular-less fruiting bodies from browning and rapid dehydration during cold storage, and prepare or preserve harvested mushrooms to manage both botulism risk and naturally occurring phenylhydrazine agaritine.[^psu_basic_agaricus][^pmc_fresh_preservation][^psu_preserve][^vscht_agaritine_cooking]

## Prerequisites

- Clean harvesting knives, dry collection trays/baskets, and clean gloves (never carry harvest containers from infected older beds into younger clean beds).[^psu_ipm_organic][^psu_preserve]
- Pre-chilled refrigerator space (`~4 C` or cold commercial cooler; paper bags or breathable perforated packs).[^pmc_fresh_preservation][^psu_preserve]

## Steps

### 1. Time the Pick by Veil Tension Across Market Stages
- **Pick daily during RES:** Beginning `15–21 days` after casing (`10–12 days` after flushing), enter the bed daily during each `2–4 day` picking burst on `7–10 day` break cycles (`3–4` total flushes). During the Rapidly Expanding Stage (`RES`), caps double in size every `24 hours`, so skipping a day turns closed buttons into open-veil caps.<a id="harv-bcp-res-doubling-rate"></a>[^psu_basic_agaricus]
- **Match stage to market grade (`veil > diameter`):** Evaluate maturity by **veil openness, not simple cap diameter**.<a id="harv-bcp-veil-maturity-criterion"></a>[^psu_basic_agaricus]
  - **White Button & Cremini:** Twist or trim cleanly while the partial veil remains tight or barely stretching (closed around the stem, or moderately open showing firm **pink to light-tan gills** on fresh grades), well before caps turn soft or senescent.[^psu_basic_agaricus][^psu_preserve]
  - **Portobello (Brown strains):** Allow spaced, lower-density brown pins to mature further so caps expand wide and flatten, taking care to pick promptly as veils open—since a single `3-inch` open cap releases `~40 million spores per hour`, which can transmit LaFrance mycovirus if left to sporulate heavily inside farm rooms.[^psu_basic_agaricus][^psu_seeding][^psu_ipm_organic]
- **Trim casing-soiled butts dry:** Slice off the compost/peat-adhering stem base into a dedicated trim bucket instead of rinsing caps in the growing room, because unwashed casing particles can harbor incidental microbes and pre-storage wetting triggers tyrosinase browning and bacterial blotch spoilage.[^psu_preserve][^pmc_fresh_preservation]

### 2. Refrigerate Dry in Breathable Containers
- **Cool immediately:** Because fruiting bodies lack a protective cuticle, contain `85–95%` water, and respire rapidly (`200–500 mg CO2/kg/h` at `20±1 C`), unrefrigerated caps spoil in `1–3 days` at `20–25 C`, whereas refrigeration near `4 C` extends quality to `5–7 days` (consumer household storage in paper bags or original vented containers is advised up to `~3 days`).<a id="harv-bcp-cold-storage-breathable"></a>[^pmc_fresh_preservation][^psu_preserve]
- **Use paper bags or perforated wrap:** Never store fresh harvested *A. bisporus* inside airtight unvented plastic bags, which trap respiratory moisture and accelerate slimy bacterial breakdown; avoid rough bruising that ruptures cells and lets polyphenol oxidase (tyrosinase) blacken white/cremini caps, and monitor shrink so moisture loss stays well below the `5–10%` wilting threshold.[^psu_preserve][^pmc_fresh_preservation]

### 3. Preserve Surplus Safely
Choose one of three Extension-validated home preservation pathways:<a id="harv-bcp-home-preservation-botulism"></a>[^psu_preserve]
- **Drying:** Wipe/scrub clean, trim woody/soiled stem ends (peel large tough skins if desired), slice thinly, and run a dehydrator `8–10 hours` without steam or water blanching.[^psu_preserve]
- **Freezing:** Wash cold right before processing, trim/slice (`>1 inch` caps cut into slices or quarters), dip `5 minutes` in anti-darkening solution (`1 tsp lemon juice` or `1.5 tsp citric acid` per pint water), steam-blanch (`5 min` slices; `9 min` quarters or small buttons), chill promptly, drain, and pack with `1/2-inch` headspace.[^psu_preserve]
- **Canning:** Mushrooms are **low-acid** foods that support *Clostridium botulinum*; **never** water-bath can unpickled mushrooms—process hot-packed small/medium unopened mushrooms strictly in a pressure canner at tested schedule pressures, or marinate in an acidified vinegar brine for boiling-water pickling.[^psu_preserve]

### 4. Culinary Cooking & Agaritine Reduction
- **Cook thoroughly and prefer dry/oil sautéing or broth discard:** Cultivated *Agaricus* mushrooms naturally contain the phenylhydrazine compound **agaritine** (typically `200–450 mg/kg` FW, up to `~700 mg/kg` in freshly picked early flushes, concentrated highest in **cap skin and gills** and lowest in stems).<a id="harv-bcp-agaritine-thermal-reduction"></a>[^vscht_agaritine_cooking] Standard storage/freezing cuts levels `20–75%` (freeze-drying causes `0%` loss), and household cooking further lowers exposure:[^vscht_agaritine_cooking]
  - **Pan-frying `5 min`** in vegetable oil reduces solid mushroom agaritine down to `~34.3%` (`~65.7%` reduction, with only `0.6%` in the oil; butter `5 min` reduces down to `69.2%`, and `10 min` whole-cap sunflower-oil frying reduces by `57%`).[^vscht_agaritine_cooking]
  - **Boiling `5 min`** extracts `~50%` of agaritine into the cooking water plus degrades `20–25%` (`60–120 min` leaves only `~10%` in solids), so draining/discarding blanching or boiling water eliminates the extracted fraction.[^vscht_agaritine_cooking]
  - **Microwaving** drops levels to roughly `one-third` (`~67%` loss), whereas short `10 min` dry baking at `200 C` cuts only `~23%` (`~75%` after `30 min`).[^vscht_agaritine_cooking]

## Follow-up

After final flush harvest and trim clean-up, close rooms cleanly and run [Care, Disease Diagnostics & Sanitation](../procedures/care-for-button-cremini-portobello.md) post-crop steam-off (`150 F`) before stripping spent beds.

## Limits

- Post-harvest washing directly before multi-day storage accelerates browning and blotch—wash *A. bisporus* in cold running water only immediately prior to cooking, freezing, or canning.[^psu_preserve][^pmc_fresh_preservation]
- While human epidemiology remains unsettled regarding trace dietary agaritine vs rodent bioassays, avoid heavy chronic consumption of raw *Agaricus* salads or un-discarded mushroom decoction water when practical.[^vscht_agaritine_cooking]

## Footnotes

[^psu_basic_agaricus]: Penn State Extension — *Basic Procedures for Agaricus Mushroom Growing* (`https://extension.psu.edu/basic-procedures-for-agaricus-mushroom-growing`).
[^psu_seeding]: Penn State Extension — *Seeding Substrate and Management of Growing Agaricus bisporus* (`https://extension.psu.edu/seeding-substrate-and-management-of-growing-agaricus-bisporus`).
[^psu_ipm_organic]: Penn State Extension — *Basic IPM Practices for Organic Mushroom Farms: Bacterial and Viral Diseases of Mushrooms* (`https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms`).
[^psu_preserve]: Penn State Extension — *Preparing and Preserving Mushrooms* (`https://extension.psu.edu/preparing-and-preserving-mushrooms`).
[^pmc_fresh_preservation]: PMC8465629 — *Fresh Mushroom Preservation Techniques* (`https://pmc.ncbi.nlm.nih.gov/articles/PMC8465629/`).
[^vscht_agaritine_cooking]: Schulzova et al. (2002) — *Influence of storage and household processing on the agaritine content of the cultivated Agaricus mushroom*, *Food Additives & Contaminants* 19(9):853–862 (`https://web.vscht.cz/~hajslovj/publications/schuzlova_agaritine_fac_vol19_p853-862.pdf`).
