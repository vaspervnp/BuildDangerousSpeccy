#!/usr/bin/env python3
"""Asset converter for Relax Dangerous (ZX Spectrum): Build Dangerous's Spectrum one, with the
sequel's own tiles, traps, people, packing and building options (../../BuildDangerousCPC/
DangerousII/tools/cpcgfx.py).

  zxgfx.py tiles    IN.png OUT.bin ATTR.asm    8x8 tiles, 8 bytes each; their colours to ATTR.asm
                                               (tile_attr: one attribute per tile)
  zxgfx.py sprites  IN.png OUT.bin [--mirror]  16x16 frames, 36 bytes each: 16 lines x 2
                                               bytes (no mask: see frame_bytes), then the attributes of its four
                                               cells (top-left, top-right, bottom-left,
                                               bottom-right; 0: leave the cell's own);
                                               --mirror appends flipped copies of every frame
  zxgfx.py sprites8 IN.png OUT.bin             8x8 frames, 9 bytes each (8 lines, attribute)
  zxgfx.py font     IN.png OUT.bin             6x8 glyphs, 8 bytes each, left-aligned
  zxgfx.py portrait IN.png OUT.bin X Y W H     32x32 face (128 bytes, then its 16 attributes)
                                               + the WxH patch at X,Y where the second frame
                                               differs (the mouth), bitmap only
  zxgfx.py building IN.txt OUT.asm LABEL       building (rooms + exits) -> asm, room data
                                               included (see convert_building)
  zxgfx.py room     IN.txt OUT.asm LABEL       one standalone room -> asm (outdoor scene)
  zxgfx.py text     IN.txt OUT.asm FONT.png    "ID | English | Greek" lines -> string tables.
                                               After a line of --- they are STR2_*, the
                                               second page
  zxgfx.py tilemap  IN.txt OUT.asm LABEL       32-wide grid of room characters (title logo)

Colours are the Spectrum's 15 (tools/zxart.py writes them); a cell's ink is the colour most
of its drawn pixels have. Grey (128,128,128) in a tile is the building's own colour: its
attribute gets bit 7 (FLASH, never used otherwise), which video.asm's XLAT turns into that
colour. Sprites: transparent pixels are see-through; every opaque one, and a ring of one
pixel round the coloured ones, goes in the mask - a black outline that keeps them readable
over furniture.
"""
import collections
import os
import subprocess
import sys
import tempfile
import unicodedata
from PIL import Image

N, H = 0xD7, 0xFF
SPECCY = {}
for _i, _rgb in enumerate([(0, 0, 0), (0, 0, N), (N, 0, 0), (N, 0, N), (0, N, 0), (0, N, N),
                           (N, N, 0), (N, N, N)]):
    SPECCY[_rgb] = (_i, 0)
for _i, _rgb in enumerate([(0, 0, H), (H, 0, 0), (H, 0, H), (0, H, 0), (0, H, H), (H, H, 0),
                           (H, H, H)], 1):
    SPECCY[_rgb] = (_i, 1)
BUILDING_RGB = (0x80, 0x80, 0x80)
ATTR_BUILDING = 0x80

