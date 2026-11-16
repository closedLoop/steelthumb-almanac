---
type: Procedure
title: 'Establish Beet Microgreens (Pre-Soak, Thin Cover, Weighted Blackout, and Bottom Watering)'
description: 'Step-by-step establishment procedure for multigerm Beta vulgaris table beet microgreens addressing phenolic inhibitor rinsing, hull stripping under weight, and damping-off prevention.'
status: draft
sources:
  - id: umd_microgreens
    title: 'Growing Microgreens and Baby Greens Indoors — University of Maryland Extension'
    resource: 'https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors'
  - id: ufl_microgreens
    title: 'Microgreens — UF/IFAS Gardening Solutions'
    resource: 'https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/'
  - id: murphy_2006_thesis
    title: 'Greenhouse Production of Microgreens: Growth Media, Fertilization and Seed Treatments (UDel MS Thesis)'
    resource: 'https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content'
  - id: johnny_production_pdf
    title: 'Microgreens Production Tech Sheet — Johnny''s Selected Seeds'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf'
  - id: johnny_yield_trial
    title: 'Johnny''s Micro Greens Yield Trial: Comparison Chart for 29 Popular Varieties'
    resource: 'https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf'
  - id: johnny_red_beet
    title: 'Beet, Red Beet Organic Microgreen Seed (4544MG)'
    resource: 'https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-red-beet-organic-microgreen-seed-4544MG.html'
  - id: psu_growing_microgreens
    title: 'Growing Microgreens — Penn State Extension'
    resource: 'https://extension.psu.edu/growing-microgreens'
  - id: usu_microgreens
    title: 'Grow Your Own Microgreens — Utah State University Extension'
    resource: 'https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
    - predicate: applies_to
      target: /crops/beet-microgreens.md
    - predicate: applies_to
      target: /systems/indoor-microgreen-trays.md
  claims:
    - id: seed-lot-and-untreated-requirement
      kind: recommendation
      statement: 'Select untreated or organic microgreen-grade Beta vulgaris cultivars (such as ''Bull''s Blood'' at ~27,700 seeds/lb or ''Red Beet'' at ~32,000 seeds/lb) and avoid pesticide-treated field seed because corky seed coats can persist on stems through harvest.'
      evidence:
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'Pesticide-treated seed prohibition for microgreens'
        - source_id: johnny_red_beet
          relation: supports
          locator: '4544MG Organic Red Beet specs (~32,000 seeds/lb, 16–25 d)'
    - id: presoak-and-pregermination-options
      kind: recommendation
      statement: 'Hydrate and rinse corky table beet seed balls before sowing to flush water-soluble phenolic inhibitors: UMD recommends a 6–12 hour cool-water soak and UF/IFAS recommends 24 hours, whereas commercial greenhouse trials achieved an 18% yield gain at 15 DAP by pre-germinating seed balls for 4.5 days at 20 °C in fine grade-5 vermiculite moistened with 200% w/w water.'
      quantity:
        property: cool_water_presoak_duration
        unit: h
        min: 6
        max: 12
        basis: 'UMD Extension baseline soak (vs 24 h UF/IFAS; vs 4.5 d vermiculite pre-germ in UDel trials)'
      evidence:
        - source_id: umd_microgreens
          relation: supports
          locator: '6–12 h pre-soak recommendation for beet and Swiss chard'
        - source_id: ufl_microgreens
          relation: contradicts
          locator: 'Prescribes 24 h soak for beet seed'
        - source_id: murphy_2006_thesis
          relation: qualifies
          locator: 'Taylor et al. (2003) phenolic inhibitor rinsing & Ch. 7–9 vermiculite pregermination (+18% 15-DAP yield)'
    - id: peat-lite-media-depth
      kind: recommendation
      statement: 'Fill sanitized draining 1020 flats to 1–1.5 in (2.5–3.8 cm) with fresh peat-lite or coir-vermiculite mix rather than raw hydroseeding wood or paper fiber mulches, which immobilize nitrogen, retain excessive water, and sharply cut table beet fresh yield.'
      quantity:
        property: substrate_depth
        unit: cm
        min: 2.5
        max: 3.8
        basis: '1 to 1.5 inches soilless mix per 1020 flat'
      evidence:
        - source_id: umd_microgreens
          relation: supports
          locator: '1–1.5 in clean soilless mix specification'
        - source_id: johnny_production_pdf
          relation: supports
          locator: 'Sowing depth 1–1.5 in; avoid unfinished compost'
        - source_id: murphy_2006_thesis
          relation: supports
          locator: 'Ch. 4 Table 4.1 & 4.3 (peat-lite 2537 g/m2 vs wood 1050 g/m2 and paper mulch 712 g/m2)'
    - id: seeding-rate-density
      kind: recommendation
      statement: 'Broadcast beet seed balls evenly at ~6–8 glomerules/sq in (about 23 g per standard 1020 tray for ''Bull''s Blood'' or ~200 g/m2 commercial 1X rate), adjusting downward if taller true-leaf canopies or higher airflow are desired.'
      quantity:
        property: seeding_rate_per_1020_tray
        unit: g/tray
        value: 23
        basis: 'Johnny''s 2017 yield trial mean for Bull''s Blood (6–8 large seeds/sq in rule)'
      evidence:
        - source_id: johnny_yield_trial
          relation: supports
          locator: '2912M Beet, Bull''s Blood mean 23 g/1020 tray'
        - source_id: ufl_microgreens
          relation: supports
          locator: '6–8 large seeds/sq in sowing guideline'
        - source_id: murphy_2006_thesis
          relation: qualifies
          locator: 'Ch. 3 Tables 3.1–3.3 (50–201 g/m2 inverse trade-off between density and first-true-leaf length 19 mm down to 0–3 mm)'
    - id: thin-cover-and-weighted-blackout
      kind: recommendation
      statement: 'Press sown corky seed balls firmly into moist media, cover with a thin 2–5 mm layer of finely sifted peat-lite or vermiculite (or a damp paper towel), and stack a clean weighted upper tray (2–5 lb) during the 4–5 day dark blackout period to hold pericarp contact and strip clinging seed hulls as shoots push upward.'
      quantity:
        property: blackout_duration
        unit: d
        min: 4
        max: 5
        basis: 'covered dark germination under light weight'
      evidence:
        - source_id: johnny_production_pdf
          relation: supports
          locator: 'Multigerm seed firm press-in and vermiculite/mix/wet towel coat stripping'
        - source_id: murphy_2006_thesis
          relation: supports
          locator: 'Sec. 3.2 & 9.2 (2–5 mm Jiffy Mix Plus thin top cover over broadcast table beet)'
        - source_id: usu_microgreens
          relation: supports
          locator: '2–5 lb stacked weight protocol during first half of blackout, then inverted dome'
        - source_id: ufl_microgreens
          relation: supports
          locator: '4–5 day covered germination and light cover for beets'
    - id: emergence-temperature-lighting-and-fertigation
      kind: recommendation
      statement: 'Hold 65–75 °F (18–24 °C) through germination (avoiding <15 °C which slows G50 to 5.1 days), uncover into 16–18 h/day grow lighting (<20 mol/m2/day DLI) with continuous horizontal airflow fans, water strictly from below once emerged, and optionally feed either dilute 50–100 ppm N solution (20-10-20) on inert coir or preplant 1000 mg N/L Ca(NO3)2 plus 100 mg N/L daily solution feed for maximum commercial tonnage (avoiding 1000 + 150 mg N/L salt burn).'
      quantity:
        property: root_zone_temperature_target
        unit: degF
        min: 65
        max: 75
        basis: 'optimal germination and bench air/media range'
      evidence:
        - source_id: johnny_production_pdf
          relation: supports
          locator: '65–75 °F ambient guideline & bottom-watering options'
        - source_id: umd_microgreens
          relation: supports
          locator: '70–75 °F range, ~16 h light 6–12 in above tray, bottom watering & airflow'
        - source_id: psu_growing_microgreens
          relation: supports
          locator: 'DLI < 20 mol/m2/day, 50–100 ppm N (20-10-20), and iron chlorosis watch on plain water'
        - source_id: murphy_2006_thesis
          relation: qualifies
          locator: 'Ch. 2 Table 2.2 (G50 5.1 d at 15 °C) & Ch. 9 Table 9.4 (1000+100 mg N/L +52% yield vs 1000+150 toxicity)'
