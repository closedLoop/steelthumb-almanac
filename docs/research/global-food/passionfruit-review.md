# Passionfruit Collection Review

Reviewed against the SteelThumb Almanac content rubric after authoring the `passionfruit` collection in OKF v0.2 (`crops/passionfruit.md`, `procedures/establish-passionfruit.md`, `procedures/harvest-passionfruit.md`, `sources/passionfruit-research.md`).

## Evidence & Reader Task Walk

- **Evidence quality:** Grounded in 7 inspected HTTP-200 institutional, botanical, and peer-reviewed sources: UH Cooperative Extension Circular 345 (`uh_aec345`), Florida FSHS field trials (`fshs_morton_pf`, `fshs_knight_pf`), Julia Morton (*Fruits of Warm Climates*), USDA-ARS GRIN-Global (`Taxon 26962`), NParks Flora & Fauna Web, and *Frontiers in Plant Science* (2026). Key botanical and management divergences—yellow *flavicarpa* self-incompatibility vs. self-fertile purple/hybrid cultivars (`'Possum Purple'`), South African unpruned yield retention (`~35%` higher years 3–4) vs. Australian/NZ annual renewal pruning, and natural ground-drop gathering vs. India/Israel full-color purple vine-picking—are preserved explicitly.
- **Reader tasks:** A grower can distinguish *f. edulis* vs. *f. flavicarpa* form fit, pair cross-compatible *flavicarpa* genotypes or graft purple scions onto *Fusarium*/nematode-resistant yellow rootstocks above mulch level, engineer `8–10 ft` trellises rated `>= 300 lb` per 20-ft crossbar, avoid mower/trimmer basal collar injury, time spray exclusions around morning (`f. edulis`) vs. afternoon (`f. flavicarpa`) blooms while conserving carpenter bees (*Xylocopa* spp.), diagnose *Alternaria* brown spot / woodiness virus / broad mites / *Pythium* wilt, collect dropped fruit `1–2x/week`, and discard unripe green cyanogenic pulp.

## Rubric Table

Dimensions (`I/S/F/C` 40 = 10/10/15/5; `Q/T/D/G` 40 = 10/15/10/5; `O/N` 20 = 10/10).

| Entity | Ratings (I/S/F/C/Q/T/D/G/O/N) | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [passionfruit](../../../skills/steelthumb-almanac/references/crops/passionfruit.md) | 4/4/4/4/4/3/4/4/4/4 | 40.0 | 36.25 | 20.0 | 96.25 | Add cultivar-specific yellow *flavicarpa* cross-compatibility pair matrix (`-1` on `T`). |
| [establish-passionfruit](../../../skills/steelthumb-almanac/references/procedures/establish-passionfruit.md) | 4/4/4/4/4/4/3/4/4/4 | 40.0 | 37.5 | 20.0 | 97.5 | Add container root-volume limits for frost-zone growers (`-1` on `D`). |
| [harvest-passionfruit](../../../skills/steelthumb-almanac/references/procedures/harvest-passionfruit.md) | 4/4/4/4/4/4/4/4/4/4 | 40.0 | 40.0 | 20.0 | 100.0 | Captures pruning conflict, bloom hours, Xylocopa pollination, diagnostics, and cyanogenic safety. |
| [passionfruit-research](../../../skills/steelthumb-almanac/references/sources/passionfruit-research.md) | 4/4/4/4/3/4/3/4/4/4 | 40.0 | 35.0 | 20.0 | 95.0 | Source ledger; add chilled-storage RH/temperature decay curves when peer-reviewed trials are inspected (`-1` on `Q/D`). |

No release blockers found (`all files >= 60/100`, all `I/S/F/T/O/N >= 3`). Remaining evidence gaps in [passionfruit-research](../../../skills/steelthumb-almanac/references/sources/passionfruit-research.md):
- *Missing fact -> affected decision -> next evidence:* Named cultivar S-allele cross-compatibility tables for *f. flavicarpa*, frost-zone container root-volume sizing, and refrigerated storage temperature/RH decay limits -> orchard pollenizer layout and cold storage -> inspect comparative cultivar/postharvest trials.

## Validation

Run `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py passionfruit` and `python3 .agents/skills/build-crop-knowledge/scripts/check_bundle.py skills/steelthumb-almanac/references` after edits.
