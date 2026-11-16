---
type: Procedure
title: Harvest and Cure Yellow Gentian Root
description: 'Executing lethal Veratrum album opposite-vs-alternate leaf exclusion before digging Year 5+ cultivated Gentiana lutea roots, differentiating spring pharma vs autumn liqueur windows, 60 °C drying, and ulcer contraindications.'
status: draft
sources:
- id: iadk-gentian
  title: 'Gentiana – Gentiana lutea L. Cultivation Guide — Initiative for Agricultural Development of Kosovo (IADK)'
  resource: https://iadk.org/en/news/gentiana-gentiana-lutea-l
- id: ema-gentian-ar
  title: 'Assessment Report on Gentiana lutea L., radix — EMA/HMPC/607863/2017 Rev. 1'
  resource: https://www.ema.europa.eu/en/documents/herbal-report/assessment-report-gentiana-lutea-l-radix-revision-1_en.pdf
- id: ema-gentian-monograph
  title: 'European Union Herbal Monograph on Gentiana lutea L., radix — EMA/HMPC/607861/2017 Rev. 1'
  resource: https://www.ema.europa.eu/en/documents/herbal-monograph/european-herbal-monograph-gentiana-lutea-l-radix-revision-1_en.pdf
- id: ncsu-veratrum
  title: 'Veratrum viride (False Hellebore Diagnostic Comparison) — NC State Extension Gardener Plant Toolbox'
  resource: https://plants.ces.ncsu.edu/plants/veratrum-viride/
- id: cfr-172-510
  title: '21 CFR 172.510: Natural Flavoring Substances and Natural Substances Used in Conjunction with Flavors — US FDA / eCFR'
  resource: https://www.law.cornell.edu/cfr/text/21/172.510
steelthumb:
  ontology_version: '0.2'
  license: MIT
  relations:
  - predicate: applies_to
    target: /crops/yellow-gentian.md
  claims:
  - id: preharvest-veratrum-botanical-gate
    kind: recommendation
    statement: 'Inspect every plant row BEFORE digging roots—especially if foliage has died back or borders alpine pastures—to verify strictly OPPOSITE, smooth (non-pleated) 5–7-veined leaves and yellow-fleshed ringed bitter root, eliminating fatal Veratrum album (alternate/spiral heavily pleated leaves containing lethal steroidal alkaloids).'
    evidence:
    - source_id: ema-gentian-ar
      relation: supports
      locator: Human Veratrum album accidental poisoning outbreaks in gentian root lots
    - source_id: ncsu-veratrum
      relation: supports
      locator: Veratrum alternate/spiral pleated leaves and steroidal alkaloid bradycardia/hypotension toxicity
    - source_id: iadk-gentian
      relation: supports
      locator: Gentiana lutea non-pleated 5–7 parallel-veined leaves and brown-ringed yellow-interior root
  - id: year5-digging-and-drying-methods
    kind: recommendation
    statement: 'Harvest cultivated roots typically in Year 5 (or Years 5–7+ in cooler high-altitude sites)—lifting in spring for pharmacological bitter extracts vs autumn for liqueur production—wash cleanly, and either slice/ring-cut for rapid forced drying at 50–60 °C (within ~24 h; store hermetically because dried root is strongly hygroscopic) or deliver fresh un-dried roots to maceration/distillation; avoid fermented heap drying for pharmacopeial Ph. Eur. 0392 bitter grade.'
    quantity:
      property: forced_root_drying_temperature
      unit: degC
      min: 50
      max: 60
      basis: 'Rapid unfermented 50–60 °C drying retaining gentiopicroside bitterness (EMA AR) and 60 °C / 24 h ring-drying (IADK)'
    evidence:
    - source_id: iadk-gentian
      relation: supports
      locator: Year-5 spring vs autumn harvest, 60 °C / 24 h ring drying, hygroscopic packaging, and 24–40 t/ha fresh (5–8 t/ha dry) yield
    - source_id: ema-gentian-ar
      relation: supports
      locator: Rapid unfermented drying vs traditional fermented sweet-root processing
  - id: dosing-ulcer-and-regulatory-guardrails
    kind: recommendation
    statement: 'Use gentian root in culinary aperitif/beverage recipes per 21 CFR 172.510 GMP rules, cap therapeutic adult bitter teas at 0.6–2 g/cup (0.6–6 g/day, max 2 weeks), and strictly exclude active gastric/duodenal ulcers, children/adolescents <18 years, pregnancy, and lactation.'
    evidence:
    - source_id: cfr-172-510
      relation: supports
      locator: US food and beverage flavoring allowance for Gentiana lutea rhizome/roots
    - source_id: ema-gentian-monograph
      relation: supports
      locator: Sections 4.2–4.6 Daily dose (0.6–6 g/d), 2-week cap, ulcer contraindication, and pregnancy exclusion
---

# Harvest and Cure Yellow Gentian Root

This procedure applies to [Yellow Gentian](../crops/yellow-gentian.md) (*Gentiana lutea* L.) when lifting multi-year cultivated roots and preparing fresh aperitif macerations or crisp dried root rings.

