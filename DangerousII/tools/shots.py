#!/usr/bin/env python3
"""The manuals' screenshots, in both languages: docs/shots.txt -> docs/img/<en|gr>/<name>.png.

  shots.py [name ...]           those only; all of them if none are named

Also docs/img/traps.png, the twelve traps and what they look like, numbered.
Run from DangerousII/, after make. The Spectrum version of the CPC's tool (zxrun.py, a 128K).
"""
import os
import re
import subprocess
import sys

from PIL import Image, ImageDraw, ImageFont

LANGS = {'en': [], 'gr': ['run 1 lang', 'run 5']}
OFF = ['calls_enabled', 'nephew_enabled', 'workers_enabled', 'tasha_enabled', 'siestas_enabled',
       'rolls_enabled', 'conga_enabled', 'curse_enabled', 'avalanche_enabled']
ON = {'calls': ('calls_enabled', 1), 'nephew': ('nephew_enabled', 1), 'workers': ('workers_enabled', 1),
      'tasha': ('tasha_enabled', 1), 'rolls': ('rolls_enabled', 1 + 16), 'conga': ('conga_enabled', 2),
      'skis': ('conga_enabled', 8), 'curse': ('curse_enabled', 4)}
BEGIN = ['run 1 fire', 'run 3', 'run 1 fire', 'until game_state 0 -', 'run 1']
# the order they come in in the manual; the first frame of each pair in hazards.png is the live one
TRAPS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11]


def script(head, body, lang):
    name, *where = head.split()
    out = [f'poke {v} 0' for v in OFF]
    if where:
        out += [f'pokew campaign_single+1 bld_{where[0]}', 'pokew boot_campaign campaign_single']
        out += [f'poke bld_{where[0]}+{n + 1} {v}' for n, v in enumerate(where[1:])]
    out += ['run 5'] + LANGS[lang]
    for line in body:
        if line.startswith('on '):
            out.append('poke {} {}'.format(*ON[line[3:].strip()]))
        elif line == 'begin':
            out += BEGIN
        else:
            out.append(line)
    return name, out + [f'shot {name}']


def traps():
    c = Image.open('assets/gfx/hazards.png').convert('RGB')
    font = ImageFont.truetype('DejaVuSans-Bold.ttf', 22)
    im = Image.new('RGB', (6 * 106 + 4, 2 * 100), 'black')
    d = ImageDraw.Draw(im)
    for n, t in enumerate(TRAPS):
        x, y = n % 6 * 106 + 10, n // 6 * 100 + 18
        d.text((x, y - 10), str(n + 1), fill='white', font=font)
        im.paste(c.crop((t * 16, 0, t * 16 + 8, 8)).resize((64, 64), Image.NEAREST), (x + 30, y))
    im.save('docs/img/traps.png')


def main(only):
    text = re.sub(r'\s*;.*', '', open('docs/shots.txt').read())
    os.makedirs('build', exist_ok=True)
    os.makedirs('docs/img', exist_ok=True)
    for part in re.split(r'^= ', text, flags=re.M)[1:]:
        head, *body = [l.strip() for l in part.splitlines() if l.strip()]
        if only and head.split()[0] not in only:
            continue
        for lang in LANGS:
            name, lines = script(head, body, lang)
            path = f'build/shot_{name}.txt'
            open(path, 'w').write('\n'.join(lines) + '\n')
            r = subprocess.run([sys.executable, '../tools/zxrun.py', 'build/rd.bin', '--sym', 'build/rd.sym',
                                '--model', '128', '--script', path, '--out', f'docs/img/{lang}'], capture_output=True, text=True)
            os.remove(path)
            if r.returncode:
                print(f'{name} ({lang}): FAILED\n{r.stdout[-400:]}{r.stderr[-400:]}')
            else:
                print(f'{name} ({lang})')
    traps()


main(sys.argv[1:])
