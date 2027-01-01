#!/usr/bin/env python3
"""Inventory score notation in registry-linked reviews; never grade crop evidence."""
import argparse
import csv
import hashlib
import json
import re
from collections import Counter, defaultdict
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
WORK = Path('docs/research/global-food')
RUBRIC = Path('.agents/skills/build-crop-knowledge/references/RUBRIC.md')
ORDER = 'I/S/F/C/Q/T/D/G/O/N'
WEIGHTS = tuple(map(Decimal, ('10', '10', '15', '5', '10', '15', '10', '5', '10', '10')))
VALUE = r'(?:NR|-?\d+(?:\.\d+)?)'
VECTOR = re.compile(rf'(?<![\w.]){VALUE}(?:\s*/\s*{VALUE})+(?![\w.])', re.I)
TOTAL = re.compile(r'^\s*[`*]*\s*(?:=|→|->)\s*[`*]*\s*(-?\d+(?:\.\d+)?)')
SCALE = re.compile(r'\bscale\s*[:=]?\s*[`*]*(?:0\s*[-–]\s*5|0\s+to\s+5)\b', re.I)
MESSAGES = {
    'declared-0-5': 'Explicit 0–5 scale; reassess with the current dimensions and 0–4 anchors.',
    'outside-both-ranges': 'Tuple exceeds both raw 0–4 ratings and the current ordered weighted maxima; inspect scale/order.',
    'weighted-or-other': 'Above-four tuple fits weighted maxima; inspect dimension meanings and stated score basis before conversion.',
    'non-half-step': 'Raw-range value is not an integer or half-point; inspect its basis.',
    'arithmetic': 'Explicit total differs from the raw tuple under current weights; inspect the surrounding scope before correcting.',
    'no-tuple': 'No supported compact tuple parsed; inspect tables/narrative manually. This does not mean no review exists.',
}


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def visible_lines(text):
    """Keep source line numbers while excluding quoted and fenced examples."""
    fence = None
    for line_no, line in enumerate(text.splitlines(), 1):
        stripped = line.lstrip()
        marker = re.match(r'(`{3,}|~{3,})', stripped)
        if marker:
            token = marker.group(1)
            if fence is None:
                fence = token
            elif token[0] == fence[0] and len(token) >= len(fence):
                fence = None
            continue
        if not fence and not stripped.startswith('>'):
            yield line_no, line


def scan_text(text):
    """Return notation records, not a validity or completion judgment."""
    records, findings = [], []
    lines = list(visible_lines(text))
    visible = '\n'.join(line for _, line in lines)
    declared_order = ORDER.lower() in re.sub(r'\s+', '', visible).lower()
    for line_no, line in lines:
        if SCALE.search(line):
            findings.append({'line': line_no, 'kind': 'declared-0-5', 'excerpt': line.strip()})
        for match in VECTOR.finditer(line):
            tokens = [v.strip().upper() for v in match.group().split('/')]
            if len(tokens) != 10:
                continue
            values = [None if v == 'NR' else Decimal(v) for v in tokens]
            before, after = line[:match.start()], line[match.end():]
            # An exact weight vector adjacent to a weight declaration is not a rating.
            if tuple(values) == WEIGHTS and (
                re.search(r'\b(?:weights?|maxima)\s*[:=]?\s*[`*]*\s*$', before, re.I)
                or re.match(r'^[`*\s]*(?:weights?|maxima)\b', after, re.I)
            ):
                records.append({'line': line_no, 'notation': match.group(), 'kind': 'weight-declaration'})
                continue
            raw = all(v is None or 0 <= v <= 4 for v in values)
            kind = ('partial-raw' if None in values else 'raw-range') if raw else (
                'weighted-or-other' if all(v is None or 0 <= v <= w for v, w in zip(values, WEIGHTS))
                else 'outside-both-ranges')
            record = {'line': line_no, 'notation': match.group(), 'kind': kind}
            records.append(record)
            if not raw:
                findings.append({'line': line_no, 'kind': kind, 'excerpt': match.group()})
            elif any(v is not None and v * 2 != (v * 2).to_integral_value() for v in values):
                findings.append({'line': line_no, 'kind': 'non-half-step', 'excerpt': match.group()})
            # NR is never a zero; weighted points are never treated as raw ratings.
            total = TOTAL.match(after)
            if raw and None not in values and declared_order and total:
                expected = sum(w * v / 4 for w, v in zip(WEIGHTS, values))
                stated = Decimal(total.group(1))
                record.update(stated_total=str(stated), calculated_total=str(expected))
                if abs(stated - expected) > Decimal('0.01'):
                    findings.append({'line': line_no, 'kind': 'arithmetic',
                                     'excerpt': match.group() + ' = ' + str(stated),
                                     'calculated_total': str(expected)})
    if not any(r['kind'] != 'weight-declaration' for r in records):
        findings.append({'line': 1, 'kind': 'no-tuple', 'excerpt': ''})
    return records, findings


