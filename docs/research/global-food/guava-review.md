# Guava Collection Review

Reviewed against the SteelThumb Almanac content rubric after authoring the `guava` OKF v0.2 collection (`crops/guava.md`, `procedures/establish-guava.md`, `procedures/prune-and-bag-guava.md`, `procedures/harvest-guava.md`, `sources/guava-research.md`).

## Evidence & Reader Task Walk

- **Evidence quality:** Grounded in 10 inspected HTTP-200 primary sources covering UF/IFAS Extension, three peer-reviewed *Proc. Fla. State Hort. Soc.* studies (Peña et al. 1999; Rafie & Mullins 2008; Wasielewski et al. 2015), TNAU Agritech Portal, Julia Morton (*Fruits of Warm Climates*), Rashid et al. 2024 bagging RCBD trials (*JOARPS*), Frontiers in Plant Science (2026), USDA-ARS GRIN-Global (`Taxon 30205`), and NParks Flora&FaunaWeb.
- **Reader tasks:** A grower can distinguish *Psidium guajava* from cold-hardier pineapple guava (`feijoa`), select clonal air-layers/cuttings/grafted trees over variable seedlings, establish trees on `2–3 ft` drainage mounds with freeze thresholds and Florida containment practices, head back past-season terminals (`10–15 cm`) to force flowering new wood at a reachable `3–8 ft` canopy height, thin and bag fruitlets before `55 mm` diameter in Delnet/non-woven/vented paper bags against *Anastrepha*/*Ceratitis*/*Bactrocera* flies, pick soft climacteric vs crisp white vs non-climacteric cultivars accurately, and diagnose fly stings vs *Tegolophus*/*Brevipalpus* mites vs boron deficiency vs anthracnose.

## Rubric Table

Dimensions (`I/S/F/C` 40 = 10/10/15/5; `Q/T/D/G` 40 = 10/15/10/5; `O/N` 20 = 10/10).

| Entity | Ratings (I/S/F/C/Q/T/D/G/O/N) | Research /40 | Usefulness /40 | Structure /20 | Total /100 | Deduction and next work |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| [guava](../../../skills/steelthumb-almanac/references/crops/guava.md) | 4/4/4/4/4/4/3/4/4/4 | 40.0 | 37.5 | 20.0 | 97.5 | Missing comparative rootstock resistance data for *Meloidogyne enterolobii* (`-1` on `D`). |
| [establish-guava](../../../skills/steelthumb-almanac/references/procedures/establish-guava.md) | 4/4/4/4/4/4/3/4/4/4 | 40.0 | 37.5 | 20.0 | 97.5 | Document air-layering ring-barking step details if propagation card is split later (`-1` on `D`). |
| [prune-and-bag-guava](../../../skills/steelthumb-almanac/references/procedures/prune-and-bag-guava.md) | 4/4/4/4/4/4/4/4/4/4 | 40.0 | 40.0 | 20.0 | 100.0 | Full operational coverage of terminal-wood pruning + `<55 mm` breathable fruit fly bagging. |
| [harvest-guava](../../../skills/steelthumb-almanac/references/procedures/harvest-guava.md) | 4/4/4/4/4/4/4/4/4/4 | 40.0 | 40.0 | 20.0 | 100.0 | Clear cultivar-specific ripening distinction and diagnostic separation between mites, boron cracking, and fruit flies. |
| [guava-research](../../../skills/steelthumb-almanac/references/sources/guava-research.md) | 4/4/4/4/3/3/3/4/4/4 | 40.0 | 32.5 | 20.0 | 92.5 | Source index rather than grower card; track nematode-resistant *Psidium* rootstocks (`-1` on `Q/T/D`). |

No release blockers found (`all files >= 60/100`, all `I/S/F/T/O/N >= 3`). Remaining evidence gaps in [guava-research](../../../skills/steelthumb-almanac/references/sources/guava-research.md):
- *Missing fact -> affected decision -> next evidence:* Field resistance ratings of *Psidium* rootstocks against *Meloidogyne enterolobii* and comparative seasonal crop-load tradeoffs under spring vs autumn terminal heading -> rootstock choice and crop forcing timing -> inspect open-access rootstock and crop-regulation field trials.

## Validation

Run `python3 /home/gibson/.gemini/antigravity-cli/brain/29768381-aaf2-4d33-92d4-e38c67af8047/scratch/audit_crop.py guava` and `python3 .agents/skills/build-crop-knowledge/scripts/check_bundle.py skills/steelthumb-almanac/references` after edits.
