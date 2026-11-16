---
type: Procedure
title: 'Establish Lychee (Clonal Propagation, Site Preparation, Planting, and Flush Control)'
status: draft
license: MIT
sources:
  - id: ctahr_lychee_fn2
    kind: extension-guide
    title: 'UH-CTAHR F&N-2: Growing Lychee in Hawaii (Zee, Yen, and Nishina 1999)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-2.pdf
  - id: uf_hs6_lychee
    kind: extension-guide
    title: 'UF/IFAS Extension HS6: Lychee Growing in the Florida Home Landscape (Crane, Balerdi, and Maguire 2005)'
    resource: https://journals.flvc.org/edis/en/article/download/116068/114251
  - id: fao_lychee_prop
    kind: reference
    title: 'FAO: The Lychee Crop in Asia and the Pacific — Chapter 5: Propagation and Establishment'
    resource: https://www.fao.org/4/ac681e/ac681e07.htm
  - id: fao_lychee_mgmt
    kind: reference
    title: 'FAO: The Lychee Crop in Asia and the Pacific — Chapter 6: Orchard Management and Plant Husbandry'
    resource: https://www.fao.org/4/ac681e/ac681e08.htm
  - id: ctahr_fn49
    kind: extension-guide
    title: 'UH-CTAHR F&N-49: Tropical Fruit Tree Propagation Guide (Love, Bowen, and Fleming 2017)'
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
  - id: fshs_wedge_graft
    kind: study
    title: 'Highly Successful Wedge Grafting for Rambutan, Lychee, Longan, Mangosteen and Other Fruit Trees (Tabora and Atienza 2006)'
    resource: https://journals.flvc.org/fshs/en/article/download/86066/82982/0
  - id: morton_lychee
    kind: reference
    title: 'Morton (1987) Fruits of Warm Climates: Lychee (Litchi chinensis)'
    resource: https://www.hort.purdue.edu/newcrop/morton/lychee.html
steelthumb:
  ontology_version: '0.2'
  relations:
    - predicate: applies_to
      target: /crops/lychee.md
  claims:
    - id: lychee-airlayer-girdle-width
      kind: recommendation
      statement: "Select mature leafy branches 1 to 1.5 years old and remove a complete ring of bark and cambium 2.5 to 3.75 cm (1 to 1.5 in) wide, scraping the exposed wood thoroughly so vascular bridges do not regrow over the cut."
      quantity:
        property: air_layer_girdle_width
        unit: cm
        min: 2.5
        max: 3.75
        basis: 'UH-CTAHR F&N-2 (2.5-3.75 cm) and F&N-49 (2.5-3.0 cm) air-layering ring width'
      evidence:
        - source_id: ctahr_lychee_fn2
          relation: supports
        - source_id: ctahr_fn49
          relation: supports
        - source_id: fao_lychee_prop
          relation: supports
    - id: lychee-marcot-nursery-acclimation
      kind: recommendation
      statement: "Detach rooted air-layers after 2 to 3 months when white-to-creamy roots fill the sphagnum ball, remove 50 to 75 percent of lower leaves, soak brittle sphagnum rootballs gently in water for 10 to 15 minutes before potting in porous media, and hold under 50 to 70 percent shade with wind protection until two new flushes harden off."
      quantity:
        property: air_layer_rooting_duration
        unit: months
        min: 2
        max: 3
        basis: 'UH-CTAHR F&N-2 time from girdling to harvest under humid moist wrap'
      evidence:
        - source_id: ctahr_lychee_fn2
          relation: supports
        - source_id: fao_lychee_prop
          relation: supports
    - id: lychee-spacing-low-vs-high-density
      kind: recommendation
      statement: "Space traditional unpruned trees at 8 x 12 m for vigorous cultivars ('Tai So', 'Brewster'), 8 x 8 m ('Kaimana'), or 6 x 6 m ('Bosworth 3')—or at least 7.6 to 9.1 m from buildings and lines in home yards—whereas high-density orchards (300 to 1,500 trees/ha) require strict annual post-harvest pruning to stay below 3.0 to 4.6 m."
      quantity:
        property: standard_spacing_compact
        unit: m
        value: 6.0
        basis: "UH-CTAHR compact cultivar ('Bosworth 3') square spacing; vigorous cultivars use 8x8 m or 8x12 m"
      evidence:
        - source_id: ctahr_lychee_fn2
          relation: supports
        - source_id: uf_hs6_lychee
          relation: supports
        - source_id: fao_lychee_mgmt
          relation: qualifies
    - id: lychee-mounding-poor-drainage
      kind: recommendation
      statement: "Plant trees level with or slightly above native soil in holes 3 to 4 times container diameter, or elevate onto a 0.6 to 0.9 m high by 1.2 to 3.1 m wide native-soil mound wherever the water table rises within 1.2 to 2.1 m or brief flooding occurs."
      quantity:
        property: planting_mound_height
        unit: m
        min: 0.6
        max: 0.9
        basis: 'UF/IFAS HS6 mounding height above poorly drained water table'
      evidence:
        - source_id: uf_hs6_lychee
          relation: supports
        - source_id: morton_lychee
          relation: supports
    - id: lychee-postharvest-flush-cutoff
      kind: recommendation
      statement: "Limit bearing trees to one or two synchronized post-harvest flushes by feeding right after harvest, halting nitrogen fertilizers and routine irrigation by late August to late October once the final summer flush matures (unless severe wilting occurs), and resuming water only when winter panicles emerge to 10 to 13 cm."
      evidence:
        - source_id: ctahr_lychee_fn2
          relation: supports
        - source_id: uf_hs6_lychee
          relation: supports
        - source_id: fao_lychee_mgmt
          relation: supports
    - id: lychee-wedge-graft-alternative
      kind: descriptive
      statement: "Where rootstocks are desired, wedge-grafting mature-leaf terminal scions (10 to 12 cm, wrapped with parafilm or stretch plastic plus a humidifying sheath) onto 8-to-9-month third-flush seedlings achieves up to 95 percent take while matching scion-rootstock growth vigor."
      evidence:
        - source_id: fshs_wedge_graft
          relation: supports
        - source_id: fao_lychee_prop
          relation: qualifies
