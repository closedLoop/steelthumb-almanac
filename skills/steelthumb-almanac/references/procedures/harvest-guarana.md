---
title: Harvest and Process Guarana
type: Procedure
status: draft
categories:
- herb-spice-flower
- procedure
summary: Hand-harvest dehiscent guarana capsules twice weekly, ferment briefly to loosen the white aril, wash and grade at 6 mm, and slow-roast to target moisture for safe stimulant storage.
updated: '2026-11-14'
sources:
- id: embrapa-sistema-2005
  title: 'Cultura do Guaranazeiro no Amazonas (4th ed., Sistemas de Produção 2)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/678408/1/SistemaProdGuarana.pdf
  license: Institutional publication
- id: embrapa-rondonia-2011
  title: 'Instruções para o cultivo do guaranazeiro em Rondônia (Embrapa Folder)'
  resource: https://www.infoteca.cnptia.embrapa.br/bitstream/doc/950541/1/folderguaranazeiro.pdf
  license: Institutional publication
- id: embrapa-brasil50-2023
  title: 'Brasil em 50 Alimentos: Guaraná (Embrapa 2023)'
  resource: https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160571/1/Guarana-Brasil50Alimentos.pdf
  license: Institutional publication
- id: nina-ufam-roasting
  title: 'Processos de secagem e torrefação na qualidade do pó de sementes de guaraná da cv. BRS Maués'
  resource: https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1190279/1/39938.pdf
  license: Institutional publication
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/guarana.md
  claims:
  - id: harvest-guarana-cadence-indicator
    kind: recommendation
    statement: Harvest twice weekly during ripening by clipping whole clusters with pruners once at least 50% of capsules are yellow-to-red and split exposing the black-and-white seed/aril, or hand-picking individual open capsules to prevent seed drop onto contaminated soil.
    applies_when: Ripening season (commonly October–December in central Amazonas) on uneven-fruiting shrubs.
    quantity:
      property: cluster_dehiscence_threshold
      unit: '% open_capsules'
      min: 50
      max: 100
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: embrapa-rondonia-2011
      relation: supports
  - id: harvest-guarana-ferment-depulp
    kind: recommendation
    statement: Stack harvested capsules in bags or clean heaps on cement or ceramic floors inside an animal-proof shed for up to 3 days of light fermentation to soften pericarp and white aril adhesion, then depulp, wash in clean water, and separate seed lots across a 6 mm grading sieve before roasting.
    applies_when: Postharvest preparation within days of capsule harvest before fungal spoilage starts.
    quantity:
      property: aril_fermentation_window
      unit: d
      min: 1
      max: 3
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: embrapa-rondonia-2011
      relation: supports
  - id: harvest-guarana-roast-moisture
    kind: recommendation
    statement: Slow-roast size-graded seed lots separately with constant stirring over gentle fire—requiring 4 to 5 hours in clay pans (`tachos de barro`) or ~3.5 hours in metal pans (`tachos metálicos`, optionally misted/watered at start to prevent scorching)—until audible seed cracking ('ponto de estalo') marks 5–7% moisture for extract buyers or 8–12% moisture for molded `bastão` paste sticks.
    applies_when: Thermal stabilization and drying of washed guarana seeds.
    quantity:
      property: clay_pan_roast_duration
      unit: h
      min: 4
      max: 5
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: embrapa-rondonia-2011
      relation: qualifies
    - source_id: nina-ufam-roasting
      relation: qualifies
  - id: harvest-guarana-storage-safety
    kind: recommendation
    statement: Cool roasted seeds thoroughly and pack in breathable natural-fiber bags (such as burlap or jute) inside dry, ventilated storage for up to 18 months maximum, handling finished lots as concentrated caffeine ingredients (2%–6% dry weight).
    applies_when: Bulk storage and downstream sale as `guaraná em rama`, powder, or `bastão`.
    quantity:
      property: roasted_seed_storage_limit
      unit: months
      max: 18
      min: 0
    evidence:
    - source_id: embrapa-sistema-2005
      relation: supports
    - source_id: embrapa-brasil50-2023
      relation: supports
---

# Harvest and Process Guarana

This procedure governs capsule harvest, aril removal, thermal roasting, and dry storage for [Guarana](../crops/guarana.md). Clonal orchards begin bearing in Year 2 and reach full harvest rhythm from Year 3 onward (`3–5` annual pick cycles depending on cultivar and weather) [^embrapa-sistema-2005].

## Harvest Timing & Picking Technique

<a id="harvest-guarana-cadence-indicator"></a>
1. **Visual maturity cue:** Unripe green capsules turn yellow-orange to bright red and split partially along 1–3 valves, revealing glossy black seeds partially clasped by a fleshy white aril ("open-eye" appearance) [^embrapa-sistema-2005] [^embrapa-brasil50-2023].
2. **Twice-weekly harvest passes:** Because clusters mature unevenly on the same bush, inspect and pick **at least twice per week** so ripe seeds do not drop onto bare soil and pick up mold or dirt [^embrapa-sistema-2005] [^embrapa-rondonia-2011].
3. **Cluster vs. individual picking:** Use pruning shears to snip whole clusters (`cachos`) only when **≥50% of capsules on the cluster have split open**; on earlier clusters, pull only ripe open fruits by hand and leave green/yellow closed capsules to finish ripening on the shoot [^embrapa-sistema-2005]. Immediately discard any dropped soil-contacted seed separately from clean primary harvest lots.

