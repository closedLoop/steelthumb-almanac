# Safou (*Dacryodes edulis*) — Editorial Review & Rubric Assessment

## Scope & Bundle Files

- Profile: `skills/steelthumb-almanac/references/crops/safou.md`
- Establishment: `skills/steelthumb-almanac/references/procedures/establish-safou.md`
- Harvest & Cooking: `skills/steelthumb-almanac/references/procedures/harvest-safou.md`
- Source Synthesis: `skills/steelthumb-almanac/references/sources/safou-research.md`

## Five-Decision Field Walkthrough

1. **Site, Climate & Soil Selection**: Targets strictly frost-free humid lowland forest/gallery-forest environments (<=1,000 m, 1,400–4,000 mm rainfall, 23–25 °C MAT) on deep ferrallitic or volcanic soils around pH 5.0–6.5, giving seedlings shade before full sun.
2. **Taxonomic Disambiguation, Varieties & Propagation**: Explicitly resolves the "African plum" ambiguity by separating *Dacryodes edulis* (Burseraceae butterfruit: imparipinnate 5–8 leaflet pairs, dark-violet savory cooked mesocarp, `var. edulis` thick pulp vs `var. parvicarpa` thin pulp) from *Vitex doniana* (Lamiaceae black plum) and *Prunus africana* (Rosaceae bitter almond stinkwood). Propagation highlights why wild seedlings split nearly 47.4% pure male (vs 82.6% female-functional cultivated trees) and why 42%-moisture recalcitrant seeds die in 14 d at 25 °C or 5 °C, directing elite orchardists to 4–6 mo dormant-detached air layering (up to 80% success) or <7 d fresh-sown rootstocks at `10 × 10 m`.
3. **Orchard Care & Pollination**: Bees pollinate main May–Oct and minor Nov–Mar crop cycles; orchard trees stay <=12 m with minimal post-plant ring-slashing.
4. **Diagnostics & Field Troubleshooting**: Maps zone-specific foliar/fruit pathology from 2026 Cameroon surveys (*Cercospora* 64.03% severity in highlands/bimodal zones; anthracnose 50.46% severity in monomodal zones; red rust, dieback, peri-peduncular fruit rot) alongside ICRAF's dipteran leaf miner, *Sylepta baltoata* leaf-burning caterpillars, and *Carpophilus* nitidulid seed-boring beetles.
5. **Harvest, Rot Triage & Savory Culinary Handling**: Balances bruising sensitivity (7–10 d -> 3 d spoilage driven 80% by *Botryodiplodia theobromae* and *Rhizopus stolonifer*) with the crucial thermal cooking principle (60–85 °C enzymatic softening in salted water/embers vs enzyme-inactivating vigorous boiling that keeps pulp firm) and dehydrated flour processing (`4.75 d` softening + `40.55 h` at `41.83 °C`).

## Rubric Scorecard (`w4-c1-african-indigenous-fruits` — `safou`)

Rubric scores (`I/S/F/C/Q/T/D/G/O/N`): `3/4/3/3/4/3/4/3/4/4`

| Dimension | Score (0–4) | Justification |
| --- | --- | --- |
| **I** Identifiable & taxonomic precision | 3 | Clear *var. edulis* vs *var. parvicarpa* key, USDA GRIN + ICRAF alignment, and explicit separation from *Vitex doniana* and *Prunus africana*; omits POWO live link (HTTP 403). |
| **S** Source groundability | 4 | 7 verified HTTP 200 primary sources (GRIN, ICRAF, PFAF, PMC9571564, PMC10827379, PLOS ONE, ATS 2026 disease mapping). |
| **F** Field/practice fidelity | 3 | Concrete 10×10 m spacing, recalcitrant 5/15/25 °C moisture limits, 60–85 °C vs boiling physics, and optimized drying profile; misses open-access IBA marcotting dosing and grafting trials. |
| **C** Conflict & uncertainty handling | 3 | Addresses common-name overlap ("African plum"), wild vs cultivated sex distortion, and rapid softening vs spoilage limits cleanly. |
| **Q** Quick Reference completeness | 4 | Full 8-row synthesis spanning varietal traits, sex/recalcitrance, diagnostics, culinary softening, fodder caution, and gaps. |
| **T** Task-aligned procedures | 3 | Clear clonal marcotting/fresh-seed establishment (`establish-safou.md`) and anti-bruise/60–85 °C savory cooking (`harvest-safou.md`) guides. |
| **D** Diagnostic utility | 4 | High zone-resolved Cameroonian disease severity metrics (*Cercospora* 64%, anthracnose 50.5%, red rust, peri-peduncular rot) plus *Botryodiplodia*/*Rhizopus* & *Carpophilus*/*Sylepta* checks. |
| **G** Explicit research gaps | 3 | Clearly isolates missing open-access IBA/girdling marcotting specs, disease IPM action thresholds, and cold-storage limits. |
| **O** OKF v0.2 conformance | 4 | Passes all OKF v0.2 metadata, `<a id>` claim anchors, finite numeric quantities, `applies_to` links, and footnote checks. |
| **N** No unverified claims or fluff | 4 | Zero fabricated reviews, verified flags, or inaccessible PoW/paywall citations (`Fruits`/Anubis skipped honestly). |

- **Weighted breakdown** (`I*10+S*10+F*15+C*5 = 130/4 = 32.5/40`; `Q*10+T*15+D*10+G*5 = 140/4 = 35.0/40`; `O*10+N*10 = 80/4 = 20.0/20`): **Total = 87.5 / 100**.

## Identified Research Gaps (`missing fact -> affected decision -> next evidence`)

1. **Hormonal auxin rates (e.g., IBA ppm), ring-bark width, and grafting survival % (`var. edulis` scion compatibility) -> Optimizing clonal propagation throughput beyond raw 4–6 mo air layering -> Open-access ICRAF/CIRAD horticultural propagation trial.**
2. **Economic fungicide/sanitation spray intervals for *Cercospora* leaf spot and anthracnose across humid agroecological zones -> Reducing orchard defoliation and peri-peduncular fruit drop -> Open-access Cameroonian/Nigerian plant pathology control trial.**
3. **Low-temperature chilling threshold and modified-atmosphere packaging shelf life (`days at 8–12 °C`) -> Extending fresh urban export without accelerating rotting -> Open-access tropical postharvest storage trial on *D. edulis*.**

## Validation Note

- Structural conformance, claim anchors, footnotes, and verified URLs checked via `audit_crop.py safou` and `check_bundle.py skills/steelthumb-almanac/references`.
