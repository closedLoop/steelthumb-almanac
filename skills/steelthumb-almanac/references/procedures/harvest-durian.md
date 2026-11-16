---
type: Procedure
title: Harvest, Ripen, and Handle Durian
description: Maturity indices for Durio zibethinus, separating natural abscission collection from pre-drop tree-cut harvesting, avoiding sub-15 °C chilling injury, preventing postharvest Phytophthora fruit rot, and managing spine and alcohol-ALDH safety risks.
status: draft
sources:
- id: ctahr-fn53
  title: "Durian for Hawai'i (F_N-53) — Love, Gasik, & Paull (2019), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-53.pdf
- id: ctahr-fn27
  title: "Durian: Postharvest Quality-Maintenance Guidelines (F_N-27) — Paull & Ketsa (2014), UH-CTAHR"
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-27.pdf
- id: itfnet-harvest
  title: Durian Harvesting Practices — International Tropical Fruits Network (ITFNet)
  resource: http://www.itfnet.org/gfruit/Templates%20English/durian.harvest.htm
- id: aciar-phytophthora
  title: "Phytophthora Diseases of Durian and Durian-Decline Syndrome (ACIAR Monograph 114) — O'Gara et al. (2004)"
  resource: https://era.dpi.qld.gov.au/id/eprint/10667/1/Phytophthora%20diseases%20of%20durian%2C%20and%20durian-decline%20syndrome%20in%20northern%20Queensland%2C%20Australia.pdf
- id: maninang-2009
  title: Alcohol-metabolizing enzyme inhibition by durian fruit extract and diethyl disulfide — Maninang, Lizada, & Gemma (2009)
  resource: https://phtnet.agri.cmu.ac.th/research/download/pdf/mh843.pdf
- id: lu-2018
  title: Aroma-active volatile sulfur compounds and odorants in durian pulp — Lu et al. (2018, PMC6100591)
  resource: https://pmc.ncbi.nlm.nih.gov/articles/PMC6100591/
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/durian.md
  claims:
  - id: harvest-maturity-indices
    kind: descriptive
    statement: 'Durian fruit mature in 85–155 days after anthesis depending on cultivar and elevation; ripe or ready-to-cut indices include a swollen peduncle abscission ring, pronounced groove/suture ridges, flexible spine tips, dull hollow tapping resonance, clear-sweet stem exudate, and at least 32% pulp dry matter (Monthong).'
    quantity:
      property: days_from_anthesis_to_maturity
      unit: days
      min: 85
      max: 155
      basis: cultivar span from early types (e.g. Kradum Thong/Chanee ~85–115 d) to late types (Monthong ~120–155 d)
    evidence:
    - source_id: ctahr-fn27
      relation: supports
      locator: Maturity Indices (p. 1; >=32% dry matter Monthong, 85–150+ days)
    - source_id: ctahr-fn53
      relation: supports
      locator: Harvesting indices and dry matter criteria (pp. 15–16)
  - id: abscission-vs-tree-cut-routes
    kind: descriptive
    statement: 'Malaysian and Indonesian orchards typically gather naturally abscised fruit once or twice daily (suspended on tied cords or caught in nets, yielding a short 2–3 day peak eating window), whereas Thai commercial growers cut peduncles 3–4 cm above the abscission zone at ~85% maturity (~3–7 days pre-drop) and lower fruit in rope baskets for 7–8 day ambient shipping and controlled ripening.'
    evidence:
    - source_id: itfnet-harvest
      relation: supports
      locator: Natural drop vs Thai cut-peduncle rope lowering methods
    - source_id: ctahr-fn27
      relation: supports
      locator: Harvest systems, stem cut 3–4 cm above abscission zone, shelf life 2–3 d vs 7–8 d (pp. 1–2)
    - source_id: ctahr-fn53
      relation: supports
      locator: Malaysia natural-abscission vs Thailand cut-and-ripen routes (pp. 15–17)
  - id: temperature-chilling-threshold
    kind: recommendation
    statement: 'Store intact durians at 15 °C (59 °F) with 85–95% relative humidity; avoid temperatures below 15 °C (such as 13 °C or standard cold rooms), which induce chilling injury characterized by blackening spine tips and grooves, unsoftened starch-locked arils, and accelerated fungal decay.'
    quantity:
      property: postharvest_storage_min_temp
      unit: degC
      value: 15
      basis: minimum safe intact-fruit holding temperature avoiding chilling injury
    evidence:
    - source_id: ctahr-fn27
      relation: supports
      locator: Optimum Storage Conditions and Chilling Injury (pp. 2–3)
    - source_id: ctahr-fn53
      relation: supports
      locator: Postharvest storage threshold 15 °C / 59 °F (p. 17)
  - id: pre-postharvest-rot-hygiene
    kind: recommendation
    statement: 'Keep dropped or cut durians off bare wet orchard soil and cull any husks showing expanding dark water-soaked Phytophthora lesions or stem-end rot so sporulating husks do not contaminate packed cartons.'
    evidence:
    - source_id: aciar-phytophthora
      relation: supports
      locator: Pre- and postharvest Phytophthora fruit rot sanitation
    - source_id: ctahr-fn27
      relation: supports
      locator: Postharvest Pathological Disorders (p. 3)
  - id: handling-and-co-consumption-safety
    kind: recommendation
    statement: 'Protect hands and arms with thick gloves when catching, loading, and prying sharp spiny husks open along carpel sutures; verify regulatory approval before using ethephon stem-dips (not permitted postharvest in US markets); and advise consumers never to combine durian with alcohol due to volatile-sulfur ALDH inhibition.'
    evidence:
    - source_id: ctahr-fn27
      relation: supports
      locator: Ethylene/ethephon regulatory restriction in US and suture handling (p. 2)
    - source_id: ctahr-fn53
      relation: supports
      locator: Spine handling and ethephon note (pp. 16–17)
    - source_id: maninang-2009
      relation: supports
      locator: Inhibition of ALDH by durian extract and diethyl disulfide
    - source_id: lu-2018
      relation: supports
      locator: Major volatile sulfur odorants in ripe durian arils
