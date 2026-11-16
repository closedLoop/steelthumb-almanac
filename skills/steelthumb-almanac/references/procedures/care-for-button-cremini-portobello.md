---
type: Procedure
title: 'Care, water management, disease diagnostics, and sanitation for Agaricus bisporus'
status: draft
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/button-cremini-portobello.md
  claims:
    - id: care-bcp-wet-cap-blotch-rule
      kind: recommendation
      statement: 'Dry mushroom cap surfaces promptly after irrigation by gently cooling and reheating air slightly (or raising air circulation) so free moisture never sits on caps for 4 to 6 hours or longer, which triggers superficial Pseudomonas bacterial blotch; optionally add 150 ppm sodium hypochlorite in irrigation water only in combination with cap-drying airflow.'
      quantity:
        property: blotch_wet_cap_trigger_duration
        min: 4
        max: 6
        unit: hour
      evidence:
        - source_id: psu_blotch
          relation: supports
        - source_id: psu_ipm_organic
          relation: qualifies
    - id: care-bcp-dry-vs-wet-bubble
      kind: descriptive
      statement: 'Distinguish Verticillium (Lecanicillium) dry bubble from Mycogone wet bubble by surface exudate and deformation: dry bubble creates irregular undifferentiated globes with few or no amber drops alongside split stipes or brown spots with gray fuzzy centers, whereas wet bubble produces numerous large amber drops over malformed tissue.'
      evidence:
        - source_id: psu_dry_bubble
          relation: supports
    - id: care-bcp-dry-bubble-suppression
      kind: recommendation
      statement: 'Suppress active dry bubble outbreaks without splashing sticky spores (60 water drops splash spores up to 2 feet) by covering isolated bubbles with a 4 to 6 inch ring of salt, 15 percent HTH, or 80 percent alcohol without touching the lesion, lowering air temperature from 68 to 57 degrees F (20 to 14 degrees C) and RH from 90 to 80 percent, and squeegeeing floors rather than dry sweeping or high-pressure hosing.'
      quantity:
        property: dry_bubble_suppression_air_temp
        value: 57
        unit: degF
      evidence:
        - source_id: psu_dry_bubble
          relation: supports
    - id: care-bcp-green-mold-mummy-lafrance
      kind: descriptive
      statement: 'Separate casing-patch green mold (Trichoderma harzianum Th4: dense white mats turning dark green sporulation with bare black casing zones and brown lysed pins), bacterial mummy (Pseudomonas: stunted curved stipes with longitudinal translucent streaks, dry leathery spongy flesh, and absent second break), and LaFrance virus (drumstick caps on long stems, premature open veils, fast stem browning when cut, and spore-borne persistence).'
      evidence:
        - source_id: psu_green_mold
          relation: supports
        - source_id: psu_ipm_organic
          relation: supports
    - id: care-bcp-postcrop-steam-off
      kind: recommendation
      statement: 'Execute dual post-crop steam-off pasteurization after the final flush: steam closed rooms with substrate in place to at least 150 degrees F (66 degrees C) for at least 12 hours (noting internal compost needs roughly 14 hours to reach 140 degrees F), then clean and empty the room and steam empty beds again at 150 degrees F for at least 24 hours so heat penetrates wooden bed boards.'
      quantity:
        property: post_crop_empty_room_steam_duration
        value: 24
        unit: hour
      evidence:
        - source_id: psu_steam_off
          relation: supports
        - source_id: psu_basic_agaricus
          relation: qualifies
    - id: care-bcp-sms-weathering
      kind: recommendation
      statement: 'Weather fresh spent mushroom substrate (SMS, fresh sodium 0.21 to 0.33 percent and high soluble salts) outdoors for at least 6 months before incorporating near salt-sensitive garden crops or seedlings.'
      quantity:
        property: sms_minimum_weathering_period
        value: 6
        unit: month
      evidence:
        - source_id: psu_basic_agaricus
          relation: supports
        - source_id: psu_sms
          relation: supports
