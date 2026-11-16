---
type: Procedure
title: 'Establish Passionfruit: Purple vs. Yellow Selection, Rootstock, Drainage, and 8-10 ft Trellising'
description: 'How to choose compatible purple (f. edulis) vs. yellow (f. flavicarpa) Passiflora edulis stock, graft onto Fusarium-resistant rootstocks above mulch level, build heavy-duty 8-10 ft trellises, and protect shallow roots and collars.'
status: draft
sources:
- id: uh_aec345
  title: 'Passion Fruit Culture in Hawaii (Circular 345, UH Cooperative Extension)'
  resource: 'https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/AEC-345.pdf'
- id: fshs_morton_pf
  title: 'Yellow Passionfruit Ideal for Florida Home Gardens (Proc. Fla. State Hort. Soc. 80:320-330)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/100313/96281'
- id: fshs_knight_pf
  title: 'Characters Needed for Commercially Successful Passion Fruit (Proc. Fla. State Hort. Soc. 105:280-282)'
  resource: 'https://journals.flvc.org/fshs/en/article/download/92925/89114/0'
- id: morton_pf
  title: 'Fruits of Warm Climates: Passionfruit (Julia F. Morton)'
  resource: 'https://hort.purdue.edu/newcrop/morton/passionfruit.html'
- id: frontiers_med_2026
  title: 'Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps (Frontiers in Plant Science 2026)'
  resource: 'https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full'
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/passionfruit.md
  claims:
  - id: pf-yellow-self-incompatibility-stock
    kind: recommendation
    statement: 'Yellow passionfruit (Passiflora edulis f. flavicarpa) is strongly self-incompatible (1% fruit set across 1,816 selfed flowers versus 53% when cross-pollinated in Hawaii trials) and exhibits cross-incompatibility between certain clones, so plant at least two genetically distinct cross-compatible vines or seedlings rather than a single clone.'
    applicability:
      conditions: 'Passiflora edulis f. flavicarpa planted for fruiting'
    quantity:
      property: cross_pollinated_fruit_set
      unit: '%'
      value: 53
    evidence:
    - source_id: uh_aec345
      relation: supports
      locator: 'Pollination trials (1% self vs. 53% cross across 1,816 blooms)'
    - source_id: fshs_morton_pf
      relation: supports
      locator: 'pp. 324-325 (cross-incompatibility of clonal vines)'
  - id: pf-grafted-purple-rootstock
    kind: recommendation
    statement: 'Own-rooted purple passionfruit (P. edulis f. edulis) is highly vulnerable to Fusarium wilt (including F. nirenbergiae) and root-knot nematodes; graft purple scions onto resistant yellow passionfruit rootstocks and keep the graft union well above soil and mulch so scion roots cannot bypass resistance.'
    applicability:
      conditions: 'Soils with root-knot nematodes or Fusarium wilt history'
    evidence:
    - source_id: fshs_morton_pf
      relation: supports
      locator: 'Rootstocks and grafting above mulch/soil line'
    - source_id: morton_pf
      relation: supports
      locator: 'Propagation: grafting purple on yellow rootstock'
    - source_id: frontiers_med_2026
      relation: supports
      locator: 'Section 4.7 Passionfruit (Fusarium nirenbergiae)'
  - id: pf-cutting-virus-hygiene
    kind: recommendation
    statement: 'Propagating passionfruit by stem cuttings accelerates field spread of viral diseases (such as passionfruit woodiness, PeSV, PaCV, and CMV); root cuttings only from virus-indexed clean mother plants or grow disease-free seedling rootstocks.'
    applicability:
      conditions: 'Vegetative nursery propagation'
    evidence:
    - source_id: frontiers_med_2026
      relation: supports
      locator: 'Section 4.7 Passionfruit (vegetative cutting viral transmission)'
  - id: pf-trellis-height-load
    kind: recommendation
    statement: 'Construct permanent passionfruit trellises 8-10 ft high using braced 10 ft posts buried 3 ft deep and 8-9 gauge wire capable of carrying at least 300 lb per 20-ft crossbar span, spaced 10-20 ft in-row by 10-11 ft between rows; low 4-5 ft trellises bunch foliage onto the soil and sharply depress yields.'
    applicability:
      conditions: 'Open-field trellised commercial and home rows'
    quantity:
      property: trellis_height
      unit: ft
      min: 8
      max: 10
    evidence:
    - source_id: uh_aec345
      relation: supports
      locator: 'Trellis construction (>=300 lb/20-ft span, 8-10 ft high)'
    - source_id: morton_pf
      relation: qualifies
      locator: 'Planting and Trellising (spacing 10-20 x 10-11 ft)'
  - id: pf-collar-root-protection
    kind: recommendation
    statement: 'Keep a clean weed-free basin under passionfruit rows for drop-harvest sanitation, pulling weeds near the trunk by hand rather than mowing or string-trimming because shallow feeder roots and tender basal stem bark suffer fatal base rot when nicked.'
    applicability:
      conditions: 'Under-trellis weed control around established vines'
    evidence:
    - source_id: fshs_morton_pf
      relation: supports
      locator: 'Care and base-rot mechanical injury warning'
    - source_id: uh_aec345
      relation: supports
      locator: 'Clean cultivation under trellises'