---

Follow this procedure for [Beet Microgreens](../crops/beet-microgreens.md) using the nested bench standard in [Indoor Microgreen Trays](../systems/indoor-microgreen-trays.md). Every step accounts for the woody **multigerm seed-ball** morphology of *Beta vulgaris*, which behaves differently from smooth, bare-seeded brassicas.

<a id="seed-lot-and-untreated-requirement"></a>
## 1. Verify Untreated Seed & Sanitized Gear

- Choose untreated or USDA-certified organic microgreen seed lots (e.g., `'Bull's Blood'` `~27,700 seeds/lb` or `'Red Beet'` `~32,000 seeds/lb`) and reject chemically treated field-grade seed because corky husks commonly ride above the cut line [^psu_growing_microgreens][^johnny_red_beet].
- Scrub and sanitize draining upper flats, solid bottom catch flats, weights, and humidity domes between cycles [^usu_microgreens].

<a id="presoak-and-pregermination-options"></a>
## 2. Choose Seed Hydration Protocol (Disagreement Scoped)

Because *Beta vulgaris* glomerules leach water-soluble phenolic germination inhibitors and resist rapid imbibition through their corky pericarp [^murphy_2006_thesis], pick one hydration path and drain/rinse cleanly:
- **Home / quick-turn soak (UMD baseline):** Soak weighed glomerules `6–12 hours` in cool potable water, then drain and rinse with fresh water to wash away phenolic inhibitors before spreading [^umd_microgreens][^murphy_2006_thesis].
- **Longer soak variant (UF/IFAS):** UF/IFAS Gardening Solutions specifies a `24-hour` soak for dense beet seed clusters [^ufl_microgreens]; do not leave seed balls submerged anaerobically in warm stagnant rooms or extend beyond `24 h` if radicles protrude, as wet lumps clump and break during sowing.
- **Commercial vermiculite pre-germination (UDel advanced method):** Mix raw seed balls into grade-5 fine vermiculite hydrated to `150–200%` water by dry weight (`20 °C`, punctured-lid bin) for `4.5–5 days` prior to broadcasting; Murphy (2006) recorded `+18%` higher 15-DAP harvest tonnage (`1880` vs `1565 g/m²`) than unsoaked controls while shaving expensive lit bench days [^murphy_2006_thesis].

