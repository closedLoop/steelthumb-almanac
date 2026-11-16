#!/usr/bin/env python3
"""Build a static, accessible Warm Garden Blueprint HTML + raw OKF web edition of SteelThumb Almanac."""

from __future__ import annotations

import argparse
import csv
import html
import json
import re
import shutil
import subprocess
from dataclasses import dataclass, field
from pathlib import Path
from urllib.parse import unquote, urlsplit

import markdown
import yaml

Loader = getattr(yaml, "CSafeLoader", yaml.SafeLoader)

SECTIONS: list[dict[str, str]] = [
    {
        "slug": "crops",
        "title": "Crops",
        "singular": "Crop",
        "description": "Cultivated food, beverage, herbal-infusion, spice, sweetener, coastal, microgreen, and cultivated-fungi crop hubs.",
    },
    {
        "slug": "procedures",
        "title": "Procedures",
        "singular": "Procedure",
        "description": "Step-by-step sowing, establishment, pruning, diagnostic inspection, harvest, curing, and postharvest tasks.",
    },
    {
        "slug": "cultivars",
        "title": "Cultivars",
        "singular": "Cultivar",
        "description": "Named cultivated selections and documented regional or varietal performance traits.",
    },
    {
        "slug": "systems",
        "title": "Growing Systems",
        "singular": "Growing System",
        "description": "Container geometries, high tunnels, hydroponic/aquaponic units, mushroom fruiting blocks, and protected beds.",
    },
    {
        "slug": "guides",
        "title": "Guides",
        "singular": "Guide",
        "description": "Cross-cutting care, water management, diagnostics, safety, and teaching guides.",
    },
    {
        "slug": "methods",
        "title": "Methods",
        "singular": "Measurement Method",
        "description": "Measurement and yield calculation conventions with units and sample bounds.",
    },
    {
        "slug": "sources",
        "title": "Sources",
        "singular": "Source",
        "description": "Inspected primary horticultural, extension, botanical, and peer-reviewed source catalogs and reuse terms.",
    },
]

SECTION_BY_SLUG = {s["slug"]: s for s in SECTIONS}

CATEGORY_LABELS: dict[str, str] = {
    "fruit-and-nut": "Fruit & Nut",
    "herb-spice-flower": "Herb, Spice & Flower",
    "leaf-and-stem": "Leaf & Stem",
    "root-and-allium": "Root & Allium",
    "fruiting-veg-and-gourd": "Fruiting Veg & Gourd",
    "pulse-grain-oilseed": "Pulse, Grain & Oilseed",
    "cultivated-fungi": "Cultivated Fungi",
    "microgreen-stage": "Microgreen Stage",
    "aquatic-and-specialty": "Aquatic & Specialty",
}

SOCIAL_IMAGE_PATH = "/assets/steelthumb-hero-garden-after.webp"
SOCIAL_IMAGE_ALT = "SteelThumb backyard garden with local-first planning and telemetry overlay."
BRAND_ICON_PATH = "/assets/steelthumb-logo-blueprint-icon.png"


@dataclass
class DocRecord:
    section: str
    slug: str
    rel_path: str  # relative to bundle root, POSIX e.g. 'crops/blueberry.md'
    route: str     # e.g. '/almanac/crops/blueberry/'
    raw_route: str # e.g. '/almanac/raw/crops/blueberry.md'
    doc_type: str
    title: str
    description: str
    status: str
    ontology_version: str
    license_name: str
    category: str
    sources: list[dict]
    claims: list[dict]
    relations: list[dict]
    body_md: str
    body_html: str = ""
    local_links: set[str] = field(default_factory=set)
    backlinks: list[str] = field(default_factory=list)


def normalize_base_path(base_path: str) -> str:
    clean = "/" + base_path.strip("/")
    return "" if clean == "/" else clean


def clean_meta_text(text: str) -> str:
    collapsed = re.sub(r"\s+", " ", (text or "").replace('"', "'")).strip()
    return collapsed


def esc_attr(text: str) -> str:
    return html.escape(text, quote=False).replace('"', "&quot;")


def fit_title(raw_title: str, suffix: str = " - SteelThumb Almanac") -> str:
    base = clean_meta_text(raw_title) or "SteelThumb Almanac"
    if len(base) + len(suffix) <= 84:
        candidate = base + suffix
    elif len(base) <= 84:
        candidate = base
    else:
        candidate = base[:80].rsplit(" ", 1)[0].rstrip(" ,;:-") + "..."
    if len(candidate) < 10:
        candidate = (candidate + " - SteelThumb").strip()
    return candidate[:84]


def fit_description(raw_desc: str, fallback: str) -> str:
    text = clean_meta_text(raw_desc) or clean_meta_text(fallback)
    pad = " Source-linked OKF v0.2 gardening reference draft on SteelThumb Almanac."
    if len(text) < 50:
        if not text.endswith((".", "!", "?")):
            text = text + "."
        text = (text + pad).strip()
    if len(text) > 300:
        text = text[:296].rsplit(" ", 1)[0].rstrip(" ,;:-") + "..."
    return text


def detect_git_sha(bundle_root: Path, explicit_sha: str | None) -> str:
    if explicit_sha:
        return explicit_sha.strip()
    try:
        return subprocess.check_output(
            ["git", "-C", str(bundle_root), "rev-parse", "--short=12", "HEAD"],
            text=True,
            stderr=subprocess.DEVNULL,
        ).strip()
    except Exception:
        return "local-draft"