## Step 1 — Mandatory pre-dig check against *Veratrum album*

<a id="preharvest-veratrum-botanical-gate"></a>Never harvest volunteer crowns from mixed mountain margins or faded late-autumn tops without positive botanical proof (`EMA AR` documents recurring severe human poisonings—vomiting, profound bradycardia, hypotension—when *Veratrum album* white false hellebore roots contaminate gentian lots)[^ema-gentian-ar]:
1. **Confirm leaf arrangement while foliage stands:** True *G. lutea* bears **OPPOSITE** leaf pairs (`smooth, un-pleated` oval blades with `5–7` arcuate veins), whereas *Veratrum* bears **ALTERNATE / SPIRAL, accordion-pleated** leaves up the stem[^iadk-gentian][^ncsu-veratrum]. Map and rogue any suspicious plant while still in green leaf before senescence.
2. **Confirm root cut color & bitterness:** Fresh *G. lutea* shows brown, ring-wrinkled outer bark (`5–10` crown buds) and bright **yellow interior flesh** with intense persistent bitterness and characteristic earthy aroma (`never taste-test suspect wild roots`—cut visually first and discard anything off-type)[^iadk-gentian][^ema-gentian-ar].

## Step 2 — Year 5+ seasonal lifting, drying, and hygroscopic storage

<a id="year5-digging-and-drying-methods"></a>Do not harvest prematurely in Years `1–3`; cultivated yields peak cleanly starting around **Year 5** (`50,000/ha` sparse layouts yield `~12–15 t/ha` fresh; `100,000/ha` yields **`24–40 t/ha` fresh / `5–8 t/ha` dry**)[^iadk-gentian]:
- **Choose season by end-use (`IADK`):** Lift in **spring** before shoot elongation for medicinal/pharmacological bitter solids, or lift in **autumn** at vegetative senescence for aperitif/liqueur distillation (`fresh root un-dried may go directly into liqueur maceration`)[^iadk-gentian].
- **Lift deeply without shattering taproots:** Use a deep single plowshare (`without moldboard`) or deep narrow trenching spade to preserve branched fleshy taproots cleanly; strip crowns/soil and wash briskly in clean water[^iadk-gentian].
- **Rapid unfermented drying (`50–60 °C`) vs. regional fermented spirits:** Slice washed roots into even thin rings and dehydrate promptly at **`50–60 °C` (`~24 h` at `60 °C` per `IADK`)** to lock in bright yellow color and peak `gentiopicroside` (`2–3.5%`) / `amarogentin` (`0.15–0.20%`) without mold[^iadk-gentian][^ema-gentian-ar]. Note that traditional Swiss/French/German *enzian* fermenters sometimes pile roots slowly until reddish-brown sweeter aromatics form (`EMA AR`), which fails `Ph. Eur. 0392` medical specifications and requires expert fermentation hygiene[^ema-gentian-ar].
- **Seal hermetically immediately after cooling:** Dried gentian root absorbs ambient humidity rapidly (`strongly hygroscopic`) and spoils quickly if left in paper sacks[^iadk-gentian].

## Step 3 — Food flavoring rules and ulcer contraindications

<a id="dosing-ulcer-and-regulatory-guardrails"></a>In culinary bitters and aperitifs, US `21 CFR 172.510` authorizes *Gentiana lutea* rhizome and root flavoring directly under Good Manufacturing Practice (`unrestricted to alcohol only`, unlike *G. acaulis*)[^cfr-172-510]. For medicinal digestive or appetite infusions (`0.6–2 g` dried root per `150 mL` boiling water `1–3×/d`, **`0.6–6 g/day`**; `tincture 1:5 EtOH 70%` at `1–3 mL/d`), cap duration at **`<=2 weeks`** and **strictly contraindicate active gastric or duodenal ulcers**, `<18 years`, pregnancy, and lactation[^ema-gentian-monograph].

[^iadk-gentian]: Gentiana – Gentiana lutea L. Cultivation Guide — IADK — [iadk.org](https://iadk.org/en/news/gentiana-gentiana-lutea-l)
[^ema-gentian-ar]: Assessment Report on Gentiana lutea L., radix (EMA/HMPC/607863/2017 Rev. 1) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-report/assessment-report-gentiana-lutea-l-radix-revision-1_en.pdf)
[^ema-gentian-monograph]: European Union Herbal Monograph on Gentiana lutea L., radix (EMA/HMPC/607861/2017 Rev. 1) — [ema.europa.eu](https://www.ema.europa.eu/en/documents/herbal-monograph/european-herbal-monograph-gentiana-lutea-l-radix-revision-1_en.pdf)
[^ncsu-veratrum]: Veratrum viride Diagnostic Profile — NC State Extension — [plants.ces.ncsu.edu](https://plants.ces.ncsu.edu/plants/veratrum-viride/)
[^cfr-172-510]: 21 CFR 172.510 Natural Flavoring Substances — US FDA / eCFR — [law.cornell.edu](https://www.law.cornell.edu/cfr/text/21/172.510)