sources:
  - id: psu_basic_agaricus
    title: 'Penn State Extension: Basic Procedures for Agaricus Mushroom Growing'
    resource: 'https://extension.psu.edu/basic-procedures-for-agaricus-mushroom-growing'
  - id: psu_microbial
    title: 'Penn State Extension: Growing Mushrooms — Microbial Activity in Substrate'
    resource: 'https://extension.psu.edu/growing-mushrooms-microbial-activity-in-substrate'
  - id: psu_dry_bubble
    title: 'Penn State Extension: Verticillium Dry Bubble'
    resource: 'https://extension.psu.edu/verticillium-dry-bubble'
  - id: psu_green_mold
    title: 'Penn State Extension: Green Mold of Mushrooms'
    resource: 'https://extension.psu.edu/green-mold-of-mushrooms'
  - id: psu_blotch
    title: 'Penn State Extension: Bacterial Blotch Disease'
    resource: 'https://extension.psu.edu/bacterial-blotch-disease'
  - id: psu_ipm_organic
    title: 'Penn State Extension: Basic IPM Practices for Organic Mushroom Farms — Bacterial and Viral Diseases'
    resource: 'https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms'
  - id: psu_steam_off
    title: 'Penn State Extension: Best Practices for Mushroom Post-Crop Sanitation: Steam-Off/Post-Crop Pasteurization'
    resource: 'https://extension.psu.edu/best-practices-for-mushroom-post-crop-sanitation-steam-off-post-crop-pasteurization'
  - id: psu_sms
    title: 'Penn State Extension: Spent Mushroom Substrate'
    resource: 'https://extension.psu.edu/spent-mushroom-substrate'
  - id: psu_seeding
    title: 'Penn State Extension: Seeding Substrate and Management of Growing Agaricus bisporus'
    resource: 'https://extension.psu.edu/seeding-substrate-and-management-of-growing-agaricus-bisporus'
---

This care and diagnostics procedure applies to **[button, cremini, and portobello mushrooms (*Agaricus bisporus*)](../crops/button-cremini-portobello.md)** (cultivated fungi fruiting bodies, not true plants).

## Purpose

Maintain casing moisture between breaks without wetting cap surfaces long enough to invite bacterial blotch, separate visually overlapping mushroom diseases accurately, block sticky-spore and vector spread between flushes, and sanitize empty growing spaces between crops.[^psu_blotch][^psu_dry_bubble][^psu_steam_off]

## Prerequisites

- Working hygrometer/thermometer and fresh-air heating/cooling capacity to prevent dewpoint condensation on cooling mushroom caps.[^psu_blotch]
- Spot-treatment supplies (coarse salt, `15% HTH`, or `80% alcohol`, noting organic certification rules exclude synthetic chlorine sanitizers where prohibited), low-pressure wash hoses, and floor squeegees (never dry brooms or high-pressure floor sprayers during active fruiting).[^psu_dry_bubble][^psu_ipm_organic]

## Steps

### 1. Irrigate Casing Without Leaving Caps Wet
- **Maintain moisture without condensation:** Water the casing layer between flushes using fine sprays sized so the casing stays spongy moist while mushrooms and compost never waterlog; ensure compost entering spawning held at least `62%` moisture, since dry compost preconditions subsequent crops to blotch.[^psu_basic_agaricus][^psu_blotch]
- **Dry caps quickly (`<4 hours`):** After any watering over pins or developing caps, stimulate evaporation immediately by introducing cool fresh air then warming the room air slightly (for example with `110–120 F` perimeter heat pipes or gentle dehumidified air movement) so liquid films never remain on caps for `4–6 hours` or more.<a id="care-bcp-wet-cap-blotch-rule"></a>[^psu_blotch][^psu_ipm_organic] For conventional operations experiencing persistent blotch, `150 ppm` sodium hypochlorite in irrigation water reduces surface *Pseudomonas fluorescens* populations only when combined with drying conditions—never rely on chlorine while caps remain wet.[^psu_blotch]