---
# Establish Lychee (*Litchi chinensis*)

This procedure covers clonal propagule preparation, site drainage and windbreak setup, field planting, and vegetative flush synchronization for [Lychee](../crops/lychee.md).

## Purpose and Scope

Applies to backyard specimen trees and commercial orchards using clonal air-layers (`marcots`) or grafted stock in frost-free subtropical or cooler-winter upland tropical sites[^uf_hs6_lychee][^ctahr_lychee_fn2]. It does **not** cover sowing seed for direct fruiting orchards because seedlings are heterozygous and take 10+ years to bear[^uf_hs6_lychee][^fao_lychee_prop].

## Prerequisites

- Selected site meets winter chill-dry induction without sustained freezes below `-2 °C` on young canopies or `-3 °C` on mature wood[^uf_hs6_lychee][^ctahr_lychee_fn2].
- Soil pH verified: adjust only if acid soil drops below pH `5.5` with low Mg (dolomite), or budget Fe-EDDHA soil drenches and foliar micronutrient sprays if planting in calcareous rockland[^fao_lychee_mgmt][^uf_hs6_lychee].
- Windbreak or temporary perimeter wind-screen (shade cloth on wire fencing) installed before planting shallow-rooted air-layers on windy slopes[^uf_hs6_lychee][^ctahr_fn49].
- Verified clonal nursery tree (`'Mauritius'`, `'Brewster'`, `'Kaimana'`, `'Hak Ip'`, `'Bosworth 3'`) or disease-free mother tree for marcotting[^ctahr_lychee_fn2][^uf_hs6_lychee].

## Step-by-Step Establishment

### Part A: Preparing Clonal Propagules (Air-Layering / Grafting)

