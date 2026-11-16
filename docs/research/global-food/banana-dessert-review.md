# Banana (dessert) (`banana-dessert`) OKF v0.2 Review

**Cluster:** `w3-c1-major-tropical-staples` | **Crop:** *Musa acuminata* Colla (`fruit-and-nut`) | **Weighted Rubric Weights:** `I 10, S 10, F 15, C 5 | Q 10, T 15, D 10, G 5 | O 10, N 10`

**Ratings (`a/b/c/d/e/f/g/h/i/j`):** `4/4/4/4/4/4/4/4/4/4`

## Narrative walkthrough

The dessert banana collection cleanly separates fresh sweet *Musa acuminata* (`AA`/`AAA` cultivars such as `'Dwarf Cavendish'`, `'Williams'`, `'Grand Nain'`, `'Gros Michel'`, `'Lady Finger'`) from starchy AAB cooking plantains (`Musa × paradisiaca`) and ornamental *M. basjoo*. Agronomy centers on the narrow physiological window (`first 3–4 months`) when uninterrupted water (`1–1.5 in/wk`) and heavy potassium feeding (`6-2-12` up to `5–6 lb/mat`) determine bunch size, paired with 3-sucker mother/daughter/granddaughter thinning (rebar bud-gouging unwanted shoots) and wind-shelter/mound drainage. Biosecurity coverage highlights exact CTAHR BBTV scouting (`Morse code` streaks, `green J-hooks`, killing `Pentalonia` aphids *before* destroying the entire clump) alongside FAO TR4 exclusion for Cavendish plantings and `58–64 °F` / `55 °F` postharvest temperature windows.

## 10-Dimension rubric scoring

| Dim | Focus | Score | Justification |
| :---: | :--- | :---: | :--- |
| **I** | Identification & taxonomy | 4 | Grounds *Musa acuminata* Colla (`Musaceae`, GRIN `id=24706`) `AA`/`AAA` sweet dessert subgroups separately from `AAB` plantains and ornamental *M. basjoo*. |
| **S** | Site, climate, soil & spacing | 4 | Captures `78–82 °F` shoot / `84–86 °F` fruit optima, `<60 °F` choking, `<=32 °F` leaf freeze, `25–45 mph` windbreaks, `pH 5.5–7.0`, `2–3 × 4–10 ft` mounds, and `6×8`–`10 ft` spacing. |
| **F** | Fertility & early irrigation | 4 | Ties bunch-hand determination in the first `3–4 months` to `1–1.5 in/wk` moisture and `6-2-12` potassium scaling up to `5–6 lb` at fruiting (`55 lb K` vs `22 lb N` removal). |
| **C** | Mat thinning & debudding | 4 | Specifies `3–4`-stem mat cap (`1` mother + `1` half-grown sword daughter + `1–2` peepers), water-sucker removal with rebar bud gouging, and `6–9 in` male bud snapping. |
| **Q** | Quantitative rigor & units | 4 | Verified numeric `quantity` blocks (`degF`, `cm`, `pH`, `stems`, `in`, `days`, `in_per_week`) appear across Crop and Procedure claims. |
| **T** | Quarantine pests & diagnostics | 4 | Integrates CTAHR `2x/mo` BBTV scouting (`Morse code` + `green J-hooks` vs CMV/Ca-B), aphicide-first whole-mat destruction, FAO Fusarium TR4 exclusion, and `>=10`-leaf Black Sigatoka target. |
| **D** | Documentation & OKF v0.2 conformance | 4 | Clean `0.2` YAML, unique `<a id>` claim anchors, exact `sources[]` / footnote parity, `applies_to` procedure relations, and valid internal cross-links (`../crops/plantain.md`). |
| **G** | Geographic & cultivar scope | 4 | Reflects humid tropical commercial density (`700–880/ac`), subtropical backyard frost/mound conditions (Florida/Hawaii), and Race 1 (`Gros Michel`) vs TR4 (`Cavendish`) context. |
| **O** | Harvest, de-latex & ripening | 4 | Details `7–14 d` pre-yellow `75%` angular-smoothing cut with `6–9 in` handle, overnight cooling, soap + `0.5–1%` bleach wash, `58–64 °F` ripening, and `55 °F` chilling floor. |
| **N** | Clean stock, safety & gaps | 4 | Emphasizes certified tissue culture vs `50 cm`/`15 cm` sword suckers cured `2 days` against `Erwinia` rot, aphicides safety on home fruit, and TR4/home-ripening gaps. |

## Gaps & validation note

- **Known gaps:** Uniform backyard yellowing without ethylene gas lags commercial ripening rooms (`CTAHR`), and distinguishing Foc Race 1 from TR4 (`VCG 01213/01216`) requires laboratory diagnostics rather than field inspection alone.
- **Validation note:** Verified via `audit_crop.py banana-dessert` alongside full cluster `check_bundle.py` after `plantain.md` is written (cross-link target).
