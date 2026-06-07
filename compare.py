from collections import defaultdict
from itertools import chain
from rich import box
from rich.console import Console
from rich.table import Table
from iso639 import Lang
import re
import argparse
import json

from parse_qmk import parse_qmk, generate_layout_pattern
from parse_zmk import parse_zmk

parser = argparse.ArgumentParser(description='Compares Layouts')
parser.add_argument('-l', '--layout', type=str, choices=['iso', 'ergo'], help='Show Layouts')
parser.add_argument('-m', '--markdown', action='store_true', help='Render table in markdown')
parser.add_argument('-j', '--json', action='store_true', help='Render table in json')
args = parser.parse_args()

qmk_results = parse_qmk()
zmk_results = parse_zmk()
layouts = {}
subgroups = []

LAYOUT_ERGO = """
` 1 2 3 4 5    6 7 8 9 0 -
  q w e r t    y u i o p [
  a s d f g    h j k l ; '
  z x c v b    n m , . /
    @ \\            ] =
""".strip() # The @ is non-us backslash
LAYOUT_ERGO_PATTERN = generate_layout_pattern(LAYOUT_ERGO)

LAYOUT_ISO = """
` 1 2 3 4 5 6 7 8 9 0 - =
q w e r t y u i o p [ ]
a s d f g h j k l ; ' \\
@ z x c v b n m , . /
""".strip() # The @ is non-us backslash
LAYOUT_ISO_PATTERN = generate_layout_pattern(LAYOUT_ISO)

HARDCODED_LANGUAGES = {
    'dvorak': 'English (Dvorak)',
    'us_international': 'English (International)',
    'fr_canadian_french': 'Canadian French',
}
def get_language(l):
    l = l[4:]
    if l in HARDCODED_LANGUAGES:
        return HARDCODED_LANGUAGES[l]
    return Lang(l.split('_')[0]).name

print()
groups = defaultdict(list)
for n, q in chain(qmk_results.items(), zmk_results.items()):
    key = ''.join(sorted(q.keys()))
    layouts[n] = ','.join(q[k] for k in key).replace('KC_NONUS_HASH', 'KC_BACKSLASH') # They seem to be used equivalently?
    groups[key].append(n)

for g, names in groups.items():
    qmks = [n for n in names if n in qmk_results]
    zmks = [n for n in names if n in zmk_results]
    if len(qmks) and len(zmks):
        print(f'GROUP {g}')
        # print('QMK: ' + ', '.join(qmks))
        # print('ZMK: ' + ', '.join(zmks))
        # print()
        group_layouts = defaultdict(list)
        for n in names:
            group_layouts[layouts[n]].append(n)
        for g, names in group_layouts.items():
            qmks = [n for n in names if n in qmk_results]
            zmks = [n for n in names if n in zmk_results]
            if len(qmks) and len(zmks):
                if len(qmks) and len(zmks):
                    print(f'    SUBGROUP')
                    print('      QMK: ' + ', '.join(qmks))
                    print('      ZMK: ' + ', '.join(zmks))
                    languages = set(get_language(l) for l in zmks) # ZMK is more comprehensive than QMK
                    subgroups.append((sorted(languages), qmks, zmks))
        for g, names in group_layouts.items():
            qmks = [n for n in names if n in qmk_results]
            zmks = [n for n in names if n in zmk_results]
            if not(len(qmks) and len(zmks)):
                if len(qmks):
                    print('    Only in QMK: ' + ', '.join(qmks)) # + ' ' + g)
                if len(zmks):
                    print('    Only in ZMK: ' + ', '.join(zmks)) # + ' ' + g)
        print()

for g, names in groups.items():
    qmks = [n for n in names if n in qmk_results]
    zmks = [n for n in names if n in zmk_results]
    if not(len(qmks) and len(zmks)):
        if len(qmks):
            print('Only in QMK: ' + ', '.join(qmks) + ' ' + g)
        if len(zmks):
            languages = set(get_language(l) for l in zmks) # ZMK is more comprehensive than QMK
            print('Only in ZMK: ' + ', '.join(zmks) + ' ' + ' '.join(languages)) # + ' ' + g)

table = Table(title="Nice Output",
              show_lines=not args.markdown,
              box=box.MARKDOWN if args.markdown else box.SQUARE)
table.add_column('Languages')
table.add_column('QMK keymaps')
table.add_column('ZMK keymaps')
if args.layout:
    table.add_column('Layout')
subgroups.sort(key=lambda s: '@' + ', '.join(s[0]) if 'English' in s[0] else ', '.join(s[0]))

rows = []
for s in subgroups:
    lang = ', '.join(s[0])
    if 'English (International)' in lang:
        lang = 'English (QWERTY)\n\nalso: ' + lang
    if args.layout:
        if args.layout == 'iso':
            layout = LAYOUT_ISO_PATTERN[:]
        elif args.layout == 'ergo':
            layout = LAYOUT_ERGO_PATTERN[:]
        for c, qmk in qmk_results[s[1][0]].items():
            if qmk == 'KC_NONUS_HASH':
                qmk = 'KC_BACKSLASH'
            if qmk in layout:
                layout[layout.index(qmk)] = c
        if 'KC_NONUS_BACKSLASH' in layout:
            layout[layout.index('KC_NONUS_BACKSLASH')] = ' ' # Hack. See the other comment.
        rows.append({ 'languages': s[0], 'qmk': s[1], 'zmk': s[2], 'layout': ''.join(layout) })
        table.add_row(lang, ', '.join(s[1]), ', '.join(s[2]), ''.join(layout))
    else:
        rows.append({ 'languages': s[0], 'qmk': s[1], 'zmk': s[2] })
        table.add_row(lang, ', '.join(s[1]), ', '.join(s[2]))

if args.json:
    print('[')
    for row in rows:
        print('  {')
        for k, v in row.items():
            if k == 'layout':
                print('    layout: `\n' + v.replace('\\', '\\\\').replace('`', '\\`') + '\n`,')
            else:
                print(f'    {k}: {json.dumps(v)},')
        print('  },')
    print(']')
else:
    console = Console()
    console.print(table)
