# Sapodilla Knowledge Review

This review evaluates the OKF v0.2 `sapodilla` collection ([`sapodilla.md`](../../../skills/steelthumb-almanac/references/crops/sapodilla.md), [`establish-sapodilla.md`](../../../skills/steelthumb-almanac/references/procedures/establish-sapodilla.md), [`harvest-sapodilla.md`](../../../skills/steelthumb-almanac/references/procedures/harvest-sapodilla.md), and [`sapodilla-research.md`](../../../skills/steelthumb-almanac/references/sources/sapodilla-research.md)).

## Narrative Walk

The collection frames *Manilkara zapota* cleanly inside its true family context—Sapotaceae milky-chicle trees paired with [canistel](../../../skills/steelthumb-almanac/references/crops/canistel.md), in explicit contrast to non-latex [white sapote](../../../skills/steelthumb-almanac/references/crops/white-sapote.md) (*Casimiroa edulis*, Rutaceae) and [black sapote](../../../skills/steelthumb-almanac/references/crops/black-sapote.md) (*Diospyros nigra*, Ebenaceae). Grounded across ten verified primary sources (`GRIN 102614`, UF/IFAS `HS1`, `UF/IFAS Assessment`, `Morton 1987`, `NParks 3014`, UH-CTAHR `F_N-36` and `F_N-49`, and `PMC13745804`/`PMC13257147`/`PMC12609538`), it captures both extreme coastal salt/wind tolerance (`ECe 14.20`, brief `-3 °C` mature vs `-1 to 0 °C` young freeze threshold) and South/Central Florida invasive restrictions.

Operational guidance preserves genuine regional disagreements without flattening them: Florida late-summer veneer/cleft grafting vs Indian *Mimusops hexandra* rootstocks/inarching and Philippine marcotting (`F_N-49` vs `HS1`); August nitrogen cutoff and soil Fe chelate/sulfate selection (`HS1` Tables 2–3); combining the skin-scratch test (`tan/amber`, zero/minimal latex) with CTAHR's warning that scurf color fails on certain varieties; separating `<15 °C` chilling injury of unripe hard fruit (`F_N-36`) from `35 °F` (`1.7 °C`) firm-ripe storage (`Morton`); and clear safety warnings against hooked saponin-bearing seeds (`>6` toxic), cooked latex gumming, and hazardous `CaC2` carbide ripening (`PMC13745804`). Status remains `draft` pending field reports and cultivar-level cross-pollination/chilling trials.

## Rubric Assessment

Dimensions follow `RUBRIC.md` (`0–4` per dimension): `I /10` (Importance & Identity), `S /10` (Source Grounding), `F /15` (Fidelity & Contrasts), `C /5` (Clarity), `Q /10` (Quantified Guidance), `T /15` (Practical Utility & Triage), `D /10` (Domain Safety & Compliance), `G /5` (Gap Honesty), `O /10` (OKF v0.2 Conformance), and `N /10` (Navigation & Cross-links).

| Entity | Ratings (`I/S/F/C/Q/T/D/G/O/N`) | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| :--- | :--- | :---: | :---: | :---: | :---: | :--- |
| `crops/sapodilla.md` | 4/4/4/4/4/3.5/4/4/4/4 | 40.0 | 38.13 | 20.0 | 98.13 | Add paired-cultivar self-incompatibility compatibility matrix once controlled FL/Asian trials are available. |
| `procedures/establish-sapodilla.md` | 4/4/4/4/4/3.5/4/4/4/4 | 40.0 | 38.13 | 20.0 | 98.13 | Add empirical saline-irrigation EC thresholds distinct from foliar sea-salt spray survival and multi-site field logs. |
| `procedures/harvest-sapodilla.md` | 4/4/4/4/4/4/4/4/4/4 | 40.0 | 40.0 | 20.0 | 100.0 | Verify cultivar-specific unripe chilling thresholds (`14–15 °C`) and ethylene-chamber protocols in field trials. |
| `sources/sapodilla-research.md` | 4/4/4/4/3.5/3/4/4/4/4 | 40.0 | 35.0 | 20.0 | 95.0 | Keep `status: draft`; incorporate regional marcotting-vs-grafting trials and grower field observations. |

Validation note: Passed `audit_crop.py sapodilla white-sapote black-sapote canistel` (16 concepts checked) and standalone `check_bundle.py` across the 16-document `w3-c7-sapotes` staging subset (`57 claims`, `60 local references`); card usability, external link liveness after authoring, and grower field outcomes remain untested.