---
This procedure guides establishment of [passionfruit](../crops/passionfruit.md) (*Passiflora edulis*) from form selection and grafting through heavy-duty trellis assembly and young-vine training.

## 1. Choose Compatible Material & Rootstocks

- <a id="pf-yellow-self-incompatibility-stock"></a>**Self-fertile purple/hybrids vs. self-incompatible yellow (*f. flavicarpa*):** Most purple cultivars and selected red/purple hybrids (such as `'Possum Purple'`) set fruit with their own pollen, though cross-pollination can still increase size.[^uh_aec345][^fshs_knight_pf] By contrast, yellow passionfruit (*P. edulis* f. *flavicarpa*) is strongly **self-incompatible**—Hawaii trials recorded just 1% set across 1,816 self-pollinated flowers versus 53% set when cross-pollinated—and also exhibits clonal cross-incompatibility groups, so always interplant at least two genetically distinct cross-compatible vines or seedlings when growing *f. flavicarpa*.[^uh_aec345][^fshs_morton_pf]
- <a id="pf-grafted-purple-rootstock"></a>**Graft purple scions onto yellow rootstock:** Because own-rooted purple vines are highly susceptible to *Fusarium* vascular wilt and root-knot nematodes, graft purple scions onto *Fusarium*/nematode-resistant yellow passionfruit seedling rootstocks and plant with the **graft union well above finished grade and organic mulch**; burying the union lets the susceptible purple scion root into soil and lose disease protection.[^fshs_morton_pf][^morton_pf][^frontiers_med_2026]
- <a id="pf-cutting-virus-hygiene"></a>**Virus-clean propagation:** Although stem cuttings root reliably, vegetative propagation rapidly multiplies latent viruses (PeSV, PaCV, CMV, and woodiness complexes); take cuttings strictly from virus-indexed stock or raise clean rootstock seedlings from fresh washed seed.[^frontiers_med_2026]

## 2. Prepare Site Drainage, Soil pH, Windbreaks & Frost Margins

- **Drainage first:** Passionfruit adapts to sandy loams through moderately fertile loams provided water never puddles; standing water invites *Pythium splendens* root rot and is a primary cause of plantation failure.[^uh_aec345][^morton_pf] On heavy soils or high-rainfall sites (>85 in annual rain is poorly suited without surface drainage), bed rows on raised ridges and avoid compacted hollows.[^uh_aec345]
- **pH and lime:** Aim for `pH 6.5–7.5` (lime strongly acidic soils based on a soil test) and supplement balanced fertilizer plus foliar minor elements on deficient sands or limestone soils.[^morton_pf][^uh_aec345][^fshs_morton_pf]
- **Windbreaks & mild frost protection:** Plant windbreaks on exposed sites so gales neither snap young leaders nor whip heavy trellis spans.[^uh_aec345] Where occasional light frosts occur (cool subtropical margins), insulate the lower 3 ft of the main stem (for example with fiberglass wrap); Florida yellow and purple vines whose canopies froze back still regrew strongly from shielded basal trunks.[^fshs_morton_pf]