<a id="peat-lite-media-depth"></a>
## 3. Fill & Pre-Moisten Substrate

- Fill clean draining 1020 flats evenly to `1–1.5 in` (`2.5–3.8 cm`) with fresh, sterile peat-lite (`pH ~5.7`) or buffered coconut coir-vermiculite blend; never reuse old flats or unfinished compost [^umd_microgreens][^johnny_production_pdf].
- Avoid unamended high-C:N wood or paper hydroseeding mulches (`C:N 97–102`), which cut table beet fresh yield sharply compared with peat-lite (`712–1050` vs `2537 g/m²` at 11 DAP) due to N immobilization and poor aeration [^murphy_2006_thesis].
- Pre-moisten substrate evenly to damp field capacity (no standing puddle).

<a id="seeding-rate-density"></a>
## 4. Broadcast Multigerm Seed Uniformly

- Scatter drained (or vermiculite-carried) seed balls from tray corners inward at `~6–8 glomerules/sq in` (`~23 g` per 1020 flat for `'Bull's Blood'`, or up to `~200 g/m²` for dense commercial harvest) [^johnny_yield_trial][^ufl_microgreens][^murphy_2006_thesis].
- **Density trade-off:** Lower rates (`0.25–0.50X` commercial density, `~50–100 g/m²`) allow each true leaf to reach `13–19 mm` with heavier individual stems and superior canopy ventilation, whereas `1.00X` (`~200 g/m²`) maximizes `g/m²` tonnage at smaller leaf expansion (`0–3 mm`) and higher humidity risk [^murphy_2006_thesis].
- Gently tamp seeds into contact with the damp surface [^johnny_production_pdf].

<a id="thin-cover-and-weighted-blackout"></a>
## 5. Apply Thin Top-Dressing & Weighted Blackout

