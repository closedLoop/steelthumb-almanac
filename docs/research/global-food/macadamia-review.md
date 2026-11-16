# Macadamia

First-pass Wave 1 collection (`status: draft`) grounded in USDA ARS GRIN-Global taxonomy, UH CTAHR extension bulletins (`C1-485`, `RES-112`), Australian Macadamia Society grower guidance, peer-reviewed *Macadamia integrifolia* Proteaceae cluster-root research (Hue 2009; Zhao et al. 2021), and ASPCA Animal Poison Control toxicology guidance.

## Coverage Walkthrough

- **Crop overview (`crops/macadamia.md`)**: Separates smooth-shell *M. integrifolia* (whorls of 3, cream flowers, roasting standard) from rough-shell *M. tetraphylla* (whorls of 4, pink flowers, higher sugar/lower oil) and highlights rough-shell rootstock scion overgrowth incompatibility. Preserves Proteaceae proteoid/cluster-root **phosphorus sensitivity** (avoiding high-P blends like 10-30-10 that raise leaf P >=0.12% and induce iron chlorosis, supported by Zhao et al. 0.5–0.8 mg P/g DW critical leaf P values, while retaining the soil-fixing contrast on weathered acid volcanic soils <pH 5.5). Incorporates the ASPCA canine toxicity alert.
- **Establishment (`procedures/establish-macadamia.md`)**: Details windbreak pre-establishment, frost-free subtropical siting (`20–25 °C` optimal, `>=60 in/yr` moisture), `30–35x16–20 ft` / `34x34 ft` (`>=25x25 ft` wet-district spacing), compatible smooth-shell grafting, liming below pH 5.5 against >200 ppm Al toxicity, and P restraint in nurseries and low P-fixing/alkaline soils.
- **Harvest, Drying, Diagnostics & Dog Safety (`procedures/harvest-macadamia.md`)**: Establishes clean-floor natural drop collection every `2–3 wk (<=4 wk)` in rainy weather, mandatory **<=24-hour dehusking** to prevent respiratory heating/fermentation off-flavors, two-stage drying from ~30% harvest moisture to **~1.5% kernel moisture** (`~2 wk` wire trays or `100 F x 3 days`, then `125 F`), side-by-side triage distinguishing **young-leaf excess-P iron chlorosis** (`halt P + 1-3% FeSO4`) from **old-leaf Mg deficiency** (`<0.065% Mg`) and *Kretzschmaria*/*Phytophthora* root/trunk decline, plus dog exclusion/ASPCA poison control escalation.

## 10-Dimension Task-Completion Review

| Crop | Ratings (`I/S/F/C/Q/T/D/G/O/N`) | Research `/40` | Usefulness `/40` | Structure `/20` | Total `/100` | Notes / Primary Gaps |
| --- | --- | --- | --- | --- | --- | --- |
| `macadamia` | `4/4/4/4/4/4/4/3/4/4` | 40.0 | 38.75 | 20.0 | 98.75 | Verified taxonomy, Proteaceae cluster-root P physiology (`0.5-0.8 mg/g` + `>=0.12%` field cutoff), `<=24h` dehusking, step-down drying (`1.5%`), diagnostics, and ASPCA dog warning; regional coverage (`G=3`) centers on Hawaii and Australia rather than California/South Africa frost margins. |

## Validation & Remaining Gaps

- All cited URLs returned HTTP 200 via `fetch_source.py` and were inspected directly (note: `hue-2009` accessible PDF reprint on CTAHR covers page 1 with full abstract/citation, complemented by full-text Open Access Zhao et al. 2021).
- Remaining research actions for Wave 2: add South African and southern California marginal-frost cultivar/irrigation notes (`G=4`) and kernel-grade cracking/roasting post-drying parameters if processing scopes expand beyond grower storage.
