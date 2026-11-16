---
type: Procedure
title: Establish and maintain jaboticaba
description: Cultivar and propagation choice, acidic soil/container preparation, steady irrigation to trigger bloom flushes, gentle feeding, and rust/chlorosis diagnostics for Plinia cauliflora.
status: draft
tags:
- procedure
- establishment
- jaboticaba
- myrtaceae
sources:
- id: morton-jaboticaba
  title: 'Julia F. Morton — Jaboticabas (Myrciaria cauliflora Berg.), Fruits of Warm Climates, 1987'
  resource: https://hort.purdue.edu/newcrop/morton/jaboticabas.html
- id: uf-hs1519
  title: 'Ajay Das and Jianjun Chen — Jaboticaba: A Unique Fruit Tree for Florida Home Gardeners, UF/IFAS Extension HS1519 (2026)'
  resource: https://ask.ifas.ufl.edu/publication/HS1519/pdf
- id: uf-gs-jaboticaba
  title: 'UF/IFAS Gardening Solutions — Jaboticaba (Plinia cauliflora)'
  resource: https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/trees/jaboticaba/
- id: nparks-cauliflora
  title: 'Singapore NParks Flora & Fauna Web — Plinia cauliflora (DC.) Kausel'
  resource: https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3216
- id: ctahr-fn49
  title: 'Ken Love, Robert E. Paull, Alyssa Cho, and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, UH-CTAHR F_N-49, July 2017'
  resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/jaboticaba.md
  claims:
  - id: material-and-pollination
    kind: recommendation
    statement: 'Select grafted (top cleft or side-veneer on Plinia cauliflora rootstock) or air-layered plants—or precocious ''Red Hybrid'' types—when earlier bearing is required, and plant more than one tree where space allows because cross-pollination boosts yield over solitary trees.'
    applicability:
      conditions: 'Polyembryonic seeds cleaned of mucilage germinate in 20–60 days (4–6 shoots per seed) but take 8–15 years to fruit; stem cuttings root at only ~10%.'
    evidence:
    - source_id: uf-hs1519
      relation: supports
      locator: Planting, p. 2
    - source_id: morton-jaboticaba
      relation: supports
      locator: Varieties, Pollination, Propagation, and Culture
    - source_id: ctahr-fn49
      relation: supports
      locator: Apomictic seeds p. 2 and Table 1 p. 4
  - id: site-and-acid-soil
    kind: recommendation
    statement: 'Plant in deep, rich, moist, salt-free acidic soil (pH 5.0–6.0) under full sun or light canopy shade, wind-protected, and clear of driveways or walkways that dark dropped berries stain; use acidified containers or biannual sulfur plus acidic peat/pine compost where soil is calcareous.'
    applicability:
      conditions: 'Hardiness USDA Zones 9a–11; prolonged freezes below -2 °C (28.4 °F) injure canopy, though brief radiation drops to -3.3 °C (26 °F) have been endured in southern Florida.'
    evidence:
    - source_id: uf-hs1519
      relation: supports
      locator: Introduction, Planting, Fertilization, and Climate, pp. 1–4
    - source_id: uf-gs-jaboticaba
      relation: supports
      locator: Planting and Care
    - source_id: morton-jaboticaba
      relation: supports
      locator: Climate and Soil
  - id: spacing-and-containers
    kind: recommendation
    statement: 'Space backyard trees 3–4.5 m (10–15 ft) apart or 9 m (30 ft) in large Brazilian-style plantations, surround trunks with shallow mulch or low groundcover rather than deep burial, and grow long-term in containers (equal acid muck, vermiculite/perlite, and peat) where soils are alkaline or space is limited.'
    applicability:
      conditions: 'Shallow fine feeder roots occupy the top soil profile and adapt well to progressive container upsizing.'
    evidence:
    - source_id: uf-hs1519
      relation: supports
      locator: Planting, p. 2
    - source_id: uf-gs-jaboticaba
      relation: supports
      locator: Planting and Care
    - source_id: morton-jaboticaba
      relation: supports
      locator: Culture
    quantity:
      property: orchard_plantation_spacing
      unit: m
      value: 9.0
  - id: irrigation-nutrition-pruning
    kind: recommendation
    statement: 'Keep soil evenly moist with drip irrigation (triggering multiple dry-season bloom flushes while shielding flowers from prolonged rain), apply gentle low-salt organic slow-release fertilizer (e.g., 4-3-4 + Ca/Mg/S) 3 times per year outside rainy summer months, and thin only crossing limbs/suckers so sunlight reaches main fruiting trunks.'
    applicability:
      conditions: 'Avoid excess nitrogen (salt burn) and avoid removing large mature trunk/limb wood that carries cauliflorous buds.'
    evidence:
    - source_id: uf-hs1519
      relation: supports
      locator: Irrigation, Fertilization, and Pruning, pp. 3–4
    - source_id: morton-jaboticaba
      relation: supports
      locator: Culture and Season
  - id: diagnostics-rust-chlorosis
    kind: descriptive
    statement: 'Distinguish rainy-period floral/fruit fungal rust (yellow-to-dark-brown spots on ''Sabará'' vs. resistant ''Paulista'', mitigated by dry-season irrigation and copper soap just after set) from drought leaf-tip browning, wind lean from shallow roots, and alkaline iron chlorosis (noting that chelated Zn retarded growth and chelated Mn halted growth/caused defoliation in container seedlings).'
    applicability:
      conditions: 'Differential field and container troubleshooting; chelated Fe without Zn/Mn excess helps chlorosis.'
    evidence:
    - source_id: uf-hs1519
      relation: supports
      locator: Irrigation, Fertilization, Climate, and Diseases and Pest Management, pp. 3–4
    - source_id: morton-jaboticaba
      relation: supports
      locator: Varieties, Culture (Ackerman container trial), and Pests and Diseases