## Short Fermentation, Depulping & Size Grading

<a id="harvest-guarana-ferment-depulp"></a>
1. **Sanitary clean-floor fermentation (≤3 days):** Pile or sack picked fruits inside an enclosed shed on **washed cement or ceramic tile floors** (never bare soil accessible to rodents, birds, or livestock) for **up to 3 days** (2–3 days in Rondônia protocols) [^embrapa-sistema-2005] [^embrapa-rondonia-2011]. Light enzymatic/microbial fermentation loosens both the colored outer husk and the mucilaginous white aril.
2. **Depulping & washing:** Rub manually or pass through a mechanical depulper (`despolpadeira`), then wash seeds thoroughly in clean potable water until all white aril and husk fragments float or rinse away [^embrapa-sistema-2005] [^embrapa-rondonia-2011]. (If collecting fresh seed purely for `BRS-Noçoquém` sowing rather than beverage roasting, skip fermentation heating and sow immediately upon washing so recalcitrant viability is preserved.)
3. **Sieve classification:** Pass washed wet seeds over a **6 mm wire sieve** to separate large and small seed fractions prior to heating so each batch roasts evenly without small seeds burning while large cores remain wet [^embrapa-sistema-2005].

## Roasting, Sun-Drying Options & Product Forms

<a id="harvest-guarana-roast-moisture"></a>
1. **Slow-pan roasting (`torrefação`):** Load uniform size-graded batches into traditional **clay pans (`tachos de barro`, 4–5 hours)** or **metal/iron pans (`tachos metálicos`, ~3.5 hours)** over gentle steady heat, stirring continuously [^embrapa-sistema-2005]. Because iron heats faster and hotter than clay, Embrapa notes producers may add a splash of water at the start of metal-pan runs to prevent initial seed scorching [^embrapa-sistema-2005]. Recent UFAM/Embrapa `BRS Maués` trials confirmed both clay and metal pan roasting preserve caffeine stability equally well, leaving pan choice to local craft and fuel availability [^nina-ufam-roasting].
2. **Moisture endpoints by product type:**
   - **Beverage extract & whole `guaraná em rama` (5–7% moisture):** Stop roasting at the audible **"ponto de estalo"** (cracking sound as inner moisture drops to 5–7%), the industrial specification for extract and soda buyers [^embrapa-sistema-2005].
   - **Traditional `guaraná em bastão` (8–12% moisture):** Stop roasting slightly higher at 8–12% moisture, winnow off brittle outer seed hulls (`casquilho`), crush and pound with a little water into cohesive paste, shape cylindrical sticks, and slowly smoke-dehydrate over extended curing fires before grating for consumption [^embrapa-sistema-2005].
   - **Sun-drying conflict/note:** Rondônia extension guidance also permits solar patio/tarp drying or cacao/coffee dryers down to 10–12% moisture as an alternative to direct pan roasting, though UFAM trials on `BRS Maués` measured higher residual moisture in solar-dried lots and confirmed pan roasting produces finished guarana powder with better dry stability [^embrapa-rondonia-2011] [^nina-ufam-roasting].

## Packaging, Storage & Stimulant Handling

<a id="harvest-guarana-storage-safety"></a>
1. **Cooling & breathable sacks:** Cool roasted `em rama` seeds completely to ambient temperature before bagging in **aerated natural-fiber sacks (jute or burlap / `aniagem`)** stored off the floor in dry, airy warehouses; discard or downgrade any lot held past **18 months** or showing moisture reabsorption [^embrapa-sistema-2005].
2. **Food safety & stimulant dosing:** Maintain strict shed exclusion during the 1–3 day wet fermentation step to avoid animal contamination, never scorch batches in high-heat metal pans, and treat guarana powder and `bastão` as **concentrated botanical caffeine products (2%–6% dry weight, commonly 3.5%–4%, roughly 2–3× roasted coffee beans)** requiring portion control and clear consumer labeling [^embrapa-rondonia-2011] [^embrapa-brasil50-2023].

[^embrapa-sistema-2005]: Pereira JCR (ed.) 2005 — *Cultura do Guaranazeiro no Amazonas* (4th ed., Embrapa Amazônia Ocidental) ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/678408/1/SistemaProdGuarana.pdf))
[^embrapa-rondonia-2011]: Costa & Ferreira 2011 — *Instruções para o cultivo do guaranazeiro em Rondônia* ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/bitstream/doc/950541/1/folderguaranazeiro.pdf))
[^embrapa-brasil50-2023]: Embrapa 2023 — *Brasil em 50 Alimentos: Guaraná* ([infoteca.cnptia.embrapa.br](https://www.infoteca.cnptia.embrapa.br/infoteca/bitstream/doc/1160571/1/Guarana-Brasil50Alimentos.pdf))
[^nina-ufam-roasting]: Nina et al. UFAM/Embrapa — *Processos de secagem e torrefação na qualidade do pó de sementes de guaraná cv. BRS Maués* ([alice.cnptia.embrapa.br](https://www.alice.cnptia.embrapa.br/alice/bitstream/doc/1190279/1/39938.pdf))