## 3. Build an 8–10 ft High-Load Trellis

- <a id="pf-trellis-height-load"></a>**Post, wire, and spacing specs:** Avoid flimsy 4–5 ft backyard fences—low trellises pile thick drooping curtains onto the ground, shade lower buds, and depress yields.[^uh_aec345] Use decay-resistant or preservative-treated **10 ft posts set 3 ft deep** (leaving 7 ft net height above ground; Hawaii commercial I-trellises reach **8–10 ft** to maximize sunlit curtain area and make fallen-fruit gathering easier).[^uh_aec345][^morton_pf] Brace end posts with deadmen/anchors, fit 3 ft top crossbars on T-trellises (supporting `>= 300 lb` per 20-ft section), and tension 8–9 gauge galvanized wire through drilled holes or secure staples.[^uh_aec345]
- **Plant spacing:** Set vines **10–20 ft apart in rows spaced 10–11 ft apart** (`~10 ft` minimum spacing on standard T-trellises; wider spacing reduces crowding and foliar *Alternaria* pressure in humid climates).[^uh_aec345][^morton_pf]

## 4. Plant, Train Leaders, and Protect the Collar

1. **Transplant depth & initial support:** Transplant young potted vines (`~6–12 in` tall or well-rooted grafts) when soil is warm and moist, keeping any graft union clear of soil and mulch.[^uh_aec345][^fshs_morton_pf] Train 1–2 sturdy main stems vertically to the top wires using light twine, thin bamboo stakes, or tie wires, pinching side shoots below wire height until leaders reach the top.[^uh_aec345]
2. **Prevent canopy dragging:** Once vines spread along top wires, keep hanging tendrils/runners trimmed off the ground so pests and ants cannot bridge soil to canopy and dropped fruit rolls cleanly into the harvest alley.[^uh_aec345]
3. <a id="pf-collar-root-protection"></a>**Basal collar hygiene:** Maintain clean weeded strips under trellises so fallen fruit stays visible and dry, **pulling weeds near the trunk strictly by hand**—never run mowers or string trimmers close to the stem base because passionfruit roots sit shallowly near the surface and bark nicks trigger fatal collar/base rot.[^fshs_morton_pf][^uh_aec345]

[^uh_aec345]: E. K. Akamine et al., *Passion Fruit Culture in Hawaii* (UH Cooperative Extension Circular 345) (`https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/AEC-345.pdf`).
[^fshs_morton_pf]: Julia F. Morton, *Yellow Passionfruit Ideal for Florida Home Gardens* (*Proc. Fla. State Hort. Soc.* 80:320-330, 1967) (`https://journals.flvc.org/fshs/en/article/download/100313/96281`).
[^fshs_knight_pf]: Robert J. Knight, Jr., *Characters Needed for Commercially Successful Passion Fruit* (*Proc. Fla. State Hort. Soc.* 105:280-282, 1992) (`https://journals.flvc.org/fshs/en/article/download/92925/89114/0`).
[^morton_pf]: Julia F. Morton, *Fruits of Warm Climates: Passionfruit* (Purdue NewCROP) (`https://hort.purdue.edu/newcrop/morton/passionfruit.html`).
[^frontiers_med_2026]: *Tropical fruits in the Mediterranean Basin: current research status, priorities, and knowledge gaps* (*Frontiers in Plant Science*, 2026) (`https://www.frontiersin.org/journals/plant-science/articles/10.3389/fpls.2026.1817537/full`).