---

# Establish and maintain jaboticaba

Applies to [jaboticaba](../crops/jaboticaba.md) (*Plinia cauliflora* and related fruiting *Plinia* spp.).

## 1. Material choice, grafting, and pollination

<a id="material-and-pollination"></a>
- **Choose clonal or precocious stock when fruiting speed matters:** Standard seedlings linger in a juvenile phase for 8–10 (up to 15) years.[^uf-hs1519][^morton-jaboticaba] Top-cleft or side-veneer grafts onto *P. cauliflora* rootstock, air-layers, or `'Red Hybrid'` (*P. cauliflora × aureana*) selections begin cropping noticeably sooner (3–5 years for `'Red Hybrid'`; ~7 years documented for grafts), whereas leafy cuttings root poorly (~10%).[^uf-hs1519][^morton-jaboticaba]
- **Sowing recalcitrant seed cleanly:** Scrub off pulp mucilage and sow immediately (viability plunges past ~10 days dry room storage); polyembryonic seeds germinate in 20–60 days yielding 4–6 shoots (including clonal nucellar shoots alongside occasional zygotic variants).[^uf-hs1519][^morton-jaboticaba][^ctahr-fn49]
- **Cross-pollination:** Group two or more trees or mixed cultivars when possible—solitary trees routinely bear sparser crops than grouped trees.[^morton-jaboticaba]

## 2. Site selection, pH, and container adaptation

<a id="site-and-acid-soil"></a>
Target USDA Zones 9a–11 in warm microclimates (east- or south-facing shelter where prolonged freezes drop toward -2 °C / 28.4 °F), full sun or light canopy shade (young plants thrive under oak canopy or 30–60% shade cloth), and shelter from strong winds that tilt shallow-rooted crowns.[^uf-hs1519] Avoid coastal salt exposure and keep canopies away from paved patios or walkways where fallen maroon-black berries stain.[^uf-gs-jaboticaba][^uf-hs1519]

Aim for deep, rich, well-drained **acidic soil (pH 5.0–6.0)**.[^uf-hs1519][^nparks-cauliflora] On calcareous limestone soils—where unamended seedlings remain dwarfed—either work in biannual elemental sulfur plus gypsum and pine/peat/oak compost, or grow long-term in containers.[^uf-hs1519][^uf-gs-jaboticaba][^morton-jaboticaba]

