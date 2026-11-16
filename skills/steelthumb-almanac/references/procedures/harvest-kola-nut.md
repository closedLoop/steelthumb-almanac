---
title: Harvest and Cure Kola Nut
type: Procedure
status: draft
categories:
- herb-spice-flower
- procedure
summary: Harvest maturing kola follicles every 2–4 weeks before natural dehiscence to halt Balanogastris weevil entry, then soak, skin, sweat, and leaf-basket-cure cotyledons without chemical residues.
updated: '2026-11-14'
sources:
- id: asogwa-2012-crin
  title: 'A Review of Kola Production, Processing and Utilization in Nigeria (Asogwa et al. 2012)'
  resource: http://idosi.org/aejaes/jaes12(1)12/6.pdf
  license: Open Access Journal
- id: ajps-2015-weevil
  title: 'Incidence and management of kola weevil Balanogastris kolae in stored kola nuts (AJPS 2015)'
  resource: https://academicjournals.org/journal/AJPS/article-full-text/0E27F9849991
  license: CC-BY
- id: azeez-2022-pests
  title: 'Insect pests and diseases of kola tree and stored nuts: management review (Azeez 2022)'
  resource: https://juniperpublishers.com/arr/ARR.MS.ID.555706.php
  license: CC-BY
- id: tokannou-2024-benin
  title: 'Production, constraints and endogenous conservation practices of Cola nitida in Benin (Tokannou et al. 2024)'
  resource: https://reference-global.com/download/article/10.2478/fsmu-2024-0004.pdf
  license: CC-BY
- id: adesida-2025-curing
  title: 'Physiological and weevil-spatial dynamics during kola nut curing and storage (Adesida et al. 2025)'
  resource: https://crin.gov.ng/wp-content/uploads/2026/08/JTCR_105.2025_Adesida-et-al.pdf
  license: Institutional publication
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/kola-nut.md
  claims:
  - id: harvest-kola-pre-dehiscence
    kind: recommendation
    statement: Pick follicles every 2–4 weeks at 4–5 months post-pollination—as shiny dark green skin shifts to a paler brownish tint and before pods split or fall—cutting stalks with a cutlass or long bamboo Go-To-Hell hook and clearing windfalls daily, because timely picking cuts Balanogastris kolae weevil infestation from 58.3–83.3% down to 35.4%.
    applies_when: Harvesting main October–December C. nitida or April–July C. acuminata crops.
    quantity:
      property: harvest_interval
      unit: wk
      min: 2
      max: 4
    evidence:
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: ajps-2015-weevil
      relation: supports
    - source_id: azeez-2022-pests
      relation: supports
  - id: harvest-kola-soak-and-skin
    kind: recommendation
    statement: Split picked pods cleanly outside the grove (never dropping husks near trunks), soak extracted nuts for 10–24 hours in clean water, wet sand, or watered heaps to soften the bitter mucilaginous seed coat (testa), peel and wash cotyledons cleanly, cull all weevil-holed or bruised nuts, and compost discarded pods rather than leaving weevil refuges under trees.
    applies_when: Immediate primary depulping after pod harvest.
    quantity:
      property: testa_soak_duration
      unit: h
      min: 10
      max: 24
    evidence:
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: adesida-2025-curing
      relation: supports
    - source_id: azeez-2022-pests
      relation: supports
  - id: harvest-kola-sweat-and-cure
    kind: recommendation
    statement: Sweat skinned washed nuts in covered unlined woven baskets for 3 days (ambient curing room) to ~5 days (traditional heap method) to shed excess surface moisture (~57% down toward ~46%), then transfer into shaded cool baskets lined with fresh banana, plantain, or Thaumatococcus daniellii leaves (optionally over-wrapped loosely with polythene for humidity balance) for ~3 weeks while stirring periodically to reject sprouting or moldy nuts.
    applies_when: Post-skinning curing to develop crisp chewable fresh-market texture.
    quantity:
      property: curing_duration
      unit: d
      min: 18
      max: 25
    evidence:
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: adesida-2025-curing
      relation: qualifies
  - id: harvest-kola-sanitation-no-insecticide
    kind: recommendation
    statement: Keep curing baskets in cool shade, renew lining leaves regularly whenever dry or moldy, inspect basket bottoms and perimeter walls where 70–74% of surviving weevils aggregate, sun-dry only split lots bound for industrial extract/export, and never treat fresh chewable kola with synthetic residual insecticides—relying instead on food-safe 1% NaOCl or leaf extracts (Ocimum gratissimum / neem) or clean wood-ash and salt hygiene.
    applies_when: Multi-month fresh nut storage where cotyledons are chewed raw without cooking.
    evidence:
    - source_id: asogwa-2012-crin
      relation: supports
    - source_id: tokannou-2024-benin
      relation: supports
    - source_id: adesida-2025-curing
      relation: supports
---

# Harvest and Cure Kola Nut

This procedure covers timely picking, *testa* removal, controlled sweating/curing, and residue-free fresh storage for [Kola Nut](../crops/kola-nut.md).

## Field Harvest Timing (Preventing Dehiscence & Weevils)