# Room text legend -> tile id; must match TILE_* in src/tiles.asm.
ROOM_LEGEND = {
    ' ': 0, '.': 1, '=': 2, '#': 3, '[': 4, ']': 5, 'w': 6, 'D': 7, 'd': 8, 'L': 9, 's': 10,
    'X': 15, 'x': 16, '*': 28, 'o': 29, 'r': 30,
    'h': 32, 'p': 33, 'b': 34, 'e': 35, '+': 36, 'k': 37, 'K': 38, 'C': 39,
    'g': 40, 'q': 41, 'v': 42,
    '/': 43, '\\': 44,                         # stairs rising right / left
    'u': 45, 'U': 46, 'n': 47, 'N': 48,         # water slides (escalators): up rising right / left, down ...
    'T': 49, 'Z': 50, 'I': 51,                  # title logo: bricks, barrier stripes, girder
    '$': 52, 'G': 53, 'A': 54,                  # suitcase, travel poster, loudspeaker
    'y': 55, 'z': 56, 'P': 57, 'c': 58,         # seats left/right, picture, clock,
    't': 59, 'F': 60, 'f': 61, 'm': 62,         # TV, vending machine top/bottom, bin
    'B': 63, 'E': 64, 'W': 65, 'V': 66,         # bookcase top/bottom, water cooler top/bottom
    'R': 67, 'M': 68, 'J': 69,                  # reception desk left/middle/right
    '>': 70, '<': 71,                           # baggage belts: floor that moves right / left
    'O': 74, '(': 75, ')': 76, '@': 77,         # ship: porthole, painted lifeboat (2), wheel
    '1': 78, '2': 79, '3': 80, '4': 81,         # the captain (top, bottom)
    '~': 82, ':': 83, '!': 84, '%': 85,         # water (surface: I), rail, curtain, dial
    '-': 86, '|': 87,                           # pipes
    '{': 88, '}': 89, '&': 90,                  # hotel: sunbed and towel (2), a dish of something
    '^': 91, ',': 92,                           # parasol (top/bottom)
    'i': 93, 'j': 94, 'a': 95,                  # tomb: hieroglyphs (2), "Inspected. T."
    'H': 96, 'l': 97, '5': 98, '6': 99,         # column (top/shaft), a mummy's case (top/bottom)
    '7': 100, '8': 101, '9': 102, '0': 103,     # torch, souvenirs (2), pot
    'Y': 104, 'Q': 105, 'S': 106, '_': 107,     # spikes, boulder (but for its top left: a hazard)
    '"': 108,                                   # ski resort: floor of ice
    'Λ': 109, 'Π': 110, 'θ': 111, 'φ': 112,     # pine (top/bottom), snowman (top/bottom)
    'ψ': 113, 'σ': 114,                         # skis on the wall, fireplace
    'Γ': 115, 'Δ': 116, 'Ξ': 117, 'Σ': 118,     # cable car (2x2)
    'λ': 119, 'μ': 120, 'Ω': 121,               # volcano: lava (too hot to stand on), lava below, cork
    'ω': 122, 'δ': 123,                         # garland, lava lamp
}

# Building palettes: the BRIGHT ink of the floors and walls (and the panels' bricks).
PALETTES = {'skyblue': 0x45, 'green': 0x44, 'mauve': 0x43, 'cyan': 0x47, 'paleblue': 0x41,
            'magenta': 0x43, 'sand': 0x46, 'red': 0x42}
ROOM_W, ROOM_H = 32, 23
HUD_ROWS = 1

# Hazard type names used in room files -> HZ_* in src/hazards.asm.
HAZARD_TYPES = ['electric', 'bite', 'drown', 'head', 'cut', 'impale', 'squash', 'fire', 'ice',
                'poison', 'suck', 'catapult', 'evidence', 'alibi', 'share',
                'spikes', 'boulder', 'blade', 'cork']

# Glyph order of assets/gfx/font.png (FONT_CHARS in tools/zxart.py). Capitals only.
FONT_CHARS = " ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789.,!?:;-'/ΓΔΘΛΞΠΣΦΨΩ"
# Greek capitals drawn with the Latin glyph of the same shape.
GREEK_AS_LATIN = dict(zip("ΑΒΕΖΗΙΚΜΝΟΡΤΥΧ", "ABEZHIKMNOPTYX"))
TEXT_MAX = 40


def load(path):
    return Image.open(path).convert('RGBA')


def colour_of(rgba, where):
    """None (transparent), 'k' (black), 'P' (the building's colour) or (ink, bright)."""
    r, g, b, a = rgba
    if a < 128:
        return None
    if (r, g, b) == (0, 0, 0):
        return 'k'
    if (r, g, b) == BUILDING_RGB:
        return 'P'
    if (r, g, b) not in SPECCY:
        raise SystemExit(f"{where}: colour {(r, g, b)} is not a Spectrum colour")
    return SPECCY[(r, g, b)]


def attr_of(colours, where, paper=None):
    """The attribute of a cell from its drawn pixels' colours (black paper): the commonest."""
    drawn = [c for c in colours if c not in (None, 'k')]
    if not drawn:
        return 0
    best = max(set(drawn), key=drawn.count)
    if best == 'P':
        return ATTR_BUILDING
    ink, bright = best
    return ink | (bright << 6)


