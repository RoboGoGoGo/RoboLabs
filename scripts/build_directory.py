#!/usr/bin/env python3
"""Validate the local dataset and render its Markdown directory; no network calls."""

import argparse
from collections import Counter
from datetime import date
import json
from pathlib import Path
import re
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def valid_date(value):
    require(isinstance(value, str), 'date must be a string')
    require(date.fromisoformat(value).isoformat() == value, f'invalid date: {value}')


def valid_url(value):
    require(isinstance(value, str), 'URL must be a string')
    parsed = urlsplit(value)
    require(parsed.scheme == 'https' and bool(parsed.hostname), f'invalid HTTPS URL: {value}')
    require(not re.search(r'\s|[<>|]', value) and not parsed.username and not parsed.password,
            f'unsafe URL: {value}')


def validate(data):
    require(data['schema_version'] == 1, 'unsupported schema version')
    valid_date(data['reviewed_on'])
    require(nonempty(data['scope']), 'missing scope')
    for mapping in ('categories', 'tags'):
        require(isinstance(data[mapping], dict) and data[mapping], f'missing {mapping}')
        for key, label in data[mapping].items():
            require(re.fullmatch(r'[a-z][a-z0-9_-]*', key), f'invalid {mapping} key: {key}')
            require(nonempty(label), f'missing label: {key}')
    require(isinstance(data['organizations'], list) and data['organizations'], 'empty directory')
    seen = set()
    for entry in data['organizations']:
        ident = entry['id']
        require(isinstance(ident, str) and re.fullmatch(r'[a-z][a-z0-9-]*', ident), f'invalid id: {ident}')
        require(ident not in seen, f'duplicate id: {ident}')
        seen.add(ident)
        for field in ('name', 'focus', 'mission_relevance'):
            require(nonempty(entry[field]), f'{ident}: missing {field}')
        require(entry['category'] in data['categories'], f'{ident}: unknown category')
        require(entry['parent'] is None or nonempty(entry['parent']), f'{ident}: invalid parent')
        valid_url(entry['homepage'])
        require(isinstance(entry['tags'], list) and entry['tags'], f'{ident}: missing tags')
        require(len(set(entry['tags'])) == len(entry['tags']), f'{ident}: repeated tag')
        require(all(tag in data['tags'] for tag in entry['tags']), f'{ident}: unknown tag')
        require(isinstance(entry['sources'], list) and entry['sources'], f'{ident}: missing sources')
        for source in entry['sources']:
            valid_url(source['url'])
            valid_date(source['reviewed_on'])
            require(source['reviewed_on'] <= data['reviewed_on'], f'{ident}: source newer than review')
            require(nonempty(source['title']), f'{ident}: missing source title')
            require(source['inspection'] in ('official-overview', 'official-excerpt'),
                    f'{ident}: unknown inspection depth')
            if 'note' in source:
                require(nonempty(source['note']), f'{ident}: empty source note')


def cell(value):
    return value.replace('\r', ' ').replace('\n', ' ').replace('|', '&#124;').replace('<', '&lt;').replace('>', '&gt;')


def render(data):
    entries = data['organizations']
    counts = Counter(entry['category'] for entry in entries)
    lines = ['# Robot research labs and startups', '',
             '<!-- Generated from data/organizations.json by scripts/build_directory.py. -->', '',
             f"**{len(entries)} entries · reviewed {data['reviewed_on']}**", '',
             'Selective global directory. [Scope, evidence limits and maintenance](README.md).', '',
             'Focus summarizes official sources. The final column is our interpretation of relevance to',
             'robot RSI and general intelligence. It does not certify capability, openness or reproduction.', '',
             '| Category | Entries |', '|---|---:|']
    for key, label in data['categories'].items():
        lines.append(f'| {label} | {counts[key]} |')
    lines += ['', '**Source depth:** overview = screened official overview; excerpt = limited official',
              'excerpts/passages. Entry-specific limitations and review dates are in',
              '[the structured data](data/organizations.json). Ordering is alphabetical within categories.', '']
    for key, label in data['categories'].items():
        lines += [f'## {label}', '',
                  '| Organization · official site | Parent / institution | Focus · primary source | Why follow for our mission (interpretation) |',
                  '|---|---|---|---|']
        for entry in sorted((e for e in entries if e['category'] == key), key=lambda e: e['name'].casefold()):
            sources = []
            for source in entry['sources']:
                depth = source['inspection'].removeprefix('official-')
                sources.append(f"[{depth}](<{source['url']}>)")
            lines.append(f"| [{cell(entry['name'])}](<{entry['homepage']}>) | "
                         f"{cell(entry['parent'] or 'Company')} | {cell(entry['focus'])} "
                         f"({' · '.join(sources)}) | {cell(entry['mission_relevance'])} |")
        lines.append('')
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check', action='store_true', help='validate without writing; fail if Markdown differs')
    args = parser.parse_args()
    try:
        data = json.loads((ROOT / 'data/organizations.json').read_text(encoding='utf-8'))
        validate(data)
        expected = render(data)
        output = ROOT / 'DIRECTORY.md'
        if args.check:
            require(output.exists() and output.read_text(encoding='utf-8') == expected,
                    'DIRECTORY.md is stale; run python3 scripts/build_directory.py')
        else:
            output.write_text(expected, encoding='utf-8')
    except (ValueError, KeyError, TypeError) as exc:
        parser.exit(1, f'Directory validation failed: {exc}\n')
    counts = Counter(entry['category'] for entry in data['organizations'])
    print(f"Validated {len(data['organizations'])} entries: " + ', '.join(f'{key}={value}' for key, value in counts.items()))


if __name__ == '__main__':
    main()