---

# Harvest, Ripen, and Handle Durian

Maturity confirmation, contrasting drop-collection vs tree-cut harvesting, chilling-safe storage, and consumer safety for [durian](../crops/durian.md).

## Reading maturity indices

<a id="harvest-maturity-indices"></a>
Depending on cultivar and heat units, durian fruit reach physiological maturity in **`85–155 days` after bloom** (`~85–115 d` early cultivars like `'Chanee'`/`'Kradum Thong'`; `~120–155 d` later selections like `'Monthong'`).[^ctahr-fn27][^ctahr-fn53] Combine multiple field checks rather than calendar days alone:
- **Peduncle & abscission zone:** The stem bulb above the abscission groove swells noticeably, and cutting or pricking near the stem yields clear, slightly sweet sap rather than thick cloudy sap.[^ctahr-fn27][^ctahr-fn53]
- **Husks, spines & acoustic tap:** Carpel seams darken and furrow clearly, adjacent spines flex under finger pressure, and rapping the shell with a stick shifts from a sharp high ring to a deep, dull hollow thud.[^ctahr-fn53]
- **Dry matter (`>=32%`):** Commercial `'Monthong'` standards verify at least `32%` pulp dry matter before cutting to ensure full sweetness and aroma upon ripening.[^ctahr-fn27]

## Natural abscission vs tree-cut harvest