def load_crop_categories(targets_csv: Path | None) -> tuple[dict[str, str], dict]:
    """Return map of crop filename (e.g. 'blueberry.md') -> category slug, plus summary stats."""
    crop_cat: dict[str, str] = {}
    stats = {"candidates": 0, "linked_candidates": 0, "queued_candidates": 0, "shared_profiles": 0}
    if not targets_csv or not targets_csv.is_file():
        return crop_cat, stats
    with targets_csv.open("r", encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    stats["candidates"] = len(rows)
    seen_profiles: set[str] = set()
    for row in rows:
        prof = (row.get("profile") or "").strip()
        cat = (row.get("category") or "").strip()
        if prof:
            stats["linked_candidates"] += 1
            if prof in seen_profiles:
                stats["shared_profiles"] += 1
            seen_profiles.add(prof)
            fname = Path(prof).name
            if fname not in crop_cat and cat:
                crop_cat[fname] = cat
        else:
            stats["queued_candidates"] += 1
    return crop_cat, stats


def parse_frontmatter(text: str) -> tuple[dict, str]:
    match = re.match(r"\A---\r?\n(.*?)\r?\n---\r?\n(.*)\Z", text, re.S)
    if not match:
        return {}, text
    meta = yaml.load(match[1], Loader=Loader) or {}
    return (meta if isinstance(meta, dict) else {}), match[2]


def preprocess_markdown(md_text: str) -> str:
    # Remove redundant first H1 if desired? Keep full body untouched, just ensure blank line
    # after standalone `<a id="..."></a>` so Markdown lists/headings immediately below parse properly.
    return re.sub(r"^(<a\s+id=[\"'][^\"']+[\"']\s*>\s*</a>)\s*\n(?=(?:#{1,6}\s|[-*+]\s|\d+\.\s|\|))", r"\1\n\n", md_text, flags=re.M)


def resolve_bundle_href(href: str, doc_rel_path: str, base_path: str, known_docs: dict[str, DocRecord]) -> tuple[str, str | None, bool]:
    """Return (rewritten_href, target_rel_path_if_local_doc, is_external)."""
    raw_href = href.strip()
    if not raw_href or raw_href.startswith("#"):
        return raw_href or "#", None, False
    parts = urlsplit(raw_href)
    if parts.scheme or parts.netloc:
        return raw_href, None, parts.scheme in {"http", "https"}

    raw_path = unquote(parts.path)
    frag = f"#{parts.fragment}" if parts.fragment else ""

    origin_parts = Path(doc_rel_path).parent.parts
    if raw_path.startswith("/"):
        joined = raw_path.lstrip("/")
    elif raw_path == "":
        return frag or "#", None, False
    else:
        stack = list(origin_parts)
        for seg in raw_path.split("/"):
            if seg in ("", "."):
                continue
            elif seg == "..":
                if stack:
                    stack.pop()
            else:
                stack.append(seg)
        joined = "/".join(stack)

    if joined == "index.md":
        return f"{base_path}/{frag}", None, False
    if joined in known_docs:
        return f"{known_docs[joined].route}{frag}", joined, False
    return f"{base_path}/raw/{joined}{frag}", None, False


def rewrite_html_links_and_tables(raw_html: str, doc_rel_path: str, base_path: str, known_docs: dict[str, DocRecord]) -> tuple[str, set[str]]:
    local_targets: set[str] = set()

    def _rewrite_anchor(match: re.Match) -> str:
        prefix, href_val, suffix = match.group(1), match.group(2), match.group(3)
        unescaped = html.unescape(href_val)
        new_href, target_rel, is_ext = resolve_bundle_href(unescaped, doc_rel_path, base_path, known_docs)
        if target_rel:
            local_targets.add(target_rel)
        safe_href = html.escape(new_href, quote=True)
        extra = ""
        if is_ext and "rel=" not in (prefix + suffix):
            extra = ' target="_blank" rel="noopener noreferrer"'
        return f'{prefix}{safe_href}{suffix}{extra}'

    # Split on <pre>...</pre> and <code>...</code> so code snippets remain untouched
    chunks = re.split(r"(<pre\b[^>]*>.*?</pre>|<code\b[^>]*>.*?</code>)", raw_html, flags=re.S | re.I)
    for idx in range(0, len(chunks), 2):
        seg = chunks[idx]
        seg = re.sub(r'(<a\b[^>]*?\bhref=")([^"]*)("[^>]*?)', _rewrite_anchor, seg, flags=re.I)
        # Wrap tables in accessible responsive scroll wrapper per modern-web-guidance
        seg = re.sub(
            r"(<table\b.*?</table>)",
            r'<div tabindex="0" role="region" aria-label="Reference table" class="table-wrapper">\1</div>',
            seg,
            flags=re.S | re.I,
        )
        chunks[idx] = seg
    return "".join(chunks), local_targets


def format_quantity(q: dict) -> str:
    prop = str(q.get("property") or "").replace("_", " ")
    unit = str(q.get("unit") or "")
    if "value" in q:
        val = str(q["value"])
    elif "min" in q and "max" in q:
        val = f"{q['min']}–{q['max']}"
    else:
        val = ""
    basis = f" ({q['basis']})" if q.get("basis") else ""
    return f"{prop}: {val} {unit}{basis}".strip()


def build_css() -> str:
    return """\
:root {
  --seed-cream: #F3EFE6;
  --steel-green: #0E3B2E;
  --blueprint-blue: #1F4E79;
  --galvanized-gray: #6B6F72;
  --marigold: #D99A2B;
  --ink: #14241f;
  --white: #fffaf0;
  --border: rgba(14, 59, 46, 0.22);
  --surface: rgba(255, 250, 240, 0.92);
  --font-heading: "Space Grotesk", Inter, system-ui, -apple-system, sans-serif;
  --font-body: Inter, system-ui, -apple-system, sans-serif;
  --font-mono: "Space Mono", ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
}

* { box-sizing: border-box; }
html {
  background: var(--seed-cream);
  color: var(--ink);
  font-family: var(--font-body);
  line-height: 1.55;
  scroll-behavior: smooth;
}
body {
  margin: 0;
  min-height: 100vh;
  display: flex;
  flex-direction: column;
}
body::before {
  content: "";
  position: fixed;
  inset: 0;
  z-index: -1;
  background:
    repeating-linear-gradient(0deg, rgba(31, 78, 121, 0.09) 0 1px, transparent 1px 86px),
    repeating-linear-gradient(90deg, rgba(31, 78, 121, 0.08) 0 1px, transparent 1px 86px),
    var(--seed-cream);
}

a { color: var(--blueprint-blue); text-underline-offset: 2px; }
a:hover { color: var(--steel-green); }
a:focus-visible, button:focus-visible, input:focus-visible, summary:focus-visible, .table-wrapper:focus-visible {
  outline: 3px solid var(--blueprint-blue);
  outline-offset: 2px;
}

.topbar {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  min-height: 70px;
  border-bottom: 1px solid var(--border);
  padding: 10px 32px;
  background: rgba(243, 239, 230, 0.94);
  position: sticky;
  top: 0;
  z-index: 20;
  backdrop-filter: blur(6px);
}
.brand {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  color: var(--steel-green);
  font-family: var(--font-heading);
  font-size: 1.5rem;
  font-weight: 800;
  text-decoration: none;
  letter-spacing: -0.02em;
}
.brand__icon {
  width: 44px;
  height: 44px;
  object-fit: cover;
  object-position: center 13%;
  border: 1px solid rgba(31, 78, 121, 0.26);
  background: var(--seed-cream);
}
.topbar nav {
  display: flex;
  align-items: center;
  flex-wrap: wrap;
  gap: 18px;
  font-size: 0.95rem;
  font-weight: 600;
}
.topbar nav a {
  text-decoration: none;
  color: var(--steel-green);
}
.topbar nav a[aria-current="page"] {
  text-decoration: underline;
  text-decoration-thickness: 2px;
}
.nav-cta {
  padding: 8px 14px;
  background: var(--steel-green);
  color: var(--white) !important;
  border: 1px solid var(--steel-green);
}
.nav-cta:hover {
  background: var(--blueprint-blue);
  border-color: var(--blueprint-blue);
}

.container {
  width: 100%;
  max-width: 1180px;
  margin: 0 auto;
  padding: 28px 24px 56px;
  flex: 1 0 auto;
}

.breadcrumb {
  margin-bottom: 16px;
  font-size: 0.9rem;
}
.breadcrumb > ol {
  list-style: none;
  padding: 0;
  margin: 0;
  display: flex;
  flex-wrap: wrap;
  align-items: center;
  gap: 6px;
}
.breadcrumb > ol > li + li::before {
  content: "/" / "";
  margin-right: 6px;
  color: var(--galvanized-gray);
}
.breadcrumb a { color: var(--blueprint-blue); text-decoration: none; }
.breadcrumb a:hover { text-decoration: underline; }
.breadcrumb a[aria-current="page"] {
  color: var(--ink);
  font-weight: 700;
  text-decoration: underline;
}

.hero-panel {
  background: var(--surface);
  border: 1px solid var(--border);
  border-left: 6px solid var(--steel-green);
  padding: 28px;
  margin-bottom: 24px;
}
.kicker {
  margin: 0 0 6px;
  font-family: var(--font-mono);
  font-size: 0.78rem;
  letter-spacing: 0.08em;
  text-transform: uppercase;
  color: var(--blueprint-blue);
  font-weight: 700;
}
h1, h2, h3 {
  font-family: var(--font-heading);
  color: var(--steel-green);
  letter-spacing: -0.015em;
}
h1 { margin: 0 0 10px; font-size: clamp(1.9rem, 3.2vw, 2.7rem); line-height: 1.12; }
h2 { margin: 28px 0 12px; font-size: 1.45rem; border-bottom: 1px solid var(--border); padding-bottom: 6px; }
h3 { margin: 22px 0 8px; font-size: 1.15rem; }

.lede {
  margin: 0 0 16px;
  font-size: 1.08rem;
  max-width: 72ch;
}

.badge-row {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  align-items: center;
  margin: 12px 0 0;
}
.badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-family: var(--font-mono);
  font-size: 0.78rem;
  padding: 4px 10px;
  border: 1px solid var(--border);
  background: var(--seed-cream);
  color: var(--ink);
  text-decoration: none;
}
.badge--warn {
  border-color: var(--marigold);
  background: rgba(217, 154, 43, 0.16);
}
.badge--action {
  background: var(--steel-green);
  color: var(--white);
  border-color: var(--steel-green);
}
.badge--action:hover {
  background: var(--blueprint-blue);
  color: var(--white);
}

.notice {
  background: rgba(217, 154, 43, 0.12);
  border: 1px solid rgba(217, 154, 43, 0.55);
  padding: 12px 16px;
  margin: 16px 0;
  font-size: 0.94rem;
}

.install-box {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 18px 20px;
  margin-bottom: 24px;
}
.install-box pre {
  margin: 8px 0 0;
  padding: 12px 14px;
  background: #14241f;
  color: #f3efe6;
  font-family: var(--font-mono);
  font-size: 0.85rem;
  overflow-x: auto;
}

.search-panel {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 20px;
  margin-bottom: 24px;
}
.search-row {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  align-items: center;
}
.search-input {
  flex: 1 1 280px;
  padding: 11px 14px;
  font-size: 1rem;
  font-family: var(--font-body);
  border: 2px solid var(--steel-green);
  background: #fff;
  color: var(--ink);
}
.filter-pills {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
  margin-top: 12px;
}
.pill {
  cursor: pointer;
  font-family: var(--font-mono);
  font-size: 0.78rem;
  padding: 5px 11px;
  border: 1px solid var(--border);
  background: var(--seed-cream);
  color: var(--ink);
}
.pill[aria-pressed="true"] {
  background: var(--steel-green);
  color: var(--white);
  border-color: var(--steel-green);
}
.search-status {
  margin: 10px 0 0;
  font-family: var(--font-mono);
  font-size: 0.82rem;
  color: var(--galvanized-gray);
}

.card-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(270px, 1fr));
  gap: 14px;
  margin-top: 14px;
}
.card {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 16px;
  display: flex;
  flex-direction: column;
  gap: 6px;
  content-visibility: auto;
  contain-intrinsic-size: auto 150px;
}
@supports not (content-visibility: auto) {
  .card { contain: layout style paint; }
}
.card h3 {
  margin: 0;
  font-size: 1.05rem;
}
.card h3 a {
  color: var(--steel-green);
  text-decoration: none;
}
.card h3 a:hover { text-decoration: underline; }
.card p {
  margin: 0;
  font-size: 0.9rem;
  color: #2b3a34;
}
.card .card-meta {
  margin-top: auto;
  padding-top: 6px;
  font-family: var(--font-mono);
  font-size: 0.74rem;
  color: var(--blueprint-blue);
}

.doc-layout {
  display: grid;
  grid-template-columns: minmax(0, 1fr);
  gap: 24px;
}
.doc-body {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 24px 28px;
}
.doc-body h1:first-child { display: none; }
.doc-body pre {
  padding: 14px;
  background: #14241f;
  color: #f3efe6;
  overflow-x: auto;
  font-family: var(--font-mono);
  font-size: 0.85rem;
}
.doc-body code {
  font-family: var(--font-mono);
  font-size: 0.88em;
  background: rgba(14, 59, 46, 0.08);
  padding: 1px 5px;
}
.doc-body pre code { background: none; padding: 0; }
.doc-body blockquote {
  margin: 16px 0;
  padding: 8px 16px;
  border-left: 4px solid var(--blueprint-blue);
  background: rgba(31, 78, 121, 0.06);
}
.doc-body a[id] { scroll-margin-top: 90px; }

.table-wrapper {
  overflow-x: auto;
  max-width: 100%;
  margin: 16px 0;
  border: 1px solid var(--border);
  container-type: inline-size;
}
.table-wrapper table {
  width: 100%;
  border-collapse: collapse;
  font-size: 0.93rem;
  background: #fff;
}
.table-wrapper th, .table-wrapper td {
  text-align: left;
  padding: 10px 12px;
  border-bottom: 1px solid rgba(14, 59, 46, 0.14);
  vertical-align: top;
}
.table-wrapper thead th {
  position: sticky;
  top: 0;
  background: var(--steel-green);
  color: var(--white);
  font-family: var(--font-heading);
  font-size: 0.88rem;
  letter-spacing: 0.02em;
}
.table-wrapper tbody tr:nth-child(even) { background: rgba(243, 239, 230, 0.45); }

.panel {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 20px 24px;
}
.panel h2 { margin-top: 0; }

details.inspector {
  background: var(--surface);
  border: 1px solid var(--border);
  padding: 14px 20px;
}
details.inspector summary {
  cursor: pointer;
  font-family: var(--font-heading);
  font-weight: 700;
  color: var(--steel-green);
}
.claim-item {
  border-top: 1px solid rgba(14, 59, 46, 0.14);
  padding: 12px 0;
}
.claim-item:first-child { border-top: none; }
.claim-id {
  font-family: var(--font-mono);
  font-size: 0.82rem;
  font-weight: 700;
  color: var(--blueprint-blue);
}

.site-footer {
  border-top: 1px solid var(--border);
  background: rgba(243, 239, 230, 0.92);
  padding: 20px 32px;
  display: flex;
  flex-wrap: wrap;
  justify-content: space-between;
  gap: 12px;
  font-size: 0.88rem;
  color: var(--ink);
}

@media (max-width: 680px) {
  .topbar { padding: 10px 16px; }
  .brand { font-size: 1.3rem; }
  .brand__icon { width: 38px; height: 38px; }
  .topbar nav { gap: 12px; font-size: 0.88rem; }
  .container { padding: 18px 14px 40px; }
  .hero-panel, .doc-body, .panel { padding: 16px; }
}
"""


def build_js(base_path: str) -> str:
    return f"""\
(() => {{
  const basePath = {json.dumps(base_path)};
  const searchInput = document.getElementById('almanac-search');
  const resultsEl = document.getElementById('almanac-results');
  const statusEl = document.getElementById('almanac-search-status');
  const pills = Array.from(document.querySelectorAll('[data-filter-category], [data-filter-section]'));
  const sectionCards = Array.from(document.querySelectorAll('[data-directory-card]'));

  let activeCat = '';
  let activeType = '';
  let indexData = null;

  async function ensureIndex() {{
    if (indexData) return indexData;
    const resp = await fetch(`${{basePath}}/search-index.json`);
    indexData = await resp.json();
    return indexData;
  }}

  function escapeHtml(s) {{
    return String(s).replace(/[&<>\"']/g, (c) => ({{
      '&': '&amp;', '<': '&lt;', '>': '&gt;', '\"': '&quot;', "'": '&#39;'
    }}[c]));
  }}

  function renderResults(items, totalLabel) {{
    if (!resultsEl) return;
    const slice = items.slice(0, 60);
    if (statusEl) {{
      statusEl.textContent = items.length === 0
        ? 'No matching concepts found.'
        : `Showing ${{slice.length}} of ${{items.length}} matching concepts${{totalLabel ? ' ' + totalLabel : ''}}.`;
    }}
    resultsEl.innerHTML = slice.map((item) => `
      <article class="card">
        <h3><a href="${{escapeHtml(item.u)}}">${{escapeHtml(item.t)}}</a></h3>
        <p>${{escapeHtml(item.d || '')}}</p>
        <div class="card-meta">${{escapeHtml(item.k)}}${{item.c ? ' · ' + escapeHtml(item.c) : ''}}</div>
      </article>
    `).join('');
  }}

  async function updateGlobalSearch() {{
    if (!searchInput || !resultsEl) return;
    const q = searchInput.value.trim().toLowerCase();
    if (!q && !activeCat && !activeType) {{
      resultsEl.innerHTML = '';
      if (statusEl) statusEl.textContent = 'Type to search all 2,700 concepts or pick a crop category below.';
      return;
    }}
    try {{
      const data = await ensureIndex();
      const matched = data.filter((item) => {{
        if (activeCat && item.c !== activeCat) return false;
        if (activeType && item.s !== activeType) return false;
        if (!q) return true;
        return item.t.toLowerCase().includes(q)
          || item.d.toLowerCase().includes(q)
          || (item.c && item.c.toLowerCase().includes(q))
          || item.u.toLowerCase().includes(q);
      }});
      renderResults(matched, q ? `for "${{q}}"` : '');
    }} catch (err) {{
      if (statusEl) statusEl.textContent = 'Search index unavailable offline; use directory links below.';
    }}
  }}

  function updateLocalDirectory() {{
    if (!sectionCards.length) return;
    const q = searchInput ? searchInput.value.trim().toLowerCase() : '';
    let shown = 0;
    for (const card of sectionCards) {{
      const cat = card.getAttribute('data-cat') || '';
      const text = (card.textContent || '').toLowerCase();
      const okCat = !activeCat || cat === activeCat;
      const okQ = !q || text.includes(q);
      const visible = okCat && okQ;
      card.hidden = !visible;
      if (visible) shown += 1;
    }}
    if (statusEl) {{
      statusEl.textContent = `Showing ${{shown}} of ${{sectionCards.length}} entries.`;
    }}
  }}

  if (searchInput) {{
    searchInput.addEventListener('input', () => {{
      if (sectionCards.length) updateLocalDirectory();
      else updateGlobalSearch();
    }});
  }}

  for (const pill of pills) {{
    pill.addEventListener('click', () => {{
      const cat = pill.getAttribute('data-filter-category');
      const sec = pill.getAttribute('data-filter-section');
      if (cat !== null) {{
        activeCat = activeCat === cat ? '' : cat;
        document.querySelectorAll('[data-filter-category]').forEach((b) => {{
          b.setAttribute('aria-pressed', b.getAttribute('data-filter-category') === activeCat ? 'true' : 'false');
        }});
      }}
      if (sec !== null) {{
        activeType = activeType === sec ? '' : sec;
        document.querySelectorAll('[data-filter-section]').forEach((b) => {{
          b.setAttribute('aria-pressed', b.getAttribute('data-filter-section') === activeType ? 'true' : 'false');
        }});
      }}
      if (sectionCards.length) updateLocalDirectory();
      else updateGlobalSearch();
    }});
  }}
}})();
"""


def render_shell(
    *,
    title: str,
    description: str,
    route: str,
    site_url: str,
    base_path: str,
    body_html: str,
    active_nav: str = "almanac",
) -> str:
    canonical_url = f"{site_url.rstrip('/')}{route}"
    social_image_url = f"{site_url.rstrip('/')}{SOCIAL_IMAGE_PATH}"
    safe_title = html.escape(title, quote=False)
    attr_title = esc_attr(title)
    attr_desc = esc_attr(description)
    css_href = f"{base_path}/assets/almanac.css"
    js_src = f"{base_path}/assets/almanac.js"

    return f"""<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <meta name="description" content="{attr_desc}" />
  <meta name="robots" content="index,follow" />
  <link rel="canonical" href="{esc_attr(canonical_url)}" />
  <meta property="og:type" content="website" />
  <meta property="og:locale" content="en_US" />
  <meta property="og:site_name" content="SteelThumb" />
  <meta property="og:url" content="{esc_attr(canonical_url)}" />
  <meta property="og:title" content="{attr_title}" />
  <meta property="og:description" content="{attr_desc}" />
  <meta property="og:image" content="{esc_attr(social_image_url)}" />
  <meta property="og:image:secure_url" content="{esc_attr(social_image_url)}" />
  <meta property="og:image:type" content="image/webp" />
  <meta property="og:image:width" content="1600" />
  <meta property="og:image:height" content="900" />
  <meta property="og:image:alt" content="{esc_attr(SOCIAL_IMAGE_ALT)}" />
  <meta name="twitter:card" content="summary_large_image" />
  <meta name="twitter:site" content="@seankruzel" />
  <meta name="twitter:domain" content="steelthumb.com" />
  <meta name="twitter:url" content="{esc_attr(canonical_url)}" />
  <meta name="twitter:title" content="{attr_title}" />
  <meta name="twitter:description" content="{attr_desc}" />
  <meta name="twitter:image" content="{esc_attr(social_image_url)}" />
  <meta name="twitter:image:alt" content="{esc_attr(SOCIAL_IMAGE_ALT)}" />
  <link rel="icon" type="image/png" href="{BRAND_ICON_PATH}" />
  <link rel="apple-touch-icon" href="{BRAND_ICON_PATH}" />
  <title>{safe_title}</title>
  <link rel="stylesheet" href="{esc_attr(css_href)}" />
</head>
<body>
  <header class="topbar">
    <a class="brand" href="/">
      <img class="brand__icon" src="{BRAND_ICON_PATH}" alt="" aria-hidden="true" />
      <span>SteelThumb</span>
    </a>
    <nav aria-label="Primary">
      <a href="{base_path}/"{' aria-current="page"' if active_nav == 'almanac' else ''}>Almanac</a>
      <a href="{base_path}/crops/"{' aria-current="page"' if active_nav == 'crops' else ''}>Crops</a>
      <a href="{base_path}/procedures/"{' aria-current="page"' if active_nav == 'procedures' else ''}>Procedures</a>
      <a href="/#how-it-works">SteelThumb Home</a>
      <a class="nav-cta" href="https://github.com/closedLoop/steelthumb-almanac" target="_blank" rel="noopener noreferrer">GitHub Repo</a>
    </nav>
  </header>
  <main class="container">
    {body_html}
  </main>
  <footer class="site-footer">
    <span>SteelThumb Almanac (OKF v0.2 reference draft bundle · MIT / CC-BY-SA-4.0 basil sources)</span>
    <span><a href="{base_path}/llms.txt">llms.txt</a> · <a href="{base_path}/raw/index.md">raw/index.md</a> · <a href="mailto:sean+steelthumb@closedloop.tech">sean+steelthumb@closedloop.tech</a></span>
  </footer>
  <script src="{esc_attr(js_src)}" defer></script>
</body>
</html>
"""


def render_breadcrumbs(items: list[tuple[str, str]]) -> str:
    li_parts = []
    for i, (label, href) in enumerate(items):
        is_last = i == len(items) - 1
        current = ' aria-current="page"' if is_last else ""
        li_parts.append(f'<li><a href="{esc_attr(href)}"{current}>{html.escape(label)}</a></li>')
    return f'<nav class="breadcrumb" aria-label="Breadcrumbs"><ol>{"".join(li_parts)}</ol></nav>'


def render_doc_page(
    doc: DocRecord,
    docs_by_rel: dict[str, DocRecord],
    site_url: str,
    base_path: str,
    git_sha: str,
) -> str:
    sec = SECTION_BY_SLUG[doc.section]
    crumbs = render_breadcrumbs([
        ("SteelThumb", "/"),
        ("Almanac", f"{base_path}/"),
        (sec["title"], f"{base_path}/{doc.section}/"),
        (doc.title, doc.route),
    ])

    cat_badge = (
        f'<span class="badge">{html.escape(CATEGORY_LABELS.get(doc.category, doc.category))}</span>'
        if doc.category else ""
    )
    claims_count = len(doc.claims)
    claims_badge = f'<span class="badge">{claims_count} claim{"s" if claims_count != 1 else ""}</span>'
    gh_url = f"https://github.com/closedLoop/steelthumb-almanac/blob/{git_sha}/skills/steelthumb-almanac/references/{doc.rel_path}"

    # Connected concepts (outgoing relations + incoming backlinks)
    related_cards: list[str] = []
    seen_rel: set[str] = set()
    for rel in doc.relations:
        tgt = str(rel.get("target") or "").lstrip("/")
        if tgt in docs_by_rel and tgt not in seen_rel:
            seen_rel.add(tgt)
            target_doc = docs_by_rel[tgt]
            pred = str(rel.get("predicate") or "related").replace("_", " ")
            related_cards.append(
                f'<article class="card"><h3><a href="{esc_attr(target_doc.route)}">{html.escape(target_doc.title)}</a></h3>'
                f'<p>{html.escape(target_doc.description or SECTION_BY_SLUG[target_doc.section]["singular"])}</p>'
                f'<div class="card-meta">{html.escape(pred)} · {html.escape(target_doc.doc_type)}</div></article>'
            )
    for back_rel in doc.backlinks:
        if back_rel not in docs_by_rel or back_rel in seen_rel:
            continue
        seen_rel.add(back_rel)
        src_doc = docs_by_rel[back_rel]
        related_cards.append(
            f'<article class="card"><h3><a href="{esc_attr(src_doc.route)}">{html.escape(src_doc.title)}</a></h3>'
            f'<p>{html.escape(src_doc.description or SECTION_BY_SLUG[src_doc.section]["singular"])}</p>'
            f'<div class="card-meta">Referenced by {html.escape(src_doc.doc_type)}</div></article>'
        )

    related_html = ""
    if related_cards:
        related_html = f"""
<section class="panel" aria-label="Connected concepts">
  <h2>Connected concepts ({len(related_cards)})</h2>
  <div class="card-grid">{"".join(related_cards)}</div>
</section>"""

    # OKF claims & evidence structured inspector
    inspector_rows: list[str] = []
    for cl in doc.claims:
        cid = str(cl.get("id") or "")
        kind = str(cl.get("kind") or "")
        stmt = str(cl.get("statement") or "")
        cond = ((cl.get("applicability") or {}).get("conditions") or "") if isinstance(cl.get("applicability"), dict) else ""
        qty = format_quantity(cl["quantity"]) if isinstance(cl.get("quantity"), dict) else ""
        ev_bits = []
        for ev in cl.get("evidence") or []:
            if isinstance(ev, dict):
                sid = str(ev.get("source_id") or "")
                rel = str(ev.get("relation") or "supports")
                loc = str(ev.get("locator") or "")
                ev_bits.append(f"{rel} via <code>{html.escape(sid)}</code>" + (f" ({html.escape(loc)})" if loc else ""))
        inspector_rows.append(
            f'<div class="claim-item">'
            f'<div><a class="claim-id" href="#{esc_attr(cid)}">#{html.escape(cid)}</a> '
            f'<span class="badge">{html.escape(kind)}</span>'
            + (f' <span class="badge">{html.escape(qty)}</span>' if qty else "")
            + f'</div><p>{html.escape(stmt)}</p>'
            + (f'<p><strong>Applicability:</strong> {html.escape(str(cond))}</p>' if cond else "")
            + (f'<p><strong>Evidence:</strong> {"; ".join(ev_bits)}</p>' if ev_bits else "")
            + '</div>'
        )

    inspector_html = ""
    if inspector_rows:
        inspector_html = f"""
<details class="inspector">
  <summary>Inspect OKF v0.2 Claims &amp; Evidence ({len(doc.claims)} claims, {len(doc.sources)} sources)</summary>
  <div style="margin-top: 10px;">{"".join(inspector_rows)}</div>
</details>"""

    body = f"""
{crumbs}
<section class="hero-panel">
  <p class="kicker">{html.escape(doc.doc_type)} · OKF v{html.escape(doc.ontology_version)}</p>
  <h1>{html.escape(doc.title)}</h1>
  <p class="lede">{html.escape(doc.description or f'{doc.doc_type} reference profile in SteelThumb Almanac.')}</p>
  <div class="badge-row">
    <span class="badge badge--warn">Status: {html.escape(doc.status)}</span>
    {cat_badge}
    {claims_badge}
    <span class="badge">License: {html.escape(doc.license_name)}</span>
    <span class="badge">Rev: {html.escape(git_sha[:12])}</span>
    <a class="badge badge--action" href="{esc_attr(doc.raw_route)}">Raw OKF (.md)</a>
    <a class="badge" href="{esc_attr(gh_url)}" target="_blank" rel="noopener noreferrer">Source on GitHub</a>
  </div>
</section>
<div class="doc-layout">
  <article class="doc-body">
    {doc.body_html}
  </article>
  {related_html}
  {inspector_html}
</div>
"""

    page_title = fit_title(f"{doc.title} ({sec['singular']})")
    page_desc = fit_description(
        doc.description,
        f"{doc.title} — {sec['singular']} guide in SteelThumb Almanac with {len(doc.claims)} source-linked OKF v0.2 claims.",
    )
    return render_shell(
        title=page_title,
        description=page_desc,
        route=doc.route,
        site_url=site_url,
        base_path=base_path,
        body_html=body,
        active_nav=doc.section if doc.section in {"crops", "procedures"} else "almanac",
    )


def render_section_page(
    section: dict[str, str],
    section_docs: list[DocRecord],
    site_url: str,
    base_path: str,
) -> str:
    slug = section["slug"]
    crumbs = render_breadcrumbs([
        ("SteelThumb", "/"),
        ("Almanac", f"{base_path}/"),
        (section["title"], f"{base_path}/{slug}/"),
    ])

    cat_pills = ""
    if slug == "crops":
        present_cats = sorted({d.category for d in section_docs if d.category})
        pills_html = [
            f'<button type="button" class="pill" data-filter-category="" aria-pressed="true">All ({len(section_docs)})</button>'
        ]
        for cat in present_cats:
            cnt = sum(1 for d in section_docs if d.category == cat)
            pills_html.append(
                f'<button type="button" class="pill" data-filter-category="{esc_attr(cat)}" aria-pressed="false">'
                f'{html.escape(CATEGORY_LABELS.get(cat, cat))} ({cnt})</button>'
            )
        cat_pills = f'<div class="filter-pills" role="group" aria-label="Filter crops by category">{"".join(pills_html)}</div>'

    cards = []
    for d in sorted(section_docs, key=lambda x: x.title.lower()):
        cat_label = CATEGORY_LABELS.get(d.category, d.category)
        meta_bits = [d.doc_type]
        if cat_label:
            meta_bits.append(cat_label)
        meta_bits.append(f"{len(d.claims)} claims")
        cards.append(
            f'<article class="card" data-directory-card="1" data-cat="{esc_attr(d.category)}">'
            f'<h3><a href="{esc_attr(d.route)}">{html.escape(d.title)}</a></h3>'
            f'<p>{html.escape(d.description or "")}</p>'
            f'<div class="card-meta">{html.escape(" · ".join(meta_bits))}</div>'
            f'</article>'
        )

    body = f"""
{crumbs}
<section class="hero-panel">
  <p class="kicker">Almanac Collection · {len(section_docs)} Concepts</p>
  <h1>{html.escape(section["title"])}</h1>
  <p class="lede">{html.escape(section["description"])}</p>
</section>
<section class="search-panel" aria-label="Filter {html.escape(section['title'])}">
  <div class="search-row">
    <label for="almanac-search" style="font-weight:700;">Filter {html.escape(section["title"])}:</label>
    <input id="almanac-search" class="search-input" type="search" placeholder="Filter {len(section_docs)} {html.escape(section['title'].lower())}..." autocomplete="off" />
  </div>
  {cat_pills}
  <p id="almanac-search-status" class="search-status">Showing {len(section_docs)} of {len(section_docs)} entries.</p>
</section>
<section class="card-grid" aria-label="{html.escape(section['title'])} directory">
  {"".join(cards)}
</section>
"""

    return render_shell(
        title=fit_title(f"{section['title']} ({len(section_docs)})"),
        description=fit_description(section["description"], f"Browse {len(section_docs)} {section['title'].lower()} in SteelThumb Almanac."),
        route=f"{base_path}/{slug}/",
        site_url=site_url,
        base_path=base_path,
        body_html=body,
        active_nav=slug if slug in {"crops", "procedures"} else "almanac",
    )


def render_home_page(
    docs_by_section: dict[str, list[DocRecord]],
    total_claims: int,
    stats: dict,
    site_url: str,
    base_path: str,
    git_sha: str,
) -> str:
    crops = docs_by_section.get("crops", [])
    total_docs = sum(len(v) for v in docs_by_section.values())
    crumbs = render_breadcrumbs([
        ("SteelThumb", "/"),
        ("Almanac", f"{base_path}/"),
    ])

    cat_pills = "".join(
        f'<button type="button" class="pill" data-filter-category="{esc_attr(cat)}" aria-pressed="false">'
        f'{html.escape(label)} ({sum(1 for d in crops if d.category == cat)})</button>'
        for cat, label in CATEGORY_LABELS.items()
        if any(d.category == cat for d in crops)
    )

    section_cards = []
    for sec in SECTIONS:
        cnt = len(docs_by_section.get(sec["slug"], []))
        section_cards.append(
            f'<article class="card">'
            f'<h3><a href="{base_path}/{sec["slug"]}/">{html.escape(sec["title"])} ({cnt})</a></h3>'
            f'<p>{html.escape(sec["description"])}</p>'
            f'<div class="card-meta">Open {html.escape(sec["title"].lower())} directory</div>'
            f'</article>'
        )

    featured_slugs = [
        "basil", "tomato", "blueberry", "hops", "strawberry", "avocado",
        "coffee", "tea", "oyster-mushroom", "shiitake", "broccoli-microgreens", "sugar-maple",
    ]
    crop_by_slug = {d.slug: d for d in crops}
    featured_cards = []
    for s in featured_slugs:
        d = crop_by_slug.get(s)
        if not d:
            continue
        featured_cards.append(
            f'<article class="card">'
            f'<h3><a href="{esc_attr(d.route)}">{html.escape(d.title)}</a></h3>'
            f'<p>{html.escape(d.description)}</p>'
            f'<div class="card-meta">{html.escape(CATEGORY_LABELS.get(d.category, "Crop"))} · {len(d.claims)} claims</div>'
            f'</article>'
        )

    body = f"""
{crumbs}
<section class="hero-panel">
  <p class="kicker">Open Knowledge Format v0.2 · Source-Linked Growing Reference</p>
  <h1>SteelThumb Almanac</h1>
  <p class="lede">An open, inspectable almanac of crops, procedures, growing systems, cultivars, and primary evidence for home gardeners, market growers, and AI coding agents.</p>
  <div class="badge-row">
    <span class="badge">{len(crops)} Crop Profiles</span>
    <span class="badge">{total_docs} Indexed Concepts</span>
    <span class="badge">{total_claims} Scoped Claims</span>
    <span class="badge badge--warn">Draft · global_coverage: unassessed</span>
    <span class="badge">Pinned Rev: {html.escape(git_sha[:12])}</span>
    <a class="badge badge--action" href="{base_path}/crops/">Browse all {len(crops)} crops</a>
    <a class="badge" href="{base_path}/llms.txt">Agent Index (llms.txt)</a>
    <a class="badge" href="{base_path}/raw/index.md">Raw OKF Bundle</a>
  </div>
  <div class="notice">
    <strong>Evidence scope:</strong> Concepts here carry <code>status: draft</code> with source-attributed applicability boundaries, preserved regional disagreements, and explicit gaps. Registry expansion covers <strong>{stats.get('linked_candidates', len(crops))} / {stats.get('candidates', len(crops))}</strong> food-and-drink candidate entries; field reports are only added from real supplied observations.
  </div>
</section>

<section class="search-panel" aria-label="Search the Almanac">
  <h2 style="margin-top:0;">Search {total_docs} concepts</h2>
  <div class="search-row">
    <label for="almanac-search" class="sr-only" style="font-weight:700;">Search crops, procedures, cultivars, or guides</label>
    <input id="almanac-search" class="search-input" type="search" placeholder="Search crops, cultivars, procedures, mushrooms, citrus, microgreens..." autocomplete="off" />
  </div>
  <div class="filter-pills" role="group" aria-label="Quick crop category filters">
    {cat_pills}
  </div>
  <p id="almanac-search-status" class="search-status">Type to search all {total_docs} concepts or pick a crop category above.</p>
  <div id="almanac-results" class="card-grid" aria-live="polite"></div>
</section>

<section class="install-box" aria-label="Install for AI agents">
  <h2 style="margin-top:0;">Install for your coding or gardening agent</h2>
  <p style="margin:0;">Carry the complete offline-readable OKF v0.2 bundle ({total_docs} Markdown concepts) inside Codex or Agent Skills CLI, or fetch plain Markdown directly from <code>{base_path}/raw/</code>:</p>
  <pre><code>npx skills add closedLoop/steelthumb-almanac --skill steelthumb-almanac
codex plugin marketplace add closedLoop/steelthumb-almanac &amp;&amp; codex plugin add steelthumb-almanac@steelthumb</code></pre>
</section>

<h2>Browse by concept type</h2>
<div class="card-grid">{"".join(section_cards)}</div>

<h2>Featured starting hubs</h2>
<div class="card-grid">{"".join(featured_cards)}</div>
"""

    return render_shell(
        title="SteelThumb Almanac - Source-Linked Crop & Growing Knowledge",
        description=f"Browse {len(crops)} crop hubs, {total_docs} OKF v0.2 concepts, and {total_claims} source-linked claims across food, drinks, fungi, and microgreens.",
        route=f"{base_path}/",
        site_url=site_url,
        base_path=base_path,
        body_html=body,
        active_nav="almanac",
    )


def build_site(
    *,
    bundle_root: Path,
    targets_csv: Path | None,
    out_dir: Path,
    site_url: str,
    base_path: str,
    git_sha: str,
) -> dict:
    base = normalize_base_path(base_path)
    crop_categories, stats = load_crop_categories(targets_csv)

    raw_docs: dict[str, DocRecord] = {}
    for sec in SECTIONS:
        sec_slug = sec["slug"]
        sec_dir = bundle_root / sec_slug
        if not sec_dir.is_dir():
            continue
        for md_path in sorted(sec_dir.glob("*.md")):
            rel = md_path.relative_to(bundle_root).as_posix()
            text = md_path.read_text(encoding="utf-8")
            meta, body_md = parse_frontmatter(text)
            if not meta.get("type"):
                continue
            slug = md_path.stem
            st = meta.get("steelthumb") or {}
            raw_docs[rel] = DocRecord(
                section=sec_slug,
                slug=slug,
                rel_path=rel,
                route=f"{base}/{sec_slug}/{slug}/",
                raw_route=f"{base}/raw/{rel}",
                doc_type=str(meta.get("type") or sec["singular"]),
                title=str(meta.get("title") or slug.replace("-", " ").title()),
                description=str(meta.get("description") or ""),
                status=str(meta.get("status") or "draft"),
                ontology_version=str(st.get("ontology_version") or "0.2"),
                license_name=str(st.get("license") or "MIT"),
                category=crop_categories.get(md_path.name, "") if sec_slug == "crops" else "",
                sources=[s for s in (meta.get("sources") or []) if isinstance(s, dict)],
                claims=[c for c in (st.get("claims") or []) if isinstance(c, dict)],
                relations=[r for r in (st.get("relations") or []) if isinstance(r, dict)],
                body_md=body_md,
            )

    md_parser = markdown.Markdown(
        extensions=["tables", "fenced_code", "footnotes", "toc", "sane_lists"],
        output_format="html5",
    )

    for doc in raw_docs.values():
        md_parser.reset()
        converted = md_parser.convert(preprocess_markdown(doc.body_md))
        rewritten, linked_rels = rewrite_html_links_and_tables(converted, doc.rel_path, base, raw_docs)
        doc.body_html = rewritten
        doc.local_links = linked_rels
        for rel in doc.relations:
            tgt = str(rel.get("target") or "").lstrip("/")
            if tgt in raw_docs:
                raw_docs[tgt].backlinks.append(doc.rel_path)

    for rel_src, doc in raw_docs.items():
        for tgt in doc.local_links:
            if tgt in raw_docs and rel_src not in raw_docs[tgt].backlinks:
                raw_docs[tgt].backlinks.append(rel_src)

    # Sort backlinks deterministically by section priority then title
    section_rank = {s["slug"]: idx for idx, s in enumerate(SECTIONS)}
    for doc in raw_docs.values():
        doc.backlinks = sorted(
            set(doc.backlinks),
            key=lambda r: (section_rank.get(raw_docs[r].section, 99), raw_docs[r].title.lower()),
        )

    if out_dir.exists():
        shutil.rmtree(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "assets").mkdir(parents=True, exist_ok=True)
    (out_dir / "assets" / "almanac.css").write_text(build_css(), encoding="utf-8")
    (out_dir / "assets" / "almanac.js").write_text(build_js(base), encoding="utf-8")

    # Copy raw OKF bundle verbatim
    shutil.copytree(bundle_root, out_dir / "raw")

    docs_by_section: dict[str, list[DocRecord]] = {s["slug"]: [] for s in SECTIONS}
    for doc in raw_docs.values():
        docs_by_section[doc.section].append(doc)

    total_claims = sum(len(d.claims) for d in raw_docs.values())
    routes: list[str] = [f"{base}/"]

    # Write home page
    (out_dir / "index.html").write_text(
        render_home_page(docs_by_section, total_claims, stats, site_url, base, git_sha),
        encoding="utf-8",
    )

    # Write section pages and all concept pages
    search_index = []
    for sec in SECTIONS:
        sec_slug = sec["slug"]
        sec_docs = docs_by_section[sec_slug]
        sec_dir = out_dir / sec_slug
        sec_dir.mkdir(parents=True, exist_ok=True)
        (sec_dir / "index.html").write_text(
            render_section_page(sec, sec_docs, site_url, base),
            encoding="utf-8",
        )
        routes.append(f"{base}/{sec_slug}/")

        for doc in sec_docs:
            doc_dir = sec_dir / doc.slug
            doc_dir.mkdir(parents=True, exist_ok=True)
            (doc_dir / "index.html").write_text(
                render_doc_page(doc, raw_docs, site_url, base, git_sha),
                encoding="utf-8",
            )
            routes.append(doc.route)
            search_index.append({
                "t": doc.title,
                "k": doc.doc_type,
                "s": doc.section,
                "c": doc.category,
                "u": doc.route,
                "d": doc.description[:140],
            })

    (out_dir / "search-index.json").write_text(
        json.dumps(search_index, ensure_ascii=False, separators=(",", ":")),
        encoding="utf-8",
    )

    manifest = {
        "name": "steelthumb-almanac",
        "siteUrl": site_url.rstrip("/"),
        "basePath": base or "/",
        "gitSha": git_sha,
        "ontologyVersion": "0.2",
        "counts": {
            "totalConcepts": len(raw_docs),
            "totalClaims": total_claims,
            "bySection": {k: len(v) for k, v in docs_by_section.items()},
            "registry": stats,
        },
        "endpoints": {
            "home": f"{base}/",
            "crops": f"{base}/crops/",
            "rawIndex": f"{base}/raw/index.md",
            "llmsTxt": f"{base}/llms.txt",
            "searchIndex": f"{base}/search-index.json",
        },
    }
    (out_dir / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
    (out_dir / "routes.json").write_text(json.dumps(routes, indent=2) + "\n", encoding="utf-8")

    llms_lines = [
        "# SteelThumb Almanac",
        "",
        f"> Open Knowledge Format (OKF) v0.2 growing knowledge bundle hosted at {site_url.rstrip('/')}{base}/",
        "",
        f"- Revision: {git_sha}",
        f"- Concepts indexed: {len(raw_docs)} ({len(docs_by_section['crops'])} crop hubs, {len(docs_by_section['procedures'])} procedures, {len(docs_by_section['cultivars'])} cultivars, {len(docs_by_section['systems'])} growing systems, {len(docs_by_section['guides'])} guides, {len(docs_by_section['methods'])} methods, {len(docs_by_section['sources'])} source catalogs)",
        f"- Source-linked claims: {total_claims}",
        "- License: Original Almanac prose/concepts are MIT; adapted basil files retain CC-BY-SA-4.0 (see raw/sources/licenses/CC-BY-SA-4.0.txt).",
        "- Status: All crop collections are `status: draft` (`global_coverage: unassessed`); no real field outcomes are fabricated.",
        "",
        "## Agent Entrypoints",
        "",
        f"- Raw OKF Bundle Index: {site_url.rstrip('/')}{base}/raw/index.md",
        f"- Web Concept Search Index JSON: {site_url.rstrip('/')}{base}/search-index.json",
        f"- Build Manifest JSON: {site_url.rstrip('/')}{base}/manifest.json",
        "- Install Skill CLI: `npx skills add closedLoop/steelthumb-almanac --skill steelthumb-almanac`",
        "- Install Codex Plugin: `codex plugin marketplace add closedLoop/steelthumb-almanac && codex plugin add steelthumb-almanac@steelthumb`",
        "",
        "## Section Directories",
        "",
    ]
    for sec in SECTIONS:
        llms_lines.append(f"- [{sec['title']}]({site_url.rstrip('/')}{base}/{sec['slug']}/): {sec['description']}")
    (out_dir / "llms.txt").write_text("\n".join(llms_lines) + "\n", encoding="utf-8")

    return {"concepts": len(raw_docs), "claims": total_claims, "htmlPages": len(routes)}


def main() -> None:
    repo_root = Path(__file__).resolve().parents[1]
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--bundle-root", type=Path, default=repo_root / "skills/steelthumb-almanac/references")
    parser.add_argument("--targets-csv", type=Path, default=repo_root / "docs/research/global-food/targets.csv")
    parser.add_argument("--out", type=Path, default=repo_root / "dist/almanac")
    parser.add_argument("--site-url", default="https://steelthumb.com")
    parser.add_argument("--base-path", default="/almanac")
    parser.add_argument("--git-sha", default=None)
    args = parser.parse_args()

    sha = detect_git_sha(args.bundle_root, args.git_sha)
    summary = build_site(
        bundle_root=args.bundle_root.resolve(),
        targets_csv=args.targets_csv.resolve() if args.targets_csv else None,
        out_dir=args.out.resolve(),
        site_url=args.site_url,
        base_path=args.base_path,
        git_sha=sha,
    )
    print(f"PASS: Built Almanac web bundle to {args.out.resolve()} ({summary['htmlPages']} HTML pages, {summary['concepts']} concepts, {summary['claims']} claims, rev {sha}).")


if __name__ == "__main__":
    main()