1. <a id="lychee-airlayer-girdle-width"></a>**Girdle and scrape cleanly:** In spring or summer warm months, choose healthy mature branches ~1 to 2 cm thick with hardened foliage[^ctahr_lychee_fn2][^ctahr_fn49]. Cut two parallel rings `2.5 to 3.75 cm` (`1 to 1.5 in`) apart around the bark, peel off the bark strip completely, and **scrape all slimy green cambial tissue off the white hardwood**; incomplete scraping lets vascular bridges heal across the ring without rooting[^ctahr_lychee_fn2][^fao_lychee_prop][^ctahr_fn49].
2. **Wrap moist aerated medium:** Apply rooting hormone if desired, pack squeezed-moist (not dripping) sphagnum moss, peat, or coir dust around the upper cut, wrap tightly with `20–25 cm` clear polyethylene sheet tied securely above and below to prevent rain infiltration, and shield the outside with aluminum foil against heat buildup[^ctahr_lychee_fn2][^ctahr_fn49].
3. <a id="lychee-marcot-nursery-acclimation"></a>**Detach, pot, and shade-harden:** In `2 to 3 months`, once fibrous roots turn creamy brown through the wrap, cut cleanly below the rootball[^ctahr_lychee_fn2][^fao_lychee_prop]. Remove **50% to 75% of the foliage** (cut back soft tips/extra leaves) to match the limited root mass[^ctahr_lychee_fn2][^fao_lychee_prop]. Because new marcot roots are extremely brittle, gently remove plastic and **soak dried/tight sphagnum rootballs in water for 10 to 15 minutes** rather than teasing roots by hand before potting into sterile, fast-draining organic mix[^ctahr_lychee_fn2]. Hold under **50% to 70% shade** with misting/high humidity and wind shelter; gradually harden to full sun only after **two complete new leaf flushes** mature (never fertilize before the first new flush emerges)[^ctahr_lychee_fn2][^fao_lychee_prop][^fao_lychee_mgmt].
4. <a id="lychee-wedge-graft-alternative"></a>**Alternative wedge grafting onto seedling rootstocks:** Where wind-anchoring taproots are prioritized over marcots, grow fresh seed (planted within 1–2 days of extraction) to the third flush (~8–9 months) and wedge-graft `10–12 cm` mature-bud terminal scions wrapped tightly in parafilm/stretch plastic under a protective polyethylene sheath for ~20 days[^fao_lychee_prop][^fshs_wedge_graft]. Check cultivar compatibility (`'Wai Chee'` and `'Haak Yip'` serve better than `'Tai So'` for incompatible scions like `'Salathiel'`)[^fao_lychee_prop].

### Part B: Field Planting and Young-Tree Training

5. <a id="lychee-spacing-low-vs-high-density"></a>**Lay out spacing by cultivar vigor and pruning plan:**
   - Hawaii unpruned orchard targets: `6 × 6 m` for compact `'Bosworth 3'`, `8 × 8 m` for `'Kaimana'`, and `8 × 12 m` for vigorous `'Tai So'` or `'Brewster'`[^ctahr_lychee_fn2].
   - Home landscape rule: keep at least `7.6 to 9.1 m` (`25 to 30 ft`) clear of buildings, shade trees, and power lines[^uf_hs6_lychee].
   - Pruned high-density systems (`300 to 1,500 trees/ha`): feasible **only** with annual post-harvest pruning capping height at `3.0 to 4.6 m` (`10 to 15 ft`)[^uf_hs6_lychee][^fao_lychee_mgmt].
6. <a id="lychee-mounding-poor-drainage"></a>**Prepare drainage, hole, and mound:** Strip grass sod in a `0.9 to 3.1 m` circle[^uf_hs6_lychee]. Where soil floods briefly or water tables come within `1.2 to 2.1 m`, shape a `0.6 to 0.9 m` high by `1.2 to 3.1 m` wide mound of native soil (or classic bedded ridges separated by drainage ditches)[^uf_hs6_lychee][^morton_lychee]. Dig a hole 3–4× wider than the pot; backfill with native soil (never layer pure compost under the rootball; mix <=50:50 with native soil if amending) so the rootball collar sits **level with or slightly above grade**[^uf_hs6_lychee]. Water deeply to settle soil pockets; stake loosely with natural degradable twine (never wire or nylon rope) and mulch `5 to 15 cm` deep starting `20 to 30 cm` away from the trunk bark[^uf_hs6_lychee].
7. **Young-tree nutrition (Years 1–3):** **Wait until the first field flush emerges** before applying fertilizer[^fao_lychee_mgmt]. Then feed lightly and frequently (`0.11 to 0.22 kg` complete fertilizer such as 6-6-6-2 every 8 weeks in FL, or `30 g` urea monthly + quarterly NPK + compost/manure in HI/AU) keeping fertilizer `>=20 cm` off the trunk[^uf_hs6_lychee][^fao_lychee_mgmt]. Irrigate consistently without triggering lawn-sprinkler waterlogging[^uf_hs6_lychee]. Do formative tipping only in years 1–2 if branching is leggy[^uf_hs6_lychee].

