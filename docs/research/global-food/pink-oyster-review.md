---
title: Pink oyster mushroom crop knowledge collection review
description: Rubric evaluation and practitioner task walkthrough for the OKF v0.2 pink-oyster collection.
---

# Pink oyster mushroom (*Pleurotus djamor*) — crop collection review

Collection audited:
- Crop hub: [pink-oyster.md](../../../skills/steelthumb-almanac/references/crops/pink-oyster.md)
- Establish procedure: [establish-pink-oyster.md](../../../skills/steelthumb-almanac/references/procedures/establish-pink-oyster.md)
- Harvest & handle procedure: [harvest-pink-oyster.md](../../../skills/steelthumb-almanac/references/procedures/harvest-pink-oyster.md)
- Source dossier: [pink-oyster-research.md](../../../skills/steelthumb-almanac/references/sources/pink-oyster-research.md)

## Practitioner task walkthrough

1. **Task 1 — Receiving spawn & avoiding lethal refrigeration**: A grower opens [pink-oyster.md](../../../skills/steelthumb-almanac/references/crops/pink-oyster.md) and reads `never-refrigerate-spawn` in [establish-pink-oyster.md](../../../skills/steelthumb-almanac/references/procedures/establish-pink-oyster.md). Even if a generic supplier sheet suggests "refrigerate grain spawn 6 months", Mycelia (<8–10 °C fatal) and Field & Forest (<46–50 °F fatal; store ambient and use in 2 weeks) override generic cold storage. Spawn is also spaced apart so vigorous metabolic respiration does not overheat bags to death within 24 hours.
2. **Task 2 — Warm side-slit establishment & FAE**: The grower inoculates pasteurized chopped straw or supplemented sawdust (or opens side X-cuts on a block at 25–30 °C spawn run, 11–16 d) and fruits at 68–85 °F (up to 95 °F humid), 85–95% RH, 800–1,500 lux / 12 h light, and CO2 <1,000 ppm with filtered outdoor exhaust and NIOSH N95/N100 protection.
3. **Task 3 — Rapid harvest & 24–48 h use/preservation**: [harvest-pink-oyster.md](../../../skills/steelthumb-almanac/references/procedures/harvest-pink-oyster.md) flags picking while vibrant coral-pink before margins flatten, fade grey-brown, smell fishy/ammonia-like, and dump light-pink spores; it locks fresh consumption/cooking within 24–48 h or immediate 60 °C hot-air dehydration (8 h) and keeps resting blocks warm between 2–4 flushes spaced 10–21 days apart.

## Rubric scoring

Composite score vector: `2/2/2/2/2/2/2/2/2/2` = **20.0 / 20.0**

| Dim | Code | Weight | Score | Weighted | Evidence summary |
| :--- | :---: | :---: | :---: | :---: | :--- |
| Identification & biology | `I` | 10 | 2 | 2.0 | Explicitly separates tropical *P. djamor* fruiting bodies from vascular plants, notes *P. salmoneo-stramineus* synonymy, wispy mycelium appearance, and light-pink-to-white drying spore print. |
| Site & substrate | `S` | 10 | 2 | 2.0 | Warm 68–95 °F fruiting, 25–30 °C spawn run (28 °C / pH 7.5 lab opt), pasteurized agricultural straws/bagasse/sawdust, avoiding cold outdoor <50 °F woodchips and heavy-metal substrates. |
| Failure & diagnostics | `F` | 15 | 2 | 3.0 | Diagnoses cold-killed slimy spawn (<8–10 °C), <24 h metabolic bag overheating, falsely discarded wispy spawn run, and ammonia/fish-odor over-mature spoilage. |
| Contraindications & conflicts | `C` | 5 | 2 | 1.0 | Exposes and resolves the North Spore 6-month refrigeration boilerplate contradiction (`contradicts` evidence), notes zero-chill interflush handling, and reconciles spore-print color descriptions. |
| Quantitative precision | `Q` | 10 | 2 | 2.0 | Verified closed `quantity` nodes cover lethal cold floor (8–10 °C), spawn run (11–16 d), fruiting temp (68–85 °F), interflush interval (10–21 d), and ambient shelf life (24–48 h). |
| Procedure completeness | `T` | 15 | 2 | 3.0 | Full lifecycle from ambient spawn receipt/inoculation/side-slit opening through multi-flush harvest, culinary crisp-cooking, 60 °C dehydration, and exhaust/PPE hygiene. |
| Domain safety | `D` | 10 | 2 | 2.0 | Explicit tent exhaust + NIOSH N95/N100 respirator warning against Hypersensitivity Pneumonitis, thorough cooking note, toxin/heavy-metal substrate caution, and zero-refrigeration spawn guard. |
| Global generalizability | `G` | 5 | 2 | 1.0 | Synthesizes North American specialty suppliers, Belgian Mycelia commercial data, Brazilian taxonomy notes, and ICAR/GBPUAT Indian straw trials & solar/hot-air dehydration studies. |
| OKF v0.2 structure | `O` | 10 | 2 | 2.0 | Strict OKF v0.2 frontmatter, quoted YAML scalars, valid `steelthumb.relations`, matched anchors, verified HTTP 200 footnotes/sources, and `applies_to` visibility. |
| Navigation & gaps | `N` | 10 | 2 | 2.0 | Clean seed-packet table, direct crop/procedure links, cross-links to temperate oyster/king oyster contrasts, and transparent cold-chill fresh fruitbody shelf-life gap. |

## Open gaps and validation record

- **Open gaps**: Species-specific fresh culinary chilling-injury vs 4 °C spoilage curve in perforated retail wraps (`P. djamor` fresh fruiting bodies only).
- **Checks run**: `audit_crop.py pink-oyster` and cluster `audit_crop.py` + `check_bundle.py`.