<a id="abscission-vs-tree-cut-routes"></a>
Choose the harvest system aligned with market distance and cultivar style:
- **Natural abscission (Malaysia / Indonesia):** Suspend individual fruits by cord tied to branches or stretch cushioning nets beneath canopies and gather dropped fruit once or twice daily at dawn and afternoon. Full-tree-ripened fruit achieve peak aromatic complexity immediately but split quickly and last only **`2–3 days`** at ambient temperatures.[^itfnet-harvest][^ctahr-fn27][^ctahr-fn53]
- **Pre-drop tree cut (Thailand):** Climb and sever peduncles **`3–4 cm` above the abscission ring** at `~85%` physiological maturity (`~3–7 days` before natural drop) and lower fruit by basket/rope—never dropping fruit to the ground. Unabscised fruit withstand `7–8 days` transit and ripen in `2–6 days` at `25–28 °C`.[^itfnet-harvest][^ctahr-fn27][^ctahr-fn53] (In Asia, ethephon stem-smears are sometimes applied to synchronize ripening, though **ethephon is not approved as a postharvest dip in the United States**.)[^ctahr-fn27][^ctahr-fn53]

## Storage, chilling injury, and rot hygiene

<a id="temperature-chilling-threshold"></a>
Durian is sharply chilling-sensitive: hold intact mature fruit at **`15 °C` (`59 °F`) and `85–95% RH`** (`~2–3 weeks` for hard-cut `'Monthong'`, far shorter once softened).[^ctahr-fn27][^ctahr-fn53] Storing below `15 °C` (e.g. `<=13 °C` cold rooms) induces chilling injury—blackening spine tips and valleys, blocking starch-to-sugar conversion so arils stay firm and tasteless, and inviting postharvest decay.[^ctahr-fn27][^ctahr-fn53] For longer preservation, scoop intact edible arils and freeze them at `-18 °C` in aroma-barrier packaging.[^ctahr-fn53]

<a id="pre-postharvest-rot-hygiene"></a>
Prevent fallen husks from resting on wet mud—where soilborne *Phytophthora palmivora* zoospores penetrate wounded spines or stem ends within hours—and exclude any fruit showing expanding water-soaked brown husk blotches or white mycelial bloom from packed crates.[^aciar-phytophthora][^ctahr-fn27]

## Spine and food-pairing safety

<a id="handling-and-co-consumption-safety"></a>
<a id="handling-cautions"></a>
Wear heavy leather gloves when tying, catching, and opening durians: split fruit along the carpel suture ridge from the blossom apex with a stout wedge or heavy knife rather than hacking sideways into rigid pyramidal spines.[^ctahr-fn53] Advise eaters—and label market stalls—**not to consume alcohol with or immediately after durian**, because fruit extracts and volatile diethyl disulfide inhibit aldehyde dehydrogenase (ALDH) activity up to `~70%` in laboratory assays, elevating risk of toxic acetaldehyde flushing and nausea.[^maninang-2009][^lu-2018]

[^ctahr-fn53]: [Love, Gasik, & Paull (2019) — Durian for Hawai'i, UH-CTAHR F_N-53](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-53.pdf)
[^ctahr-fn27]: [Paull & Ketsa (2014) — Durian: Postharvest Quality-Maintenance Guidelines, UH-CTAHR F_N-27](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-27.pdf)
[^itfnet-harvest]: [ITFNet — Durian Harvesting Practices](http://www.itfnet.org/gfruit/Templates%20English/durian.harvest.htm)
[^aciar-phytophthora]: [O'Gara et al. (2004) — Phytophthora Diseases of Durian and Durian-Decline Syndrome, ACIAR Monograph 114](https://era.dpi.qld.gov.au/id/eprint/10667/1/Phytophthora%20diseases%20of%20durian%2C%20and%20durian-decline%20syndrome%20in%20northern%20Queensland%2C%20Australia.pdf)
[^maninang-2009]: [Maninang, Lizada, & Gemma (2009) — Durian extract & diethyl disulfide ALDH inhibition, Food Chem.](https://phtnet.agri.cmu.ac.th/research/download/pdf/mh843.pdf)
[^lu-2018]: [Lu et al. (2018) — Volatile sulfur compounds and odorants in durian pulp (PMC6100591)](https://pmc.ncbi.nlm.nih.gov/articles/PMC6100591/)