def convert_tiles(src, dst, attr_dst):
    """Tiles: one or two colours a cell. With black in it, black is the paper and the other
    colour the ink; with two colours, the commoner is the paper."""
    im = load(src)
    w, h = im.size
    if h != 8 or w % 8:
        sys.exit(f"{src}: tiles sheet must be N*8 x 8, got {w}x{h}")
    out, attrs = bytearray(), []
    for t in range(w // 8):
        px = [[colour_of(im.getpixel((t * 8 + x, y)), f"{src} tile {t}") for x in range(8)]
              for y in range(8)]
        cols = [c if c is not None else 'k' for row in px for c in row]
        kinds = set(cols)
        if len(kinds) > 2:
            sys.exit(f"{src}: tile {t} has {len(kinds)} colours")
        if 'k' in kinds or len(kinds) == 1:
            ink = next((c for c in kinds if c != 'k'), 'k')
            paper = 'k'
        else:
            a, b = sorted(kinds, key=cols.count)
            ink, paper = a, b
        for row in px:
            v = 0
            for x, c in enumerate(row):
                if (c if c is not None else 'k') == ink and ink != 'k':
                    v |= 0x80 >> x
            out.append(v)
        if ink == 'P':
            at = ATTR_BUILDING
        elif ink == 'k':
            at = 0x47
        else:
            at = ink[0] | (ink[1] << 6)
            if paper != 'k':
                if paper == 'P':
                    sys.exit(f"{src}: tile {t}: the building's colour can only be an ink")
                at |= paper[0] << 3
                at |= paper[1] << 6
        attrs.append(at)
    open(dst, 'wb').write(out)
    lines = [f"; Generated by tools/zxgfx.py from {src}. Do not edit.",
             "; Per tile: its attribute (bit 7: the ink is the building's colour).",
             "tile_attr:"]
    for j in range(0, len(attrs), 16):
        lines.append("        db " + ','.join(f"#{a:02x}" for a in attrs[j:j + 16]))
    open(attr_dst, 'w').write('\n'.join(lines) + '\n')
    print(f"{dst}: {w // 8} tiles, {len(out)} bytes")


def frame_bytes(im, ox, mirror, size, where):
    """A sprite frame: its lines (1 for drawn, black and transparent alike 0), then its cells'
    attributes. The mask is not stored: video.asm draws a black ring round what is drawn,
    one pixel wide (inside the frame), so black ('k') pixels next to the drawing are black
    on the screen too; others show what is behind."""
    px = [[colour_of(im.getpixel((ox + (size - 1 - x if mirror else x), y)), where)
           for x in range(size)] for y in range(size)]
    out = bytearray()
    for y in range(size):
        for bx in range(size // 8):
            d = 0
            for n in range(8):
                if px[y][bx * 8 + n] not in (None, 'k'):
                    d |= 0x80 >> n
            out.append(d)
    for cy in range(size // 8):
        for cx in range(size // 8):
            out.append(attr_of([px[cy * 8 + y][cx * 8 + x] for y in range(8) for x in range(8)],
                               where))
    return out


def convert_sprites(src, dst, mirror):
    im = load(src)
    w, h = im.size
    if h != 16 or w % 16:
        sys.exit(f"{src}: sprite sheet must be N*16 x 16, got {w}x{h}")
    n = w // 16
    out = bytearray()
    for f in range(n):
        out += frame_bytes(im, f * 16, False, 16, f"{src} frame {f}")
    if mirror:
        for f in range(n):
            out += frame_bytes(im, f * 16, True, 16, f"{src} frame {f}")
    open(dst, 'wb').write(out)
    print(f"{dst}: {len(out) // 36} frames, {len(out)} bytes")


def convert_sprites8(src, dst):
    im = load(src)
    w, h = im.size
    if h != 8 or w % 8:
        sys.exit(f"{src}: sprite sheet must be N*8 x 8, got {w}x{h}")
    out = bytearray()
    for f in range(w // 8):
        out += frame_bytes(im, f * 8, False, 8, f"{src} frame {f}")
    open(dst, 'wb').write(out)
    print(f"{dst}: {w // 8} frames, {len(out)} bytes")


def convert_font(src, dst):
    im = load(src)
    w, h = im.size
    if h != 8 or w % 6:
        sys.exit(f"{src}: font sheet must be N*6 x 8, got {w}x{h}")
    out = bytearray()
    for g in range(w // 6):
        for y in range(8):
            v = 0
            for x in range(6):
                if colour_of(im.getpixel((g * 6 + x, y)), src) not in (None, 'k'):
                    v |= 0x80 >> x
            out.append(v)
    open(dst, 'wb').write(out)
    print(f"{dst}: {w // 6} glyphs, {len(out)} bytes")


def convert_portrait(src, dst, patch, size=32):
    """Phone portrait: two square frames side by side, the second differing only inside
    patch = (x, y, w, h) (x and w multiples of 8). Out: frame 0 (size/8 bytes a line, size
    lines), its attributes (size/8 x size/8), then just the patch of frame 1 (w/8 bytes a
    line, h lines) - the open mouth, drawn over frame 0 to animate it."""
    im = load(src)
    w, h = im.size
    if (w, h) != (2 * size, size):
        sys.exit(f"{src}: expected two {size}x{size} frames side by side, got {w}x{h}")
    px, py, pw, ph = patch
    if px % 8 or pw % 8:
        sys.exit(f"{src}: the patch must start and end on a byte (8 pixels)")
    for y in range(size):
        for x in range(size):
            inside = px <= x < px + pw and py <= y < py + ph
            if not inside and im.getpixel((x, y)) != im.getpixel((size + x, y)):
                sys.exit(f"{src}: frames differ at ({x},{y}), outside the patch {patch}")

    def rows(ox, x0, x1, y0, y1):
        out = bytearray()
        for y in range(y0, y1):
            for bx in range(x0 // 8, x1 // 8):
                v = 0
                for n in range(8):
                    if colour_of(im.getpixel((ox + bx * 8 + n, y)), src) not in (None, 'k'):
                        v |= 0x80 >> n
                out.append(v)
        return out
    attrs = bytearray()
    for cy in range(size // 8):
        for cx in range(size // 8):
            a = attr_of([colour_of(im.getpixel((cx * 8 + x, cy * 8 + y)), src)
                         for y in range(8) for x in range(8)], src)
            attrs.append(a or 0x47)
    out = rows(0, 0, size, 0, size) + attrs + rows(size, px, px + pw, py, py + ph)
    open(dst, 'wb').write(out)
    print(f"{dst}: {size}x{size} face + {pw}x{ph} mouth, {len(out)} bytes")


def convert_tilemap(src, dst, label):
    """A 32-wide grid of room characters (any number of rows, ';' comments) -> packed
    tiles, for the top rows of the screen."""
    rows = [l.rstrip('\n') for l in open(src, encoding='utf-8') if not l.startswith(';')]
    while rows and rows[-1] == '':
        rows.pop()
    cells = []
    for y, row in enumerate(rows):
        if len(row) != ROOM_W:
            sys.exit(f"{src}:{y + 1}: expected {ROOM_W} columns, got {len(row)}")
        for x, ch in enumerate(row):
            if ch not in ROOM_LEGEND:
                sys.exit(f"{src}:{y + 1}:{x + 1}: unknown tile char {ch!r}")
            cells.append(ROOM_LEGEND[ch])
    lines = [f"; Generated by tools/zxgfx.py from {src}. Do not edit.", f"{label.upper()}_ROWS equ {len(rows)}",
             f"{label}:"] + packed_cells(cells)
    open(dst, 'w').write('\n'.join(lines) + '\n')
    print(f"{dst}: {len(rows)} rows")


def packed_cells(cells):
    """Room tiles, row by row, packed (ZX0, by rasm), as asm."""
    assert max(cells) < 128, "tile ids must stay below 128 (bit 7 marks hazards in the map)"
    with tempfile.TemporaryDirectory() as d:
        with open(f"{d}/cells", 'wb') as f:
            f.write(bytes(cells))
        with open(f"{d}/pack.asm", 'w') as f:
            f.write(f'        org 0\n        inczx0 "{d}/cells"\n')
        subprocess.run([os.environ.get('RASM', 'rasm'), f"{d}/pack.asm", '-ob', f"{d}/packed"],
                       check=True, stdout=subprocess.DEVNULL)
        return db_lines(open(f"{d}/packed", 'rb').read())


def db_lines(data):
    return ["        db " + ','.join(map(str, data[i:i + 40])) for i in range(0, len(data), 40)]


def room_lines(data, cells):
    """A room's data: the length of what comes before the tiles, that (see load_room), and the
    tiles, packed."""
    return [f"        db {len(data)}"] + db_lines(data) + packed_cells(cells)


def load_room(src):
    """Room text -> (grid of chars, tiles row by row, the rest of its data): the hazard count and (x, row, type, state) per hazard, then the owner's nephew: 0, or 1 and
    (x, top row, xmin, xmax) - he paces xmin..xmax on one floor - then, the same way, one of
    the fun team, who throws things along his floor, and Tasha, for when she is in.

      hazard <type> <x> <row>          (row within the room, 0-22)
      nephew <xmin> <xmax> <feet row>  (the row his feet are on, e.g. 20 on the ground floor)
      worker <xmin> <xmax> <feet row>
      owner <xmin> <xmax> <feet row>   (instead of a worker: re-arms traps he passes)
      tasha <xmin> <xmax> <feet row>   (without one she never comes into the room)"""
    lines = open(src, encoding='utf-8').read().split('\n')
    lines = [l for l in lines if not l.startswith(';')]
    hazard_lines = [l for l in lines if l.startswith('hazard ')]
    nephew_lines = [l for l in lines if l.startswith('nephew ')]
    worker_lines = [l for l in lines if l.startswith(('worker ', 'owner '))]
    tasha_lines = [l for l in lines if l.startswith('tasha ')]
    lines = [l for l in lines if not l.startswith(('hazard ', 'nephew ', 'worker ', 'owner ', 'tasha '))]
    while lines and lines[-1] == '':
        lines.pop()
    if len(lines) != ROOM_H:
        sys.exit(f"{src}: expected {ROOM_H} rows, got {len(lines)}")
    cells = []
    for y, line in enumerate(lines):
        if len(line) != ROOM_W:
            sys.exit(f"{src}:{y + 1}: expected {ROOM_W} columns, got {len(line)}")
        for x, ch in enumerate(line):
            if ch not in ROOM_LEGEND:
                sys.exit(f"{src}:{y + 1}:{x + 1}: unknown tile char {ch!r}")
            cells.append(ROOM_LEGEND[ch])
    out = bytearray()

    # hazard <type> <x> <row>   (row counted within the room, 0-22)
    out.append(len(hazard_lines))
    seen = set()
    for l in hazard_lines:
        parts = l.split()
        if len(parts) != 4 or parts[1] not in HAZARD_TYPES:
            sys.exit(f"{src}: bad hazard line {l!r} (types: {', '.join(HAZARD_TYPES)})")
        x, y = int(parts[2]), int(parts[3])
        if not (0 <= x < ROOM_W and 0 <= y < ROOM_H) or (x, y) in seen:
            sys.exit(f"{src}: hazard position out of range or duplicated: {l!r}")
        seen.add((x, y))
        out += bytes((x, y + HUD_ROWS, HAZARD_TYPES.index(parts[1]), 0))

    if len(nephew_lines) > 1 or len(worker_lines) > 1 or len(tasha_lines) > 1:
        sys.exit(f"{src}: one nephew, one worker or owner, and one Tasha, per room")
    if not nephew_lines:
        out.append(0)
    else:
        out += pacer(src, lines, nephew_lines[0], 'nephew', SOLID_CHARS + '/\\uUnN')
    if not worker_lines:
        out.append(0)
    else:
        who = worker_lines[0].split()[0]
        out += pacer(src, lines, worker_lines[0], who, SOLID_CHARS, 2 if who == 'owner' else 1)
    if not tasha_lines:
        out.append(0)
    else:
        out += pacer(src, lines, tasha_lines[0], 'tasha', SOLID_CHARS + '/\\')
    return lines, cells, out


def pacer(src, lines, line, who, floor, kind=1):
    """<who> <xmin> <xmax> <feet row> -> kind (1; the owner 2), x (from xmin), top row, xmin, xmax: someone
    who paces xmin..xmax on one floor (xmin = xmax: stands still). `floor`: what may be under
    his feet."""
    try:
        xmin, xmax, feet = (int(v) for v in line.split()[1:])
    except ValueError:
        sys.exit(f"{src}: bad {who} line {line!r} ({who} <xmin> <xmax> <feet row>)")
    if not (0 <= xmin <= xmax <= ROOM_W - 2 and 1 <= feet < ROOM_H - 1):
        sys.exit(f"{src}: {who} out of range: {line!r}")
    for x in range(xmin, xmax + 2):
        if lines[feet + 1][x] not in floor or lines[feet + 1][x] in LAVA_CHARS:
            sys.exit(f"{src}: {who}: no floor under column {x}")
        if lines[feet][x] in SOLID_CHARS or lines[feet - 1][x] in SOLID_CHARS:
            sys.exit(f"{src}: {who}: column {x} is blocked")
    return bytes((kind, xmin, feet - 1 + HUD_ROWS, xmin, xmax))


SOLID_CHARS = '=#<>"λμΩ'
LAVA_CHARS = 'λμ'
LADDER_CHARS = '[]'
STAIR_DX = {'/': 1, '\\': -1}                 # stairs that can cross into the room above
DIRS = ['left', 'right', 'up', 'down']
OPPOSITE = {'left': 'right', 'right': 'left', 'up': 'down', 'down': 'up'}
NO_EXIT = 255
BUILDING_FLAGS = {'rolls': 1, 'conga': 2, 'curse': 4, 'skis': 8, 'volcano': 16}       # BF_* in src/building.asm


def parse_building(src):
    """Read and validate a building file. Returns a dict: rooms (names, in index order),
    links {room: {dir: room}}, start (room, x, screen row), clock, misses_ok, sign, intro,
    palette, loaded {room: load_room's}.

      room <name> [left=<room>] [right=<room>] [up=<room>] [down=<room>]
      start <room> <x> <screen row>
      clock <seconds>        time before the ribbon is cut (default 300, max 999)
      misses_ok <n>          Misses still graded "good" (default 2)
      sign <STRING_ID>       name lit up on the facade in the outdoor scene
      intro <STRING_ID> x4   what is said outside: by Don Mustachio (two lines), Tasha, and
                             whoever the last line says
      outdoor <room>         the outdoor scene (default: outdoor)
      rolls                  a ship: it rolls (src/roll.asm)
      conga                  there's a conga line about (src/conga.asm)
      curse                  a tomb, and cursed (src/curse.asm)
      skis                   Mrs Eternia on skis (src/conga.asm), and avalanches (src/roll.asm)
      volcano                the last stop: the cork is the way out (src/finale.asm), and it quakes
      palette <name>         wall colour (pen 2): skyblue (default), green, mauve, cyan, paleblue,
                             magenta, sand, red
      caption <type> <STRING_ID>   this building's own caption for that trap
      music <tune>           from assets/music.txt (default: airport)
      calls <n>              Lakis phones n times (1-3, default 2), at random times: the
                             first 20-51 s into the inspection, then every 30-61 s

    Rooms are assets/rooms/<name>.txt, indexed in the order listed."""
    rooms, links, start = [], {}, None
    clock, misses_ok, sign, intro, palette = 300, 2, None, None, 'skyblue'
    calls, outdoor, flags, music = 2, 'outdoor', 0, 'airport'
    captions = []
    for n, line in enumerate(open(src, encoding='utf-8'), 1):
        parts = line.split(';', 1)[0].split()
        if not parts:
            continue
        if parts[0] == 'room':
            name = parts[1]
            rooms.append(name)
            links[name] = {}
            for kv in parts[2:]:
                k, _, v = kv.partition('=')
                if k not in DIRS or not v:
                    sys.exit(f"{src}:{n}: bad exit {kv!r}")
                links[name][k] = v
        elif parts[0] == 'start' and len(parts) == 4:
            start = (parts[1], int(parts[2]), int(parts[3]))
        elif parts[0] == 'clock' and len(parts) == 2 and 8 <= int(parts[1]) <= 999:
            clock = int(parts[1])
        elif parts[0] == 'misses_ok' and len(parts) == 2:
            misses_ok = int(parts[1])
        elif parts[0] == 'palette' and len(parts) == 2 and parts[1] in PALETTES:
            palette = parts[1]
        elif parts[0] == 'calls' and len(parts) == 2 and parts[1] in '123':
            calls = int(parts[1])
        elif parts[0] == 'caption' and len(parts) == 3 and parts[1] in HAZARD_TYPES:
            captions.append((HAZARD_TYPES.index(parts[1]), parts[2]))
        elif parts[0] == 'sign' and len(parts) == 2:
            sign = parts[1]
        elif parts[0] == 'intro' and len(parts) == 5:
            intro = parts[1:]
        elif parts[0] == 'music' and len(parts) == 2:
            music = parts[1]
        elif parts[0] == 'outdoor' and len(parts) == 2:
            outdoor = parts[1]
        elif len(parts) == 1 and parts[0] in BUILDING_FLAGS:
            flags |= BUILDING_FLAGS[parts[0]]
        else:
            sys.exit(f"{src}:{n}: expected room / start / clock / misses_ok")
    if not rooms or start is None or start[0] not in rooms or not sign or not intro:
        sys.exit(f"{src}: needs rooms, a start line naming one of them, sign and intro")
    if len(rooms) > 32:
        sys.exit(f"{src}: at most 32 rooms (bld_marked is 4 bytes)")

    loaded = {r: load_room(f"assets/rooms/{r}.txt") for r in rooms}
    for a in rooms:
        for d, b in links[a].items():
            if b not in links:
                sys.exit(f"{src}: {a} {d}={b}: no such room")
            if links[b].get(OPPOSITE[d]) != a:
                sys.exit(f"{src}: {a} {d}={b} but {b} has no {OPPOSITE[d]}={a}")
            ga, gb = loaded[a][0], loaded[b][0]
            if d == 'right':
                for y in range(ROOM_H):
                    if (ga[y][-1] in SOLID_CHARS) != (gb[y][0] in SOLID_CHARS):
                        sys.exit(f"{src}: {a} right edge and {b} left edge differ at row {y}")
            if d == 'up':
                below = {x for x, c in enumerate(ga[0]) if c in LADDER_CHARS}
                above = {x for x, c in enumerate(gb[-1]) if c in LADDER_CHARS}
                if below != above:
                    sys.exit(f"{src}: ladders through {a}'s ceiling {sorted(below)} and "
                             f"{b}'s floor {sorted(above)} must line up")
                # A flight through the ceiling skips one row each side, so it carries on
                # two columns along: its last step here in row 0, the next ones in the room
                # above at rows 22 and 21.
                flights = 0
                for x, c in enumerate(ga[0]):
                    if c in STAIR_DX:
                        dx = STAIR_DX[c]
                        if not (0 <= x + 2 * dx < ROOM_W and gb[-1][x + dx] == c and gb[-2][x + 2 * dx] == c):
                            sys.exit(f"{src}: the flight through {a}'s ceiling at column {x} "
                                     f"must carry on in {b} at row {ROOM_H - 1} column {x + dx} "
                                     f"and row {ROOM_H - 2} column {x + 2 * dx}")
                        flights += 1
                for x, c in enumerate(gb[-1]):
                    if c in STAIR_DX and not (0 <= x - STAIR_DX[c] < ROOM_W and ga[0][x - STAIR_DX[c]] == c):
                        sys.exit(f"{src}: the flight in {b}'s floor at column {x} doesn't come "
                                 f"from {a}'s ceiling")
                if not below and not flights:
                    sys.exit(f"{src}: {a} up={b} needs a ladder or a flight of stairs between them")
    return dict(rooms=rooms, links=links, start=start, clock=clock, misses_ok=misses_ok,
                sign=sign, intro=intro, palette=palette, calls=calls, captions=captions,
                outdoor=outdoor, flags=flags, music=music,
                loaded=loaded)


def convert_building(src, dst, label):
    """Building text -> asm: header, per-room record (data pointer + 4 exits), room data.
    See parse_building for the file format."""
    b = parse_building(src)
    rooms, links, start, loaded = b['rooms'], b['links'], b['start'], b['loaded']
    clock, misses_ok, sign, palette = (b[k] for k in ('clock', 'misses_ok', 'sign', 'palette'))
    out = [f"; Generated by tools/zxgfx.py from {src}. Do not edit.", "",
           f"{label}:",
           f"        db {len(rooms)}, {rooms.index(start[0])}, {start[1]}, {start[2]}"
           "   ; rooms, start room, x, row",
           f"        db #{clock // 100:02x}, #{clock % 100 // 10}{clock % 10}, {-(-clock // 8)}, {misses_ok}"
           "   ; clock (BCD hi, lo), seconds per dial step, misses graded good",
           f"        db STR_{sign}, {', '.join('STR_' + s for s in b['intro'])}, #{PALETTES[palette]:02x}"
           "   ; outdoor scene: facade sign, what's said; the walls' attribute",
           f"        dw room_{b['outdoor']}",
           f"        db {b['flags']}   ; BF_* flags",
           f"        db {b['calls']}, TUNE_{b['music'].upper()}   ; Lakis phones this many times; the music",
           f"        db {len(b['captions'])}" + ''.join(f", {t}, STR_{c}" for t, c in b['captions']) +
           "   ; its own captions: count, (type, string)..."]
    for i, r in enumerate(rooms):
        ex = [rooms.index(links[r][d]) if d in links[r] else NO_EXIT for d in DIRS]
        out.append(f"        dw {label}_{i}")
        out.append(f"        db {', '.join(map(str, ex))}   ; {r}: left right up down")
    for i, r in enumerate(rooms):
        _, cells, data = loaded[r]
        out.append(f"{label}_{i}:   ; {r}")
        out += room_lines(data, cells)
    open(dst, 'w').write('\n'.join(out) + '\n')
    print(f"{dst}: {len(rooms)} rooms")


def encode_text(s, where):
    s = ''.join(c for c in unicodedata.normalize('NFD', s.upper())
                if unicodedata.category(c) != 'Mn')
    codes = []
    for c in s:
        c = GREEK_AS_LATIN.get(c, c)
        if c not in FONT_CHARS:
            sys.exit(f"{where}: no glyph for {c!r}")
        codes.append(FONT_CHARS.index(c))
    if len(codes) > TEXT_MAX:
        sys.exit(f"{where}: {len(codes)} characters, max {TEXT_MAX}")
    return codes


def convert_text(src, dst, font_png):
    w, _ = Image.open(font_png).size
    if w // 6 != len(FONT_CHARS):
        sys.exit(f"{font_png} has {w // 6} glyphs but FONT_CHARS has {len(FONT_CHARS)}")
    rows, page2 = [], 0
    for n, line in enumerate(open(src, encoding='utf-8'), 1):
        line = line.rstrip('\n')
        if line == '---':
            rows += [('-', [], [])] * (-len(rows) % 16)
            page2 = len(rows)
            continue
        if not line.strip() or line.lstrip().startswith(';'):
            continue
        parts = [p.strip() for p in line.split('|')]
        if len(parts) != 3:
            sys.exit(f"{src}:{n}: expected 'ID | English | Greek'")
        rows.append((parts[0], encode_text(parts[1], f"{src}:{n} EN"),
                     encode_text(parts[2], f"{src}:{n} GR")))
    out = [f"; Generated by tools/zxgfx.py from {src}. Do not edit.", "",
           f"GLYPH_0 equ {FONT_CHARS.index('0')}", f"GLYPH_SLASH equ {FONT_CHARS.index('/')}",
           f"GLYPH_DASH equ {FONT_CHARS.index('-')}", ""]
    if not 0 < page2 <= 256 or len(rows) - page2 > 256:
        sys.exit(f"{src}: {page2} and {len(rows) - page2} strings, max 256 a page (ids are bytes)")
    for i, (sid, _, _) in enumerate(rows):
        if sid != '-':
            out.append(f"STR_{sid} equ {i}" if i < page2 else f"STR2_{sid} equ {i - page2}")
    out.append(f"TEXT_PAGE2 equ {page2 // 8}   ; into strings_*: an address per sixteen")
    raw = sum(len(r[col]) + 3 for col in (1, 2) for r in rows)
    out += ["", f"TEXT_MAX equ {TEXT_MAX}", f"TEXT_GLYPHS equ {len(FONT_CHARS)}   ; codes from here up are pairs"]
    n, size = len(rows), 0
    for col, lang in ((1, 'en'), (2, 'gr')):      # a language, its own pairs
        half, pairs = pack_text([r[col] for r in rows])
        out += [f"\ntext_pairs_{lang}:"] + [f"        db {a},{b}" for a, b in pairs]
        out.append(f"strings_{lang}:")
        out += [f"        dw str_{lang}_{i}" for i in range(0, n, 16)]
        for i, t in enumerate(half):
            if i % 16 == 0:
                out.append(f"str_{lang}_{i}:")
            out.append(f"        db {','.join(map(str, t + [255]))}   ; {rows[i][0]}")
        size += sum(len(t) + 1 for t in half) + 2 * len(pairs) + 2 * ((n + 15) // 16)
    open(dst, 'w').write('\n'.join(out) + '\n')
    print(f"{dst}: {n} strings, {raw} bytes packed into {size}")


def pack_text(texts):
    """Byte pair encoding: the commonest pair of neighbouring codes becomes a new code, over
    and over, until the codes run out (255 ends a string) or it stops paying.
    Returns (texts in the new codes, [(a, b) for each new code])."""
    texts, pairs = [list(t) for t in texts], []
    while len(FONT_CHARS) + len(pairs) < 255:
        seen = collections.Counter(p for t in texts for p in zip(t, t[1:]))
        pair, n = max(seen.items(), key=lambda kv: (kv[1], kv[0]))
        if n < 4:
            break
        code = len(FONT_CHARS) + len(pairs)
        pairs.append(pair)
        for t in texts:
            i = 0
            while i < len(t) - 1:
                if (t[i], t[i + 1]) == pair:
                    t[i:i + 2] = [code]
                i += 1
    return texts, pairs


def convert_room(src, dst, label):
    """A standalone room (no building), e.g. the outdoor scene."""
    _, cells, data = load_room(src)
    out = [f"; Generated by tools/zxgfx.py from {src}. Do not edit.", f"{label}:"] + room_lines(data, cells)
    open(dst, 'w').write('\n'.join(out) + '\n')
    print(f"{dst}: a room")


def main(argv):
    if len(argv) < 4:
        sys.exit(__doc__)
    cmd, src, dst = argv[1:4]
    if cmd == 'tiles' and len(argv) > 4:
        convert_tiles(src, dst, argv[4])
    elif cmd == 'font':
        convert_font(src, dst)
    elif cmd == 'sprites':
        convert_sprites(src, dst, '--mirror' in argv[4:])
    elif cmd == 'sprites8':
        convert_sprites8(src, dst)
    elif cmd == 'portrait' and len(argv) == 8:
        convert_portrait(src, dst, tuple(int(v) for v in argv[4:8]))
    elif cmd == 'room' and len(argv) > 4:
        convert_room(src, dst, argv[4])
    elif cmd == 'building' and len(argv) > 4:
        convert_building(src, dst, argv[4])
    elif cmd == 'tilemap' and len(argv) > 4:
        convert_tilemap(src, dst, argv[4])
    elif cmd == 'text' and len(argv) > 4:
        convert_text(src, dst, argv[4])
    else:
        sys.exit(__doc__)


if __name__ == '__main__':
    main(sys.argv)