def inside_file(root, relative):
    p = Path(relative)
    resolved = (root / p).resolve()
    if p.is_absolute() or not resolved.is_relative_to(root.resolve()) or not resolved.is_file():
        raise ValueError(f'Invalid review path: {relative}')
    return resolved


def inventory(root=ROOT):
    registry = root / WORK / 'targets.csv'
    with registry.open() as f:
        reader = csv.DictReader(f)
        if not {'id', 'route_review'} <= set(reader.fieldnames or []):
            raise ValueError('Registry requires id and route_review')
        rows = list(reader)
    by_review, unlinked, seen = defaultdict(list), [], set()
    for row in rows:
        target = row['id']
        if not target or target in seen:
            raise ValueError(f'Empty or duplicate target ID: {target}')
        seen.add(target)
        if not row['route_review']:
            unlinked.append(target)
        else:
            inside_file(root, row['route_review'])
            by_review[row['route_review']].append(target)
    reviews = []
    for relative, targets in sorted(by_review.items()):
        p = inside_file(root, relative)
        records, findings = scan_text(p.read_text())
        reviews.append({'path': relative, 'sha256': digest(p), 'target_ids': sorted(targets),
                        'records': records, 'findings': findings})
    return {'version': 1, 'scope': 'Current registry-linked review files; notation only, not evidence quality or completion.',
            'registry_sha256': digest(registry), 'rubric_sha256': digest(root / RUBRIC),
            'target_count': len(rows), 'unlinked_target_ids': sorted(unlinked), 'reviews': reviews}


def render(data):
    reviews = data['reviews']
    queued = [r for r in reviews if r['findings']]
    counts = Counter(f['kind'] for r in reviews for f in r['findings'])
    covered = {t for r in queued for t in r['target_ids']}
    lines = ['# Registry-linked review notation queue', '',
             'Generated by `scripts/review_rubric_inventory.py`; see [scope and interpretation](review-rubric-inventory.md). '
             'This is a mechanical triage queue, not a list of failed crops or passing horticultural reviews.', '',
             f"Scanned {len(reviews)} unique review files linked by {data['target_count']} target rows. "
             f"{len(queued)} review files ({len(covered)} target rows) have notation findings or need manual parsing; "
             f"{len(data['unlinked_target_ids'])} target rows have no review link.", '',
             'Raw-range records only establish that numbers fit a scale. Weighted-point candidates may be legitimate notation. '
             'Historical sections can coexist with later corrections; inspect the cited line and scope. '
             'Dimension meanings, source fidelity, arithmetic in Markdown score tables, task completion and all unlinked reviews remain unassessed.', '',
             '| Finding kind | Occurrences | Next action |', '| --- | ---: | --- |']
    for kind, count in sorted(counts.items()):
        lines.append(f'| `{kind}` | {count} | {MESSAGES[kind]} |')
    lines += ['', '## Review queue', '', '| Linked targets | Review | Line findings |', '| --- | --- | --- |']
    for r in queued:
        link = Path(r['path']).relative_to(WORK).as_posix() if Path(r['path']).is_relative_to(WORK) else '../../../' + r['path']
        items = '; '.join(f"L{f['line']}: {f['kind']}" for f in r['findings'])
        lines.append(f"| {', '.join(r['target_ids'])} | [{Path(r['path']).stem}]({link}) | {items} |")
    lines += ['', '## Review-link gaps', '', ', '.join(data['unlinked_target_ids']) or 'None.', '',
              'The [JSON inventory](review-rubric-inventory.json) includes every scanned review, target joins, exact matched notation, '
              'line numbers and SHA-256 snapshots. A superseded review drops out when the registry points to its replacement; '
              'the scanner does not rewrite historical files, ratings or crop status.', '']
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write', action='store_true', help='Regenerate JSON inventory and Markdown queue')
    args = parser.parse_args()
    data = inventory(ROOT)
    outputs = {ROOT / WORK / 'review-rubric-inventory.json': json.dumps(data, ensure_ascii=False, indent=2) + '\n',
               ROOT / WORK / 'review-rubric-queue.md': render(data)}
    if args.write:
        for path, content in outputs.items():
            path.write_text(content)
    else:
        for path, content in outputs.items():
            if not path.is_file() or path.read_text() != content:
                raise SystemExit(f'STALE: {path.relative_to(ROOT)}; run with --write after inspecting changes.')
    queued = sum(bool(r['findings']) for r in data['reviews'])
    print(f"CURRENT: {len(data['reviews'])} review files; {queued} queued for notation inspection. Not a rubric pass or evidence review.")


if __name__ == '__main__':
    main()