<a id="spacing-and-containers"></a>
- **Field spacing:** Space small home-garden trees 3–4.5 m (10–15 ft) apart, expanding toward 9 m (30 ft) if growing spreading Brazilian plantation types long-term.[^uf-hs1519][^morton-jaboticaba] Keep shallow mulch or low groundcover around the base so lower trunks stay visible and easy to pick.[^uf-gs-jaboticaba]
- **Container potting:** Jaboticaba's dense surface feeder roots tolerate root-restriction well (even hastening bloom); grow in acidic mixes such as equal parts acid sandy muck, vermiculite/perlite, and peat with frequent drip watering (e.g., every 2 days) and slow-release balanced fertilizer.[^uf-hs1519][^morton-jaboticaba]

## 3. Steady moisture, gentle feeding, and trunk-clearing pruning

<a id="irrigation-nutrition-pruning"></a>
- **Drip irrigation drives flushes:** Never let topsoil dry out—short drought desiccates flowers and browns leaf tips.[^uf-hs1519][^morton-jaboticaba] After a cool dry rest, steady dry-season irrigation promotes synchronous trunk blooms while avoiding rainy-season rust.[^uf-hs1519][^morton-jaboticaba]
- **Low-salt feeding:** Jaboticaba burns easily from soluble nitrogen salts.[^uf-hs1519] Apply mild organic or slow-release 4-3-4 (with ~5% Ca/Mg/S) three times yearly outside peak summer heavy rains (or slow-release 14-14-14 in controlled container mixes).[^uf-hs1519][^morton-jaboticaba]
- **Light structural pruning:** Wait until plants reach ~0.6–0.9 m (2–3 ft) in 3-gallon pots; remove root suckers if single-trunk form is wanted, and thin crossing interior twigs just enough to admit light onto the bark—never saw off thick fruiting scaffold branches.[^uf-hs1519]

## 4. Diagnostics

<a id="diagnostics-rust-chlorosis"></a>
- **Yellow-to-dark-brown circular spots on flowers/young fruits in rainy weather:** Fungal **rust** (severe on `'Sabará'`, resisted by `'Paulista'`). Fruit remains edible if mild; prevent via dry-season irrigation shifting and copper soap applied on tiny fruits just after set.[^morton-jaboticaba][^uf-hs1519]
- **Interveinal yellowing in neutral/alkaline soil:** Iron chlorosis—apply chelated iron spray/drench and acidify root zone, but **do not blanket-drench container seedlings with chelated zinc or manganese**, as Ackerman's trial documented growth retardation from chelated Zn and growth arrest/defoliation from chelated Mn.[^uf-hs1519][^morton-jaboticaba]
- **Leaf-tip browning or leaning trunk:** Tip burn signals acute drought or salt injury; leaning after gales reflects shallow anchoring roots requiring staking rather than root-rot collapse (mature trees even survive brief flooding up to a month if drained afterward).[^uf-hs1519]

[^morton-jaboticaba]: [Julia F. Morton — Jaboticabas (Myrciaria cauliflora Berg.), Fruits of Warm Climates, 1987](https://hort.purdue.edu/newcrop/morton/jaboticabas.html).
[^uf-hs1519]: [Ajay Das and Jianjun Chen — Jaboticaba: A Unique Fruit Tree for Florida Home Gardeners, UF/IFAS Extension HS1519 (2026)](https://ask.ifas.ufl.edu/publication/HS1519/pdf).
[^uf-gs-jaboticaba]: [UF/IFAS Gardening Solutions — Jaboticaba (Plinia cauliflora)](https://gardeningsolutions.ifas.ufl.edu/plants/trees-and-shrubs/trees/jaboticaba/).
[^nparks-cauliflora]: [Singapore NParks Flora & Fauna Web — Plinia cauliflora (DC.) Kausel](https://www.nparks.gov.sg/florafaunaweb/flora/3/2/3216).
[^ctahr-fn49]: [Ken Love, Robert E. Paull, Alyssa Cho, and Andrea Kawabata — Tropical Fruit Tree Propagation Guide, UH-CTAHR F_N-49, July 2017](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf).
