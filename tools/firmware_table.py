#!/usr/bin/env python3
"""Rebuild the firmware table in README.md from firmwares.json.

Each item names its pull requests as {number}. An item moves from
"In review" to "Landed" once every one of them is merged. An item with a
pull request that was closed without merging is left out and reported.
Nothing is written unless every pull request could be read.
"""
import json
import os
import re
import sys
import urllib.request

START = '<!-- FIRMWARES:START -->'
END = '<!-- FIRMWARES:END -->'
WORDS = ('zero one two three four five six seven eight nine ten eleven twelve '
         'thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty').split()


def word(n):
    return WORDS[n] if n < len(WORDS) else str(n)


def fetch_state(repo, number):
    """'merged', 'open' or 'closed' for one pull request."""
    request = urllib.request.Request(
        f'https://api.github.com/repos/{repo}/pulls/{number}',
        headers={'Accept': 'application/vnd.github+json', 'User-Agent': 'firmware-table'})
    token = os.environ.get('GITHUB_TOKEN')
    if token:
        request.add_header('Authorization', f'Bearer {token}')
    with urllib.request.urlopen(request, timeout=30) as reply:
        pull = json.load(reply)
    if pull.get('merged_at'):
        return 'merged'
    return 'open' if pull.get('state') == 'open' else 'closed'


def build(firmwares, state_of):
    """The generated block and a list of warnings."""
    rows, warnings = [], []
    for firmware in firmwares:
        repo = firmware['repo']
        landed, review = [], []
        for item in firmware['items']:
            numbers = [int(n) for n in re.findall(r'\{(\d+)\}', item['text'])]
            text = re.sub(r'\{(\d+)\}',
                          lambda m: f'[#{m.group(1)}](https://github.com/{repo}/pull/{m.group(1)})',
                          item['text'])
            if item.get('landed'):
                landed.append(text)
                continue
            if not numbers:
                raise ValueError(f'{firmware["name"]}: "{item["text"]}" names no pull request')
            states = [state_of(repo, n) for n in numbers]
            if 'closed' in states:
                warnings.append(f'{firmware["name"]}: "{item["text"]}" was closed without merging; left out')
            elif all(s == 'merged' for s in states):
                landed.append(text)
            else:
                review.append(text)
        if landed or review:
            rows.append((firmware, landed, review))
    rows.sort(key=lambda row: not row[1])  # stable: firmwares with merged work first
    merged = sum(1 for row in rows if row[1])
    waiting = len(rows) - merged
    if waiting == 0:
        summary = f'All {word(merged)} have my work merged.'
    else:
        verb = 'is' if waiting == 1 else 'are'
        summary = f'{word(merged).capitalize()} have my work merged; {word(waiting)} {verb} in review.'
    lines = [
        f'## One board, {word(len(rows))} firmwares',
        '',
        'I brought the Waveshare ESP32-C5-Touch-LCD-3.5 up on each of these and carry the fixes '
        f'upstream. **{summary}**',
        '',
        '<details>',
        '<summary><b>The full list, with every pull request</b></summary>',
        '',
        '<br>',
        '',
        '| Firmware | Landed | In review |',
        '|---|---|---|',
    ]
    for firmware, landed, review in rows:
        sep = firmware.get('sep', ', ')
        cells = [f'[{firmware["name"]}](https://github.com/{firmware["repo"]})',
                 sep.join(landed), ', '.join(review)]
        lines.append('| ' + ' | '.join(cells) + ' |')
    lines += ['', '</details>']
    return '\n'.join(lines), warnings


def replace_block(readme, block):
    if readme.count(START) != 1 or readme.count(END) != 1:
        raise ValueError('README.md needs exactly one FIRMWARES:START and one FIRMWARES:END marker')
    head, rest = readme.split(START)
    _, tail = rest.split(END)
    return f'{head}{START}\n{block}\n{END}{tail}'


def main():
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    with open(os.path.join(root, 'firmwares.json'), encoding='utf-8') as f:
        firmwares = json.load(f)
    path = os.path.join(root, 'README.md')
    with open(path, encoding='utf-8') as f:
        readme = f.read()
    block, warnings = build(firmwares, fetch_state)
    for warning in warnings:
        print(f'::warning::{warning}')
    updated = replace_block(readme, block)
    if updated == readme:
        print('firmware table: no change')
        return
    with open(path, 'w', encoding='utf-8') as f:
        f.write(updated)
    print('firmware table: updated')


if __name__ == '__main__':
    try:
        main()
    except Exception as error:  # leave the README as it was
        print(f'::error::{error}')
        sys.exit(1)
