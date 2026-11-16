---
type: Procedure
title: "Harvest, Cool, Store, and Dry Longan (Dimocarpus longan)"
status: draft
license: MIT
sources:
  - id: uf_fc49_longan
    kind: extension-guide
    title: "UF/IFAS Extension FC49: Longan Growing in the Florida Home Landscape (Crane et al. 2005)"
    resource: https://journals.flvc.org/edis/en/article/download/139385/144423
  - id: fao_longan_harvest
    kind: reference
    title: "FAO: Longan Production in Asia — Chapter 8.10: Harvesting and Post-harvest Handling"
    resource: https://www.fao.org/4/X6908E/x6908e0d.htm
  - id: ctahr_longan_fn35
    kind: extension-guide
    title: "UH-CTAHR F&N-35: Longan Postharvest Quality-Maintenance Guidelines (Paull, Chen, and Ketsa 2014)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-35.pdf
  - id: ctahr_fn36
    kind: extension-guide
    title: "UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits (Paull et al. 2014)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
steelthumb:
  ontology_version: '0.2'
  relations:
    - predicate: applies_to
      target: /crops/longan.md
  claims:
    - id: harvest-longan-maturity-indicators
      kind: recommendation
      statement: "Pick longan panicles only once fruit reach cultivar size ('Kohala' >=32 mm), outer shells turn smooth light-to-dark tan with netted inner skin, and on-tree sample tasting confirms sweetness, using two harvest passes 7 to 10 days apart and avoiding rainy days."
      quantity:
        property: kohala_harvest_diameter
        unit: mm
        value: 32
        basis: "UF/IFAS FC49 'Kohala' minimum harvest diameter paired with smooth tan skin and sweetness check"
      evidence:
        - source_id: uf_fc49_longan
          relation: supports
        - source_id: fao_longan_harvest
          relation: supports
        - source_id: ctahr_longan_fn35
          relation: supports
    - id: harvest-longan-clipping-rule
      kind: recommendation
      statement: "Cut entire panicles with at most 1 to 2 adjacent leaves (never more than 30 cm of branch wood behind the cluster) and clip individual fruit stems rather than pulling so the thin brittle pericarp does not crack or tear."
      quantity:
        property: max_branch_cut_length
        unit: cm
        value: 30
        basis: "UF/IFAS FC49 upper wood-cut limit to preserve next year's terminal fruiting shoots"
      evidence:
        - source_id: uf_fc49_longan
          relation: supports
        - source_id: fao_longan_harvest
          relation: supports
        - source_id: ctahr_longan_fn35
          relation: supports
    - id: harvest-longan-cooling-and-so2-rule
      kind: recommendation
      statement: "Shade harvested panicles immediately, remove heat promptly via forced air (avoiding hydrocooling on SO2-treated fruit), store un-fumigated fresh longan at 4 to 7 C and 90 to 95 percent RH for 2 to 3 weeks (not at 0 C due to chilling browning, and respecting the US prohibition on SO2 fresh-produce fumigation), or dry clean graded fruit to 18 to 19 percent moisture."
      quantity:
        property: fresh_storage_rh
        unit: pct
        min: 90
        max: 95
        basis: "UH-CTAHR F&N-35 and F&N-36 high-humidity chamber window preventing rapid pericarp browning and shriveling"
      evidence:
        - source_id: ctahr_longan_fn35
          relation: supports
        - source_id: ctahr_fn36
          relation: qualifies
        - source_id: fao_longan_harvest
          relation: qualifies
---

Harvest and postharvest handling procedure for [Longan (*Dimocarpus longan*)](../crops/longan.md).

## 1. Verify On-Tree Non-Climacteric Maturity

<a id="harvest-longan-maturity-indicators"></a>Because longan is **non-climacteric**, sugar ceases accumulating once severed from the tree; never rely on room storage to ripen tart fruit.[^uf_fc49_longan][^fao_longan_harvest] About `5 months` after full bloom (`140–150 d` in Asian harvests):
- Confirm shells shift from greenish-brown to smooth, uniformly light-to-dark tan (`1.0–1.5 mm` thin leathery skin whose inner surface turns cleanly netted without green flesh tone) and reach `>=32 mm` on `'Kohala'`.[^uf_fc49_longan][^fao_longan_harvest]
- Taste `2–3` outer berries per panicle to confirm peak sweetness (`18–21° Brix`) rather than sourness before cutting.[^uf_fc49_longan][^fao_longan_harvest]
- Harvest in two selective passes `7–10 days` apart during dry morning weather; do **not** pick wet fruit in rain because wet brittle shells split and mold rapidly.[^fao_longan_harvest]

## 2. Clip Panicles & Prevent Shell Tearing

<a id="harvest-longan-clipping-rule"></a>
- **Do not yank or twist individual fruit off stalks**: longan shells crack effortlessly at the stem button, exposing sweet juice to *Penicillium* and bacterial decay within days.[^ctahr_longan_fn35]
- Use clean secateurs to clip whole panicles carrying only `1–2` terminal leaves (and **never `>30 cm` of woody shoot behind the panicle** so post-harvest regrowth can support the next crop).[^uf_fc49_longan][^fao_longan_harvest]
- Lower clusters gently into shallow lined lug crates, avoid dropping or stacking heavy crates onto panicles, and transfer immediately out of sun.[^fao_longan_harvest][^ctahr_longan_fn35]

## 3. Cool, Store Fresh, or Dry Surplus

<a id="harvest-longan-cooling-and-so2-rule"></a>Ambient tropical conditions (`25–31 °C`) turn shells brown in `3–4 days` and rot the flesh before day `7`.[^fao_longan_harvest]

- **Un-fumigated fresh cold chain (US & home practice)**: Sulfur dioxide (`SO2`) fumigation is **not approved in the United States for fresh produce**, and hydrocooling is incompatible with `SO2`-treated fruit.[^ctahr_longan_fn35] Remove field heat rapidly in forced air, pack in vented bags or clamshells at **`90–95% RH`**, and hold at **`4–7 °C` (`2–3 weeks` marketable life)** in plastic-wrapped refrigeration (`5–7 d` typical loose home fridge).[^uf_fc49_longan][^ctahr_longan_fn35] Note `UH-CTAHR F&N-35` warns against `<5 °C` off-flavors and `0 °C` chilling browning, whereas `F&N-36` lists `2 °C` and FAO cites `3–4 °C` only with `20 min` `SO2` fumigation (`28–46 d` export life).[^ctahr_longan_fn35][^ctahr_fn36][^fao_longan_harvest]
- **Dried longan option**: Destem graded fruit, dry in staged air (`55 °C` rising to `70 °C` and cooling back to `55 °C` over `19–20 hours`) down to `18–19%` moisture (`60–65° Brix` caramel-sweet whole "dried eye" fruit) for ambient airtight storage.[^fao_longan_harvest]

[^uf_fc49_longan]: [UF/IFAS Extension FC49: Longan Growing in the Florida Home Landscape](https://journals.flvc.org/edis/en/article/download/139385/144423)
[^fao_longan_harvest]: [FAO Longan Production in Asia — Ch. 8.10 Harvesting and Post-harvest Handling](https://www.fao.org/4/X6908E/x6908e0d.htm)
[^ctahr_longan_fn35]: [UH-CTAHR F&N-35: Longan Postharvest Quality-Maintenance Guidelines](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-35.pdf)
[^ctahr_fn36]: [UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf)