<a id="harvest-kola-pre-dehiscence"></a>
1. **Monitor maturity cues (4–5 months post-pollination):** Watch pod follicles closely as shiny deep-green skin turns duller pale green to brownish tint, right **before pods crack open or drop** [^asogwa-2012-crin].
2. **Pick every 2–4 weeks (`1–2×/month`):** Harvest lower reachable pods cleanly with a cutlass and upper canopy pods with a hooked knife tied to a long bamboo pole (`Go-To-Hell` sickle), avoiding tearing bark cushions where future flowers emerge [^asogwa-2012-crin]. Collect any fallen or prematurely cracked follicles daily.
3. **Why early timing dominates weevil control:** Adult *Balanogastris kolae* and *Sophrorhinus* weevils cannot easily pierce intact closed pod husks, instead ovipositing 1 cm deep through natural dehiscence cracks or stem-borer scars; picking promptly before split cuts infestation from **58.3–83.3%** down to **35.4%** [^ajps-2015-weevil] [^azeez-2022-pests].

## Pod Opening, Soaking & *Testa* Removal

<a id="harvest-kola-soak-and-skin"></a>
1. **Open pods outside the orchard:** Transport intact follicles away from production trees to split and extract nuts so old husks do not breed weevils back under the canopy; compost discarded pod walls cleanly [^asogwa-2012-crin] [^azeez-2022-pests].
2. **Soak 10–24 hours to loosen *testa*:** Submerge shelled nuts in clean cool water, watered heaps, or damp sand for **10–24 hours** (traditional soaking runs 18–24 hours; Adesida et al. report 10 hours in clean water suffices for clean stripping) until the leathery white mucilaginous skin (*testa*) softens and slips cleanly by hand [^asogwa-2012-crin] [^adesida-2025-curing].
3. **Rinse and strict cull:** Wash naked cotyledons in clean water, discard every nut showing brown larval tunnels, exit pinholes, or mechanical bruises (which invite *Botryodiplodia* charcoal rot), and drain surfaces lightly [^asogwa-2012-crin] [^azeez-2022-pests]. Optionally dip clean skinned lots briefly in **1% sodium hypochlorite** or strained fresh *Ocimum gratissimum* / neem leaf wash where fungal spoilage risk is high [^asogwa-2012-crin].

## Sweating & Traditional Leaf-Basket Curing

<a id="harvest-kola-sweat-and-cure"></a>
Freshly skinned kola carries roughly **57% moisture** (`56.9 ± 2.2%`) and must lose free moisture gradually without desiccating or overheating [^adesida-2025-curing]:
1. **Initial sweat (`3–5 days`):** Pack washed naked nuts into **unlined woven palm baskets** covered loosely with clean banana leaves for **~3 days** in an aerated ambient curing room (Adesida et al. 2025) up to **~5 days** in traditional Nigerian heaps (Asogwa et al. 2012) to "sweat" off superficial wetness and mellow astringency [^asogwa-2012-crin] [^adesida-2025-curing].
2. **Three-week curing (~18–25 days total):** Transfer sweated nuts into woven baskets lined carefully with wilted clean leaves of banana, plantain, or broad ***Thaumatococcus daniellii*** (sweet prayers / *ewe eran*), optionally lining an outer or over-leaf polythene sheet to buffer rapid drying, until nut moisture settles near **~46%** and texture turns crisply chewable [^asogwa-2012-crin] [^adesida-2025-curing]. Stir heaps periodically during curing so heat and CO2 disperse evenly, removing any germinating or moldy (*Fusarium* / *Botrytis*) nuts immediately [^asogwa-2012-crin].

## Long-Term Fresh Basket Storage & Sanitation

<a id="harvest-kola-sanitation-no-insecticide"></a>
1. **Inspect perimeter and bottom layers first:** Store lined baskets off earthen floors in cool, dry, shaded rooms and renew wilted leaves whenever brittle or damp; check **basket bottoms (`74.0%` of surviving weevils)** and **outer perimeter walls (`70.1%`)** regularly during inspection and cull emerging adults by hand [^asogwa-2012-crin] [^adesida-2025-curing].
2. **Never apply synthetic chemical insecticides:** Because cured fresh kola nuts are eaten raw without washing or thermal processing, avoid organophosphate or synthetic pyrethroid dusts reported in informal markets; stick strictly to sanitation, frequent leaf changes, clean wood-ash + table-salt mold hygiene, or natural botanical washes [^asogwa-2012-crin] [^tokannou-2024-benin].
3. **Industrial/export drying:** Where shelf stability exceeds fresh-chew demand (~30–70% annual smallholder loss under poor storage), split clean cured cotyledons and **sun-dry thoroughly** for beverage extracts or dry powder milling [^asogwa-2012-crin] [^tokannou-2024-benin].

[^asogwa-2012-crin]: Asogwa et al. 2012 — *A Review of Kola Production, Processing and Utilization in Nigeria* ([idosi.org](http://idosi.org/aejaes/jaes12(1)12/6.pdf))
[^ajps-2015-weevil]: AJPS 2015 — *Incidence and management of kola weevil Balanogastris kolae* ([academicjournals.org](https://academicjournals.org/journal/AJPS/article-full-text/0E27F9849991))
[^azeez-2022-pests]: Azeez 2022 — *Insect pests and diseases of kola tree and stored nuts* ([juniperpublishers.com](https://juniperpublishers.com/arr/ARR.MS.ID.555706.php))
[^tokannou-2024-benin]: Tokannou et al. 2024 — *Production, constraints and endogenous conservation practices of Cola nitida in Benin* ([reference-global.com](https://reference-global.com/download/article/10.2478/fsmu-2024-0004.pdf))
[^adesida-2025-curing]: Adesida et al. 2025 — *Physiological and weevil-spatial dynamics during kola nut curing and storage* ([crin.gov.ng](https://crin.gov.ng/wp-content/uploads/2026/08/JTCR_105.2025_Adesida-et-al.pdf))
