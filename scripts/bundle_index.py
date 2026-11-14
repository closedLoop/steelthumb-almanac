#!/usr/bin/env python3
"""Render or check complete type-grouped OKF navigation; never infer research quality."""
import argparse
from collections import Counter
from pathlib import Path
import sys
from urllib.parse import quote

import yaml

ROOT = Path(__file__).resolve().parents[1]
DEFAULT_BUNDLE = ROOT / 'skills/steelthumb-almanac/references'
SECTIONS = {
    'Crop': 'Crops',
    'Cultivar': 'Cultivars',
    'Procedure': 'Procedures',
    'GrowingSystem': 'Growing systems',
    'MeasurementMethod': 'Measurement methods',
    'Guide': 'Guides',
    'Source': 'Sources',
    'FoodProfile': 'Food profiles',
    'YieldEstimate': 'Yield estimates',
    'Problem': 'Problems',
    'Symptom': 'Symptoms',
    'Tool': 'Tools',
    'FieldReport': 'Field reports',
}


def inline(value):
    return ' '.join(str(value).split())


def label(value):
    return inline(value).replace('\\', '\\\\').replace('[', '\\[').replace(']', '\\]')


def render(bundle):
    index = bundle / 'index.md'
    current = index.read_text()
    if not current.startswith('---\n'):
        raise ValueError('Index requires existing frontmatter')
    _, frontmatter, _ = current.split('---', 2)
    metadata = yaml.safe_load(frontmatter)
    if not isinstance(metadata, dict) or not metadata.get('okf_version'):
        raise ValueError('Index has no OKF version')
    entries = []
    for path in sorted(bundle.rglob('*.md')):
        if path.name in {'index.md', 'log.md'}:
            continue
        source = path.read_text()
        if not source.startswith('---\n'):
            raise ValueError(f'Missing frontmatter: {path}')
        data = yaml.safe_load(source.split('---', 2)[1])
        if not isinstance(data, dict):
            raise ValueError(f'Invalid frontmatter: {path}')
        kind = data.get('type')
        if kind not in SECTIONS:
            raise ValueError(f'Add an explicit section for type {kind!r}: {path}')
        if not data.get('title'):
            raise ValueError(f'Missing title: {path}')
        relative = path.relative_to(bundle).as_posix()
        entries.append((kind, inline(data['title']), relative, inline(data.get('description', ''))))
    # Preserve all existing index metadata verbatim, including unknown fields.
    result = '---' + frontmatter + '---\n\n# SteelThumb Almanac\n\n'
    result += ('Reusable gardening references with direct source citations and explicit applicability. '
               'Choose a crop, follow its task routes, and check the stated growing-system limits. '
               'Source guidance and observed field outcomes remain distinct.\n\n'
               'This catalog lists every concept by its declared type. Inclusion does not establish '
               'research completeness, global suitability or field validation; read each page’s scope and status.\n\n')
    active = [(kind, heading) for kind, heading in SECTIONS.items() if any(e[0] == kind for e in entries)]
    result += ' · '.join(f'[{heading}](#{heading.lower().replace(" ", "-")})' for _, heading in active) + '\n\n'
    for kind, heading in active:
        result += f'## {heading}\n\n'
        for _, title, path, description in sorted((e for e in entries if e[0] == kind), key=lambda e: (e[1].casefold(), e[2])):
            result += f'- [{label(title)}]({quote(path, safe="/.-_")})'
            if description:
                result += ': ' + description
            result += '\n'
        result += '\n'
    return result.rstrip() + '\n', Counter(e[0] for e in entries)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--bundle', type=Path, default=DEFAULT_BUNDLE)
    parser.add_argument('--write', action='store_true', help='Replace index body; preserve its frontmatter')
    args = parser.parse_args()
    try:
        expected, counts = render(args.bundle)
        index = args.bundle / 'index.md'
        if args.write:
            index.write_text(expected)
        elif index.read_text() != expected:
            print('FAIL: index differs from complete type-grouped catalog; run scripts/bundle_index.py --write', file=sys.stderr)
            return 1
        print(f'PASS: {sum(counts.values())} concepts indexed across {len(counts)} types. Navigation only; no research-quality inference.')
        return 0
    except (ValueError, OSError, yaml.YAMLError) as error:
        print(f'FAIL: {error}', file=sys.stderr)
        return 1


if __name__ == '__main__':
    raise SystemExit(main())
