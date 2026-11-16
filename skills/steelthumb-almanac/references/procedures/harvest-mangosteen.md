---
type: Procedure
title: "Harvest, Sort, and Store Mangosteen (Garcinia mangostana)"
status: draft
license: MIT
sources:
  - id: ctahr_mangosteen_fn31
    kind: extension-guide
    title: "UH-CTAHR F&N-31: Mangosteen Postharvest Quality-Maintenance Guidelines (Paull and Ketsa 2014)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-31.pdf
  - id: ctahr_fn36
    kind: extension-guide
    title: "UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits (Paull et al. 2014)"
    resource: https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf
  - id: morton_mangosteen
    kind: reference
    title: "Morton (1987) Fruits of Warm Climates: Mangosteen (Garcinia mangostana)"
    resource: https://www.hort.purdue.edu/newcrop/morton/mangosteen.html
steelthumb:
  ontology_version: '0.2'
  relations:
    - predicate: applies_to
      target: /crops/mangosteen.md
  claims:
    - id: harvest-mangosteen-maturity-and-drop-ban
      kind: recommendation
      statement: "Pick climacteric mangosteen gently with intact green calyxes by hand, ladder, or cloth-lined pole basket—never dropping fruit even 10 cm, which hardens the rind within 24 hours—at irregular pink-red spot stage for transit or dark reddish-purple with slight finger-squeeze give for fresh eating."
      quantity:
        property: max_safe_drop_height
        unit: cm
        value: 10
        basis: "UH-CTAHR F&N-31 drop-impact threshold triggering pericarp hardening within 24 hours"
      evidence:
        - source_id: ctahr_mangosteen_fn31
          relation: supports
        - source_id: morton_mangosteen
          relation: supports
    - id: harvest-mangosteen-latex-and-tfd-sort
      kind: recommendation
      statement: "Scrape or wash external yellow gamboge resin smears carefully before packing, reject sun-hardened or leaking-latex fruit, and float-sort suspect batches in clean water because fruit with translucent flesh disorder exceed specific gravity 1.0 and sink."
      quantity:
        property: tfd_sinker_specific_gravity
        unit: ratio
        value: 1.0
        basis: "UH-CTAHR F&N-31 flotation separation threshold isolating heavy water-soaked nue-kaew fruit"
      evidence:
        - source_id: ctahr_mangosteen_fn31
          relation: supports
        - source_id: morton_mangosteen
          relation: supports
    - id: harvest-mangosteen-cold-storage-bounds
      kind: recommendation
      statement: "Cool cushioned cartons to 12 to 14 C and 85 to 90 percent RH for up to ~20 days under UH-CTAHR F&N-31 standards (chilling <10 C causes pericarp hardening), while noting UH-CTAHR F&N-36 summary table prints 4 to 6 C and Morton notes 4 to 5.6 C Indian trials."
      quantity:
        property: storage_rh_target
        unit: pct
        min: 85
        max: 90
        basis: "UH-CTAHR F&N-31 and F&N-36 storage relative humidity target at 12-14 C safe commercial ceiling"
      evidence:
        - source_id: ctahr_mangosteen_fn31
          relation: supports
        - source_id: ctahr_fn36
          relation: qualifies
        - source_id: morton_mangosteen
          relation: qualifies
---

Harvest, latex cleanup, flotation sorting, and cold storage for [Mangosteen (*Garcinia mangostana*)](../crops/mangosteen.md).

## 1. Judge Color Break & Finger-Squeeze Maturity

<a id="harvest-mangosteen-maturity-and-drop-ban"></a>Because mangosteen is **climacteric**, harvest timing depends on market distance:
- **For shipping/storage**: Pick once pale greenish-white fruit develop irregular **pink-to-red surface spots** (`stage 1–2`); unspotted green fruit never develops proper flavor or sweetness off the tree.[^ctahr_mangosteen_fn31]
- **For immediate eating**: Wait until the thick pericarp turns uniform **dark reddish-purple**, lacks fresh liquid latex inside the rind wall, and **yields slightly under gentle thumb pressure** without feeling rock-hard.[^ctahr_mangosteen_fn31][^morton_mangosteen]
- Pick with persistent `4–8` calyx lobes intact using ladders or padded pole catchers—**never drop fruit `10 cm` or onto hard crates**, because impact shock initiates rapid lignin **pericarp hardening within `24 hours`** that makes the shell nearly impossible to open.[^ctahr_mangosteen_fn31][^morton_mangosteen] Count calyx lobes on the stem end if estimating internal juicy segment number (`4–8`).[^morton_mangosteen]

## 2. Clean Gamboge Latex & Flotation-Sort TFD Sinkers

<a id="harvest-mangosteen-latex-and-tfd-sort"></a>
- Wash or gently scrape dried yellow **gamboge** resin streaks off the outside before packing, keeping bitter yellow latex away from clothing and open pulp (`7–14%` rind tannin + resin stains indelibly).[^ctahr_mangosteen_fn31][^morton_mangosteen] Reject storm-bruised fruit whose rind exudes sticky resin inside the segments.[^morton_mangosteen]
- Where **translucent flesh disorder (*nue-kaew*)** is suspected after variable rain/irrigation seasons, immerse dry fruit briefly in clean water: sound crisp white fruit float, whereas water-soaked translucent fruit (`specific gravity >1.0`) sink and can be culled before packing.[^ctahr_mangosteen_fn31] Dry cleaned fruit carefully before boxing.

## 3. Cushion & Hold at `12–14 °C` (Preserving Temperature Conflicts)

<a id="harvest-mangosteen-cold-storage-bounds"></a>
- Pack into cushioned single- or double-layer molded trays so stem calyxes and calyx points cannot puncture neighboring skins.[^ctahr_mangosteen_fn31]
- **Recommended chilling-safe chamber**: Hold at **`12–14 °C` and `85–90% RH` for up to `~20 days`** per UH-CTAHR `F&N-31`, which warns that storage below `10 °C` for `>15 days` (or `5 °C` for `5 days`) causes chilling-induced pericarp hardening and calyx browning (`F&N-36` prose likewise flags `<12 °C`).[^ctahr_mangosteen_fn31][^ctahr_fn36]
- **Documented lower-temp exception**: Note that the `F&N-36` summary table prints `4–6 °C` (`85–90% RH`) and Morton cites `49-day` Indian cold-room tests at `4–5.6 °C`; avoid `<10 °C` unless verified on your exact cultivar and pack.[^ctahr_fn36][^morton_mangosteen]

[^ctahr_mangosteen_fn31]: [UH-CTAHR F&N-31: Mangosteen Postharvest Quality-Maintenance Guidelines](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-31.pdf)
[^ctahr_fn36]: [UH-CTAHR F&N-36: Value-Added Quality Control for Tropical Specialty Fruits](https://www3.ctahr.hawaii.edu/oc/freepubs/pdf/F_N-36.pdf)
[^morton_mangosteen]: [Morton (1987) Fruits of Warm Climates: Mangosteen](https://www.hort.purdue.edu/newcrop/morton/mangosteen.html)