### 2. Inspect Pins and Mature Caps Before Every Pick (Triage Table)
Inspect beds before pickers or watering hoses enter so infected zones are isolated first:<a id="care-bcp-dry-vs-wet-bubble"></a><a id="care-bcp-green-mold-mummy-lafrance"></a>

| Disorder & Causal Agent | Distinguishing Field Symptoms | Immediate Action & Vector |
| --- | --- | --- |
| **Dry Bubble** (*Verticillium* / *Lecanicillium fungicola*) | Early infection: distorted globe mass with **few or no amber drops**; mid-stage: bent/split stipes ("blowout"); late infection: dark brown necrotic cap blotches with **fuzzy gray center** | One cap emits `30 million spores/hr`; **do not touch or hose-splash** (`60 drops` splash `2 ft`); cover early bubbles `4–6 in` wide with salt / `15% HTH` / `80% alcohol`; control phorid/sciarid flies & mites [^psu_dry_bubble] |
| **Wet Bubble** (*Mycogone perniciosa*) | Misshapen spongy masses exuding **numerous large amber liquid droplets** | Separate from dry bubble cleanly; spot-cover early, avoid splash/flies, verify Phase II & casing hygiene [^psu_dry_bubble] |
| **Bacterial Blotch** (*Pseudomonas fluorescens* biotype G) | Superficial (`2–3 mm` deep) circular/irregular lesions on cap surface turning **pale yellow -> golden yellow -> rich chocolate brown**, lacking fuzzy gray fungal center | Stop condensation on caps, dry surfaces `<4 h`, avoid over-watering prior to picking, harvest before open-cap spore load [^psu_blotch][^psu_ipm_organic] |
| **Bacterial Mummy** (*Pseudomonas* spp.) | Stunted growth, curved stipes with **translucent longitudinal streaks**, **spongy/dry/leathery tissue**; 1st break may harvest, then **2nd break fails completely** in patch | Check Phase II completeness, avoid over-dense wet compost and extra water at spawning [^psu_ipm_organic][^psu_seeding] |
| **Green Mold** (*Trichoderma harzianum* Th4) | Dense white mycelium erupting in **heavy dark green sporulation** on casing/compost, leaving **bare dead black patches** and **brown lysed pins/rhizomorphs** | Tighten Phase II uniformity (avoid `160 F` overshoot or anaerobic pockets), exclude dust/personnel vectors, salt/cover early spots, post-crop steam-off [^psu_green_mold][^psu_microbial] |
| **LaFrance Virus** (mycovirus) | Mild: small/poorly sizing portobellos, bare patches, **premature open veils**; severe: **"drumsticks"** (tiny cap, elongated stem), weak disappearing casing mycelium, **fast cut-stem discoloration** | Carried in **live spores** (`40 million spores/hr` per 3" open cap) and residual bed mycelium; **pick before caps open**, positive air pressure at spawning/casing, double steam-off [^psu_ipm_organic][^psu_basic_agaricus] |

*(Note: Never water at spawning if mummy disease appeared in recent cycles.[^psu_seeding])*

### 3. Slow Active Bubble Outbreaks Without Spreading Inoculum
- **Isolate and cool:** On heavy dry-bubble pressure, drop air temperature from `68 F (20 C)` toward `57 F (14 C)` and lower RH from `90%` to `80%` to retard lesion expansion.<a id="care-bcp-dry-bubble-suppression"></a>[^psu_dry_bubble]
- **Eliminate dust and splash:** Clean floors with a squeegee and dampened disinfectant rather than sweeping with brooms or blasting with high-pressure hoses; assign clean-room pickers to youngest beds before older/infected rooms, and cover salt-treated bubbles early before pickers brush past them.[^psu_dry_bubble]

### 4. End-of-Crop Dual Steam-Off & Spent Substrate Management
- **Steam with substrate in place:** Close the room after `3–4` breaks (or sooner if *Trichoderma* or virus strikes) and steam-pasteurize compost to at least `150 F (66 C)` for `>=12 hours` (`8–24 hours` overall guideline in *Basic Procedures*; research shows substrate cores take roughly `14 hours` to reach `140 F / 60 C`), killing adult sciarid/phorid flies, larvae, mites, spores, and viruses.<a id="care-bcp-postcrop-steam-off"></a>[^psu_steam_off][^psu_basic_agaricus]
- **Steam empty wooden beds/trays:** Empty and pressure-wash/clean the beds, then steam the empty room again at `150 F (66 C)` for **at least `24 hours`** so heat penetrates damp bed wood (`cypress wood heats 5–6× slower than substrate`).[^psu_steam_off]
- **Weather spent mushroom substrate (SMS):** Never apply fresh SMS directly around salt-sensitive garden seedlings or transplants—fresh SMS carries elevated soluble salts (`Na 0.21–0.33%`) and high electrical conductivity (`EC`); weather composted piles outdoors with rainfall/leaching for at least `6 months` (pH stabilizes near `~7.1` across 16-month weathering trials).<a id="care-bcp-sms-weathering"></a>[^psu_basic_agaricus][^psu_sms]

## Follow-up

Record flush-by-flush disorder locations and Phase II probe logs so any *Trichoderma* bare zone, mummy streak, or premature veil opening guides adjustments on the next Phase II batch and pick timing in [Harvest & Postharvest](../procedures/harvest-button-cremini-portobello.md).

## Limits

- Post-crop steam-off guidelines assume insulated steam-tight rooms; small poly-tub or closet grows should bag and solarize/compost spent blocks away from clean spawn areas and wash shelves with food-safe quaternary/bleach/peroxide cleaners rather than attempting open steam near living spaces.[^psu_steam_off]

## Footnotes

[^psu_basic_agaricus]: Penn State Extension — *Basic Procedures for Agaricus Mushroom Growing* (`https://extension.psu.edu/basic-procedures-for-agaricus-mushroom-growing`).
[^psu_microbial]: Penn State Extension — *Growing Mushrooms: Microbial Activity in Substrate* (`https://extension.psu.edu/growing-mushrooms-microbial-activity-in-substrate`).
[^psu_dry_bubble]: Penn State Extension — *Verticillium Dry Bubble* (`https://extension.psu.edu/verticillium-dry-bubble`).
[^psu_green_mold]: Penn State Extension — *Green Mold of Mushrooms* (`https://extension.psu.edu/green-mold-of-mushrooms`).
[^psu_blotch]: Penn State Extension — *Bacterial Blotch Disease* (`https://extension.psu.edu/bacterial-blotch-disease`).
[^psu_ipm_organic]: Penn State Extension — *Basic IPM Practices for Organic Mushroom Farms: Bacterial and Viral Diseases of Mushrooms* (`https://extension.psu.edu/basic-ipm-practices-for-organic-mushroom-farms-bacterial-and-viral-diseases-of-mushrooms`).
[^psu_steam_off]: Penn State Extension — *Best Practices for Mushroom Post-Crop Sanitation: Steam-Off/Post-Crop Pasteurization* (`https://extension.psu.edu/best-practices-for-mushroom-post-crop-sanitation-steam-off-post-crop-pasteurization`).
[^psu_sms]: Penn State Extension — *Spent Mushroom Substrate* (`https://extension.psu.edu/spent-mushroom-substrate`).
[^psu_seeding]: Penn State Extension — *Seeding Substrate and Management of Growing Agaricus bisporus* (`https://extension.psu.edu/seeding-substrate-and-management-of-growing-agaricus-bisporus`).