## Follow-up: Transitioning to Regular Bearing (Year 4+)

<a id="lychee-postharvest-flush-cutoff"></a>
Once canopies fill out for cropping (typically year 3–5):
- Apply annual nitrogen fertilizer **immediately after harvest** (`6-6-6-2` or equivalent split Mar–Aug) to drive 1 or at most 2 strong summer flushes[^ctahr_lychee_fn2][^uf_hs6_lychee]. Aim for mature leaf N of `1.5% to 1.85%`—skip N if leaf tests exceed `1.8%` on non-bearing vigorous trees[^ctahr_lychee_fn2][^fao_lychee_mgmt].
- **Hard August–October Cutoff:** Stop nitrogen applications after August (and cease irrigation after the late-October flush hardens off through January) so cool, dry winter rest converts resting terminals into floral panicles rather than vegetative shoots[^uf_hs6_lychee][^ctahr_lychee_fn2].
- **Pinch rogue winter shoots:** If unseasonable Nov–Dec warm rain triggers soft vegetative flushes, pinch those terminal shoots back to a `2.5 to 5 cm` stub rather than leaving full growth[^ctahr_lychee_fn2].
- **Resume moisture on panicle emergence:** Only resume regular irrigation once winter flower panicles reach `10 to 13 cm` (`4 to 5 in`) long and maintain uniform soil moisture through fruit swell to prevent skin cracking[^ctahr_lychee_fn2][^uf_hs6_lychee].
- On alkaline limestone (`pH > 7`), apply `14 to 113 g` Fe-EDDHA chelate per tree as soil drenches 2–4 times from Apr–Sep plus foliar Mg, Mn, Zn, B, and Mo sprays[^uf_hs6_lychee].

## Limits and Failure Modes

- **Waterlogging:** Even brief stagnant saturation around marcot roots invites *Clitocybe* mushroom root rot and collar decline[^uf_hs6_lychee][^morton_lychee].
- **Root disturbance & herbicide damage:** Fibrous surface roots react badly to deep cultivation around the trunk and lawn-trimmer bark girdling; keep a `0.6 to 1.5 m` grass-free ring[^uf_hs6_lychee].
- **Tropical low-elevation failure:** Without reliable cool-dry winter rest (`<15 °C`), air-layers grow lushly yet fail to bloom[^ctahr_lychee_fn2][^uf_hs6_lychee].

[^ctahr_lychee_fn2]: Zee, Yen, & Nishina (1999), UH-CTAHR F&N-2 *Growing Lychee in Hawaii* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/f_n-2.pdf
[^uf_hs6_lychee]: Crane, Balerdi, & Maguire (2005), UF/IFAS HS6 *Lychee Growing in the Florida Home Landscape* — https://journals.flvc.org/edis/en/article/download/116068/114251
[^fao_lychee_prop]: FAO *The Lychee Crop in Asia and the Pacific*, Ch. 5 Propagation and Establishment — https://www.fao.org/4/ac681e/ac681e07.htm
[^fao_lychee_mgmt]: FAO *The Lychee Crop in Asia and the Pacific*, Ch. 6 Orchard Management — https://www.fao.org/4/ac681e/ac681e08.htm
[^ctahr_fn49]: Love, Bowen, & Fleming (2017), UH-CTAHR F&N-49 *Tropical Fruit Tree Propagation Guide* — https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-49.pdf
[^fshs_wedge_graft]: Tabora & Atienza (2006), *Proc. Fla. State Hort. Soc.* 119:4–6 — https://journals.flvc.org/fshs/en/article/download/86066/82982/0
[^morton_lychee]: Morton (1987), *Fruits of Warm Climates*: Lychee — https://www.hort.purdue.edu/newcrop/morton/lychee.html
