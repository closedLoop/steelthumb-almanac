# Komatsuna Microgreens Knowledge Review

**Crop slug**: `komatsuna-microgreens` (`microgreen-stage`)  
**Botanical taxon**: *Brassica rapa* L. subsp. *nipposinica* (L. H. Bailey) Hanelt var. *perviridis* L. H. Bailey  
**Parent crop link**: `komatsuna.md`  
**Bundle files covered**:
- `skills/steelthumb-almanac/references/crops/komatsuna-microgreens.md`
- `skills/steelthumb-almanac/references/procedures/establish-komatsuna-microgreens.md`
- `skills/steelthumb-almanac/references/procedures/harvest-komatsuna-microgreens.md`
- `skills/steelthumb-almanac/references/sources/komatsuna-microgreens-research.md`

## Coverage Walk

The OKF v0.2 bundle frames Japanese mustard-spinach microgreens (*Brassica rapa* var. *perviridis*) distinctly from outdoor overwintered [komatsuna](../../../skills/steelthumb-almanac/references/crops/komatsuna.md) where `<=13 °C` chilling vernalizes bolted stalks. It explicitly documents and reconciles the real pace conflict between UF/IFAS's `Slow-Growing (9–14 days)` listing and fast `20–25 °C` (`2–3 d` emergence / `1 DAS` Chiba mat transfer / `7–12 DAS` `2.34–2.95 kg/m2` purple komatsuna) controlled-chamber yields. Procedures translate dry unsoaked seeding (`10–15 g/tray` or high-airflow `70,000 seeds/m2`), brief blackout, prompt dome lift (`1–2 d` post-emergence), inert-mat `7 DAS` nutrient switch (`EC 1.50–1.67 dS/m`, `pH 5.5–6.5`), and clean above-collar cotyledon/first-leaf cutting with raw FSMA food-safety separation.

## 10-Dimension Microgreen Rubric

Rating tuple: **9/9/13/4/8/14/9/5/9/9** (**89/100**)

| Dim | Criterion | Score | Max | Assessment |
| :--- | :--- | ---: | ---: | :--- |
| **I** | Identity & Stage Separation | 9 | 10 | USDA GRIN taxon 7687 verified; contrasts mature `<=13 °C` bolting vernalization (`komatsuna.md`) against 7–14 d indoor shoot stage (-1 for occasional retail synonym swapping across Asian brassicas). |
| **S** | Substrate, Thermal & Airflow Fit | 9 | 10 | Covers peat/coir and polyurethane/foam mats (`pH 5.5–6.5`), `20–25 °C` emergence target, `300 PPFD` light schedule, and bottom-water airflow hygiene. |
| **F** | Food Safety & Pathology Rigor | 13 | 15 | Strong *Pythium*/damp-off collar control, root-hair check, sanitized blade cutting, and FSMA Produce Safety Rule distinction (-2 for missing komatsuna-specific chilled storage decay curves). |
| **C** | Cultivar Contrast | 4 | 5 | Contrasts `'F1 Kuroba Pino Green'` hydroponic feeding protocol with purple high-anthocyanin komatsuna bioactive dynamics. |
| **Q** | Quantitative Anchor Precision | 8 | 10 | Anchors `20–25 °C`, `2–3 d` germ, `70,000 seeds/m2`, `EC 1.50–1.67 dS/m` at `7 DAS`, `2.34 -> 2.95 kg/m2` (`+26%`), chlorophyll `953 ug/kg FW`, and anthocyanins `7.17 -> 13.66 ug/g DW` (-2 for lacking direct North American `oz/1020` peat-tray yield trials). |
| **T** | Procedural Actionability | 14 | 15 | Step-by-step unsoaked scatter, `1–2 d` post-emergence dome lift, water-to-EC shift at `7 DAS` on inert mats, and `7–10 d` vs `10–14 d` crisp dry shear. |
| **D** | Diagnostics & Triage | 9 | 10 | Separates fuzzy white root hairs from damp-off mycelium and puts `9–14 d` cool-bench pace variation in context against saturated seed-rot failure. |
| **G** | Gap & Conflict Honesty | 5 | 5 | Openly preserves UF/IFAS `'Slow-Growing'` vs fast `7 DAS` chamber conflict, plus missing `1020` peat-tray ounce specs and cold-chain storage gaps. |
| **O** | Observation & Citation Traceability | 9 | 10 | Complete 1:1 traceability from claims and quantities to verified HTTP 200 primary sources and exact locators. |
| **N** | Nutrition, Quality & Cautions | 9 | 10 | Documents peak total chlorophyll (`953 ug/kg FW`), `HAC 26.07`, doubled anthocyanins by `12 DAS`, 3-butenyl and allyl ITCs, and nitrate moderation on fertile media. |

## Actionable Gaps (Next Research Targets)

- Capture standardized `1020` organic peat/coir tray yield benchmarks (`oz/tray`, seed rate in `g/1020`) comparing green vs. purple komatsuna microgreen seed lots.
- Measure multi-day `4–5 °C` refrigerated shelf life, leaf yellowing, and isothiocyanate flavor retention comparing `7 DAS` cotyledons vs. `12 DAS` first-leaf harvests.

## Validation Check Record

- `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py mizuna-microgreens komatsuna-microgreens amaranth-microgreens buckwheat-microgreens` — PASS (exit code 0).
- `python3 .agents/skills/build-crop-knowledge/scripts/check_bundle.py skills/steelthumb-almanac/references` — PASS (exit code 0; structural checks only).