This step is critical for stripping *Beta vulgaris* seed hulls before harvest:
1. Broadcast a thin `2–5 mm` cap of finely sifted peat-lite or fine vermiculite over the glomerules (or drape pre-wetted paper towels flat across the tray if preferred; Johnny's notes paper towels lift trapped coats cleanly when peeled back at emergence) [^murphy_2006_thesis][^johnny_production_pdf]. Mist once gently so the cap settles without dislodging seed.
2. Nest an inverted empty 1020 tray directly atop the seeded flat weighted with a clean `2–5 lb` brick/block (`~1–2 kg`) for the first `2–3 days` of darkness (`4–5 days` total cover), then switch to an un-weighted inverted dome for `1–2 days` as arched hypocotyls begin lifting the lid [^usu_microgreens][^ufl_microgreens]. The mild overburden forces emerging hooks to anchor roots downward and pull free of buried woody hulls.

<a id="emergence-temperature-lighting-and-fertigation"></a>
## 6. Uncover into Light, Airflow & Sub-Irrigation

- Maintain `65–75 °F` (`18–24 °C`, `UMD` `70–75 °F`) during germination and early stand growth; dropping to `15 °C` (`59 °F`) still gives `97%` germination but doubles `G50` emergence lag to `5.1 days` [^johnny_production_pdf][^umd_microgreens][^murphy_2006_thesis].
- Immediately uncover into `16–18 h/day` cool-white/full-spectrum lighting (`<20 mol/m²/day` DLI, fixtures `6–12 in` above canopy) once cotyledons straighten and run continuous horizontal airflow fans to dry surface stems and discourage damping-off [^umd_microgreens][^psu_growing_microgreens][^johnny_production_pdf].
- **Water strictly from below** (pour potable water into the catch flat for 10–15 minutes or ebb-and-flow bench, draining unabsorbed excess) so cotyledons and upper stems stay dry against seed-borne *Cercospora* splash and damping-off [^umd_microgreens][^psu_growing_microgreens].
- **Fertility scope:** Peat-lite mixes can carry 14-day home trays on clear potable water alone (watch for pale chlorosis / iron deficiency after day 10 per Penn State) [^umd_microgreens][^psu_growing_microgreens]. On inert coir or for heavy commercial stands, either bottom-feed `50–100 ppm N` (`20-10-20` or hydroponic blend) [^psu_growing_microgreens][^johnny_production_pdf] or apply the UDel combined program (`1000 mg N/L Ca(NO3)2` preplant + `100 mg N/L` `21-5-20` daily -> `+52%` yield at 15 DAP) — **do not exceed** `1000 + 150 mg N/L`, which caused soluble-salt toxicity and depressed 15-DAP tonnage [^murphy_2006_thesis].

[^umd_microgreens]: [UMD Extension: Growing Microgreens and Baby Greens Indoors](https://extension.umd.edu/resource/growing-microgreens-and-baby-greens-indoors)
[^ufl_microgreens]: [UF/IFAS Gardening Solutions: Microgreens](https://gardeningsolutions.ifas.ufl.edu/plants/edibles/vegetables/microgreens/)
[^murphy_2006_thesis]: [Murphy (2006): Greenhouse Production of Microgreens (UDel MS Thesis)](https://udspace.udel.edu/server/api/core/bitstreams/8fd2e21f-6272-4304-81d8-366616ca9f16/content)
[^johnny_production_pdf]: [Johnny's Selected Seeds: Microgreens Production Tech Sheet](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwd3a7cab5/assets/information/8079-micro-greens-production.pdf)
[^johnny_yield_trial]: [Johnny's Selected Seeds: Micro Greens Yield Trial Comparison Chart](https://www.johnnyseeds.com/on/demandware.static/-/Library-Sites-JSSSharedLibrary/default/dwa67c24b8/assets/information/micro-greens-yield-trial-results-tech-sheet.pdf)
[^johnny_red_beet]: [Johnny's Selected Seeds: Red Beet Organic Microgreen Seed (4544MG)](https://www.johnnyseeds.com/vegetables/microgreens/microgreen-vegetables/beet-red-beet-organic-microgreen-seed-4544MG.html)
[^psu_growing_microgreens]: [Penn State Extension: Growing Microgreens](https://extension.psu.edu/growing-microgreens)
[^usu_microgreens]: [USU Extension: Grow Your Own Microgreens](https://extension.usu.edu/yardandgarden/research/grow-your-own-microgreens.pdf)
