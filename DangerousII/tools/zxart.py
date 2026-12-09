#!/usr/bin/env python3
"""The Spectrum's art for Relax Dangerous: the first game's sheets (../tools/zxart.py), with
whatever is different about the holiday drawn over them, saved to assets/gfx.

  tools/zxart.py            (from DangerousII/; `make art`)

The pictures of the CPC version (its tools/art.py: K black, O orange, B the building's pen,
W white) are taken over as they are, as text, and given one Spectrum colour each - an 8x8
cell has only one ink - with `cpc(text, ink, inkset)`: the CPC colours in `inkset` are the
ink, the rest of what is drawn black. The first game's notation (../tools/zxart.py) for the
rest.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, '..', '..', 'tools'))
import zxart as base                                    # noqa: E402
from zxart import edit, over, hflip, recolour, shift   # noqa: E402

base.OUT = os.path.join(HERE, '..', 'assets', 'gfx')


def grid(text):
    return text.split()


def cpc(text, ink, inkset='OBW', tile=False):
    """A CPC picture (rows of K O B W .) in one Spectrum colour. Tiles: '#' ink, '.' paper.
    Sprites: ink, 'k' black (opaque), '.' transparent."""
    rows = grid(text) if isinstance(text, str) else text
    if tile:
        return [''.join('#' if c in inkset else '.' for c in r) for r in rows]
    return [''.join(ink if c in inkset else '.' if c == '.' else 'k' for c in r) for r in rows]


def mirror(rows):
    return hflip(rows)


# ------------------------------------------------------------------ tiles (8x8)
def glass(gone):
    """The welcome drink, with `gone` eighths drunk."""
    rows = [list(r) for r in grid("KKKBBBBK KWOOOOWK KWOOOOWK KWOOOOWK KWOOOOWK KWOOOOWK KWOOOOWK KKWWWWKK")]
    for n in range(gone * 3):
        rows[1 + n // 4][2 + n % 4] = 'K'
    return [''.join(r) for r in rows]


SLIDE = "KKKKKKKW KKKKKKWB KKKKKWBB KKKKWBBB KKKWBBBW KKWBBBWK KWBBBWKK WBBBWKKK"
SPIKES = "...W.... ...W...W ..WWW..W ..WBW.WW ..WBW.WB .WWBWWWB .WBBBWBB WWBBBWBB"
BOULDER = ["...OOOOO ..OOOOOW .OOWWOOO OOOWOOOO OOOOOOOO OOOOOBOO OWOOOOOO OWWOOOOO",
           "OOOOO... OWOOOO.. OOOOOOO. OOOOOOBO OOOOBBOO OOOOOBOO OBOOOOOO OOOOOBBO",
           "OOOOOOOO OOOOBOOO OOOBBBOO OOOOBOOO BOOOOOOO .BOOOOBB ..BBOOOB ...BBBBB",
           "OOOOBBOO OOOOOOOB OOOOOOBB OBOOOOBB OBBOOBBB OOOOBBB. OBBBBB.. BBBBB..."]
CAPTAIN = grid("""
KKKKKKKKKKKKKKKK KKKKWWWWWWWWKKKK KKKWWWWOOWWWWKKK KKKKBBBBBBBBKKKK
KKKKOOOOOOOOKKKK KKKKOKKOOKKOKKKK KKKKOOOOOOOOKKKK KKKKWWWOOWWWKKKK
KKKKWWWWWWWWKKKK KKKKKWWWWWWKKKKK KKKBBBWWWWBBBKKK KKBBBOBWWBOBBBKK
KKBBBBBBBBBBBBOK KKBBBOBBBBOBKOOK KKBBBBBBBBBBKWOW KKBBBBBBBBBBKKWK
""")
BOAT = grid("""WWWWWWWWWWWWWWWW WKKKKKKKKKKKKKKW WKKKKKKKKKKKKKKW WKOOOOOOOOOOOOKW
               WKKWWWWWWWWWWKKW WKKKWWWWWWWWKKKW WBBBBBBBBBBBBBBW WWWWWWWWWWWWWWWW""")
BED = grid("""KKKKKKKKKKKKKKKK KKKKKKKKKKKKKKKK WKKKKKKKKKKKKKKK WWKKOOWWOOWWOOKK
              KWWKOOWWOOWWOOKK KKWWWWWWWWWWWWWW KKKWKKKKKKKKKWKK KKKWKKKKKKKKKWKK""")
CAR = grid("""KKKKKKKWWKKKKKKK KKKKKKKWWKKKKKKK KKKKKKWWWWKKKKKK KKWWWWWWWWWWWWKK
              KOOOOOOOOOOOOOOK OOOOOOOOOOOOOOOO OBBBBWBBBBWBBBBO OBBBWWBBBWWBBBWO
              OBBWBWBBWBWBBWBO OBWBBWBWBBWBWBBO OBBBBWBBBBWBBBBO OOOOOOOOOOOOOOOO
              OWWWWWWWWWWWWWWO OOOOOOOOOOOOOOOO KOOOOOOOOOOOOOOK KKKKKKKKKKKKKKKK""")


def quarter(rows, x, y):
    return [r[x:x + 8] for r in rows[y:y + 8]]


def tiles():
    t = [base.T[n] for n in base.TILE_ORDER]
    new = {
        11: ('Y', 'OW', "KKKKKKKK KKKOOKKK KKOOOOKK KKWWWWKK KOOOOOOK OOOOOOOO KKKKKKKK KKKKKKKK"),   # straw hat
        12: ('b', 'B', "KKKKKKKK KKKBBKKK KKBKKBKK KKBKKBKK KBKKKKBK BBBBBBBB KKKKKKKK KKKKKKKK"),    # ... lost
        17: ('Y', 'OWB', "KKKKKKKK KKKOBKKK KKOOKBKK KKWWKBKK KOOOKKBK OOOOBBBB KKKKKKKK KKKKKKKK"),  # ... half
        13: ('W', 'W', "KKKKKKKK WWWWWWWW WKKKKKKW WKKKKKKW WKKKKKKW WKKKKKKW WWWWWWWW KKKKKKKK"),    # postcard
        14: ('G', 'WO', "KKKKKKKK WWWWWWWW WWWWWKKW WKKWWKKW WWWWWWWW WKKKWKKW WWWWWWWW KKKKKKKK"),   # ... sent
        36: ('R', 'OW', "KKOOWWKK KOOOWWWK OOKKKKWW OOKKKKWW WWKKKKOO WWKKKKOO KWWWOOOK KKWWOOKK"),   # lifebelt
        39: ('Y', 'WO', "WWWWWWWW KKKKKKKK KOOKOOOK KKKKKKKK KOOOKOOK KKKKKKKK KOKOOKOK WWWWWWWW"),   # departures
        49: ('W/r', 'W', "OOWWOOWW OOWWOOWW OOWWOOWW OOWWOOWW OOWWOOWW OOWWOOWW OOWWOOWW OOWWOOWW"),  # deckchair
        51: ('B', 'BW', "KKKKKKKK KWWKKKKK WBBWKKKW BBBBWWWB BBBBBBBB BBWBBBBB BBBBBBWB BBBBBBBB"),   # the sea
        52: ('y', 'OW', "KKKWWKKK KKWKKWKK OOOOOOOO OWOOOOWO OOOOOOOO OWOOOOWO OOOOOOOO KWKKKKWK"),   # suitcase
        53: ('C', 'W', "WWWWWWWW WBBBWBBW WWBBWWBW WWWWWWWW WBBBWWBW WBBBWBBW WWWWWWWW KKKKKKKK"),    # poster
        54: ('W', 'W', "KKKKKKKK KKKKKWKK KKKWWWKK WWWWWWKK WWWWWWKK KKKWWWKK KKKKKWKK KKKKKKKK"),    # speaker
        55: ('B', 'BW', "BBKBBKBB BBKBBKBB BBKBBKBB BBKBBKBB WWWWWWWW KKKWKKKK KKKWKKKK KKWWWKKK"),   # seats
        56: ('B', 'BW', "BBKBBKBB BBKBBKBB BBKBBKBB BBKBBKBB WWWWWWWW KKKKWKKK KKKKWKKK KKKWWWKK"),
        60: ('M', 'BW', "BBBBBBBB BWOWOWKB BWOWOWOB BKKKKKKB BOWOWOKB BOWOWOKB BKKKKKKB BWOWOWKB"),   # vending
        61: ('M', 'BW', "BWOWOWKB BKKKKKKB BBBBBBBB BKKKKKKB BKKKKKKB BBBBBBBB BBBBBBBB KBKKKKBK"),
        45: ('G', 'OB', SLIDE.replace('W', 'O')),                                                 # slides up
        46: ('G', 'OB', ' '.join(mirror(grid(SLIDE.replace('W', 'O'))))),
        47: ('R', 'WB', SLIDE),                                                                   # ... down
        48: ('R', 'WB', ' '.join(mirror(grid(SLIDE)))),
    }
    for s in range(9):                                                                      # 19-27
        new[19 + s] = ('Y', 'BWO', glass(s))
    for i, (colour, inkset, text) in new.items():
        t[i] = (colour, cpc(text, None, inkset, tile=True))
    add = [
        ('W', 'WO', "WWWWWWWW KOKKKOKK KKOKKKOK KOKKKOKK WWWWWWWW BKBBBBBB BBBBBKBB KKKKKKKK"),     # 70 > belt
        ('W', 'WO', "WWWWWWWW KKOKKKOK KOKKKOKK KKOKKKOK WWWWWWWW BKBBBBBB BBBBBKBB KKKKKKKK"),     # 71 <
        ('Y', 'WBO', "KKKKKKKK KKWWWKKK KWWWWWKK KWBWWWKK KOOOOOKK KKOOOKKK KKKOKKKK KKKKKKKK"),    # 72 alibi
        ('W', 'W', "WWWWWWWW WOWWWWOW WWOWWOWW WWWOOWWW WWWOOWWW WWOWWOWW WOWWWWOW WWWWWWWW"),      # 73 bandage
        ('C', 'W', "KKWWWWKK KWBBBBWK WBWBBBBW WBBBBBBW WBBBBBBW WBBBBBBW KWBBBBWK KKWWWWKK"),      # 74 porthole
        ('W', 'W', [r[:8] for r in BOAT]), ('W', 'W', [r[8:] for r in BOAT]),                    # 75-76 boat
        ('y', 'OW', "KKKOOKKK KOKOOKOK KKOWWOKK OOWOOWOO OOWOOWOO KKOWWOKK KOKOOKOK KKKOOKKK"),     # 77 wheel
        ('W', 'WOB', quarter(CAPTAIN, 0, 0)), ('W', 'WOB', quarter(CAPTAIN, 8, 0)),              # 78-81 captain
        ('B', 'BWO', quarter(CAPTAIN, 0, 8)), ('B', 'BWO', quarter(CAPTAIN, 8, 8)),
        ('W/b', 'W', "BBBBBBBB BBBBBBBB BWWBBBBB BBBBBBBB BBBBBBBB BBBBBWWB BBBBBBBB BBBBBBBB"),    # 82 water
        ('W', 'W', "WWWWWWWW KKKWKKKK KKKWKKKK WWWWWWWW KKKWKKKK KKKWKKKK KKKWKKKK KKKWKKKK"),      # 83 rail
        ('R', 'O', "OOKOOOKO OOKOOOKO OOKOOOKO OOKOOOKO OOKOOOKO OOKOOOKO OOKOOOKO OOKOOOKO"),      # 84 curtain
        ('W', 'WO', "KKWWWWKK KWKKKKWK WKKKKOKW WKKKOKKW WKKOKKKW WKKKKKKW KWKKKKWK KKWWWWKK"),     # 85 dial
        ('C', 'WB', "KKKKKKKK KKKKKKKK WWWWWWWW BBBBBBBB BBBBBBBB WWWWWWWW KKKKKKKK KKKKKKKK"),     # 86 pipe
        ('C', 'WB', "KKWBBWKK KKWBBWKK KKWBBWKK KKWBBWKK KKWBBWKK KKWBBWKK KKWBBWKK KKWBBWKK"),     # 87 |
        ('W', 'WO', [r[:8] for r in BED]), ('W', 'WO', [r[8:] for r in BED]),                    # 88-89 sunbed
        ('W', 'WBO', "KKKWWKKK KKWWWWKK KWWWWWWK KWBWWWWK KWWWWWWK WWWWWWWW KOOOOOOK KKKKKKKK"),    # 90 dish
        ('R', 'OW', "KKKKKKKK KKKWWKKK KOOWWOOK OOWWWWOO OOWWWWOO OKKWWKKO KKKWWKKK KKKWWKKK"),     # 91 parasol
        ('W', 'W', "KKKWWKKK KKKWWKKK KKKWWKKK KKKWWKKK KKKWWKKK KKKWWKKK KKKWWKKK KKWWWWKK"),      # 92 pole
        ('y', 'W', "KKKKKKKK KWWWWKKK WKKKKWKK WKWWKKWK KWKKKWKK KKWWWKWK KKKWKKKW KKWWKKKK"),      # 93 hieroglyphs
        ('y', 'OW', "KKOOKKKK KOKKOKKK KOKKOKKK KKOOKKKK OOOOOOKK KKOOKKKW KKOOKKWW KKOOKWWW"),     # 94
        ('Y', 'OW', "KOOOOOOK OOKKKKOO OKWWWWKO OKKWWKKO OKKWWKKO OKKWWKKO OOKKKKOO KOOOOOOK"),     # 95 inspected
        ('P', 'OBW', "WOOBOOBW WOBOOBOW KWOOOOWK KWWWWWWK KKOOOOKK KKWWWWKK KKBOOBKK KKBOOBKK"),    # 96 column
        ('P', 'OBW', "KKBOOBKK KKBOOBKK KKBOOBKK KKBOOBKK KKBOOBKK KKBOOBKK KKBOOBKK KKBOOBKK"),    # 97
        ('Y', 'OW', "KKOOOOKK KOBOOBOK OBOOOOBO OBWKWKBO OOWWWWOO OBOOOOBO OOBWWBOO OWOOOOWO"),     # 98 mummy
        ('Y', 'OW', "OOWWWWOO OBBOOBBO OOOWWOOO OWBBBBWO KOWBBWOK KOBBBBOK KKOWWOKK KKOOOOKK"),     # 99
        ('Y', 'OWB', "KKKOKKKK KKOWOKKK KKOWOOKK KOWWWOKK KKOWOKKK KBBBBBKK KKBBBKKK KKKBKKKK"),    # 100 torch
        ('y', 'OW', "KKKKKKKK KKKOKKKK KKOOBKKO KOOOBBOO OOOOBBBO WWWWWWWW KKKKKKKK KKKKKKKK"),     # 101 pyramids
        ('y', 'OW', "KKKKKKKK KKOOKKKK KBOKOKKK KBOOOKKK KKBOOOOO WWWWWWWW KKKKKKKK KKKKKKKK"),     # 102 sphinxes
        ('y', 'OW', "KKOOOOKK KKKOOKKK KOOOOOOK OKBWBWKO OOOOOOOO KOBBBBOK KKOOOOKK KKKOOKKK"),     # 103 pot
        ('W', 'W', SPIKES.replace('.', 'K')),                                                   # 104 spikes
        ('y', 'O', BOULDER[1].replace('.', 'K')), ('y', 'O', BOULDER[2].replace('.', 'K')),      # 105-107
        ('y', 'O', BOULDER[3].replace('.', 'K')),
        ('C', 'W', "WWWWWWWW WWWWWWWW BWWBBWWB BBBBBBBB BBWBBBBB BBBBBBWB BWBBBBBB BBBBBBBB"),      # 108 ice
        ('G', 'BW', "KKKWWKKK KKKWWKKK KKWBBWKK KKBBBBKK KWWBBWWK KBBBBBBK KKWBBWKK KWBBBBWK"),     # 109 pine
        ('G', 'BW', "WBBBBBBW KBBBBBBK KWWBBWWK WWBBBBWW BBBBBBBB KKKOOKKK KKKOOKKK KKWOOWKK"),     # 110
        ('W', 'OW', "KKKKKKKK KKOOOOKK KKOOOOKK KOOOOOOK KKWKWKKK KKWWOOOK KKWWWWKK KOOOOOOK"),     # 111 snowman
        ('W', 'WB', "KKWWWOKK KWWKWOKK WWWWWWWK WWWKWWWK WWWWWWWK KWWWWWKK BWWWWWBK KBBBBBKK"),     # 112
        ('R', 'WO', "KWKKKKWK KOKKKKOK KOKKKKOK KKOKKOKK KKKOOKKK KKKOOKKK KKOKKOKK KOKKKKOK"),     # 113 skis
        ('R', 'WO', "WWWWWWWW BKBBBBKB WWWWWWWW BKKOKKKB WKOOKOKW BKOWOOKB WOOWWOOW BOWWWWOB"),     # 114 fire
        ('R', 'OW', quarter(CAR, 0, 0)), ('R', 'OW', quarter(CAR, 8, 0)),                        # 115-118 car
        ('R', 'OW', quarter(CAR, 0, 8)), ('R', 'OW', quarter(CAR, 8, 8)),
        ('R', 'OW', "KKOKKKKO KOWOKKOW OWWWOOWW WWOWWWWO OOOOOWOO OOBOOOOO OOOOBOOO OBOOOOOO"),     # 119 lava
        ('R', 'O', "OOOOOOOO OOBOOOOO OOOOOOBO OOOOOOOO OBOOOOOO OOOOBOOO OOOOOOOO OOOOOOBO"),      # 120
        ('Y', 'W', "WWWWWWWW WOWWWWWW WWWWWOWW WWWKWWWW WWWWWWOW WKWWWWWW WWWWOWWW WWOWWWWK"),      # 121 cork
        ('M', 'OBW', "BKKKKKKB KBKOOKBK KKBOOBKK OOKBBKOO OOKWWKOO KKKWWKKK KKKKKKKK KKKKKKKK"),    # 122 garland
        ('R', 'OW', "KKKWWKKK KKWKKWKK KKWOKWKK KWKKOKWK KWOOKKWK WKKOOOKW WOOOOOOW WWWWWWWW"),     # 123 lamp
    ]
    for colour, inkset, text in add:
        t.append((colour, cpc(text, None, inkset, tile=True)))
    assert len(t) == 124
    out = []
    for colour, rows in t:
        ink, _, paper = colour.partition('/')
        out.append([''.join(ink if c == '#' else (paper or 'k') for c in r) for r in rows])
    return out


# ------------------------------------------------------------------ Thanos, dressed for the beach
def tourist(rows):
    """The suit is a Hawaiian shirt: magenta, with black flowers on it."""
    out = []
    for y, r in enumerate(rows):
        out.append(''.join(('k' if 8 <= y <= 12 and (x + 2 * y) % 4 == 0 else 'M') if c == 'C' else c
                           for x, c in enumerate(r)))
    return out


def thanos():
    return [tourist(f) for f in base.thanos_frames()]


PLAIN = (22, 23, 24, 25)    # burnt to a crisp, and in ice


def vignettes():
    v = [f if i in PLAIN else tourist(f) for i, f in enumerate(base.vignette_frames())]
    cork = ['...WWWWWWWWWW...', '...WWkWWWWkWW...', '....WWWWWWWW....']
    ride = v[15][2:14] + cork               # 38-39: sitting on a champagne cork, in flight
    v += [ride + ['....Y..R.Y..R...'], ride + ['..R...Y..R..Y...']]
    return v


# ------------------------------------------------------------------ people (16x16)
TASHA = [                   # walking right: curlers and face white, a cyan sundress
    '....W.W.W.......',
    '...WWWWWWWW.....',
    '..WWWWWWWWWW....',
    '..WW.WWWWWWW....',
    '..WW.WWkWWkW....',
    '..WW.WWWWWWW....',
    '...W.WWWkkW.....',
    '......WWWW......',
    '....CCCCCCC.....',
    '...CCkCCCkCC....',
    '...CCCCCCCCC....',
    '...CCCCCCCCCCC..',
    '....CCCCkCCC....',
    '...CCCCCCCCCC...',
    '.....CC...CC....',
    '....CCC..CCC....',
]
TASHA_STEP = edit(TASHA, {14: '......CC.CC.....', 15: '.....CCCCCC.....'})
TASHA_ANGRY = over(edit(TASHA, {6: '...W.WkkkkW.....'}),
                   ['R..............R', '.R............R.', 'R..............R'] + ['.' * 16] * 13)
ETERNIA = [                 # Mrs Eternia, on skis, to the right. Nobody has ever seen her stop.
    '.....WW.........',
    '....WWWW........',
    '...WWWWWW.......',
    '....WWWWW.......',
    '....WkkWkk......',
    '....WWWWWWW.....',
    '.....WWkW.......',
    '.......W........',
    '...BBBBBB.......',
    '..BBkBBBBB......',
    '..BBBkBBBBBBBBBB',
    '..BBBBkBBBBB...B',
    '..BBBBBBBB.....B',
    '....BB..BB......',
    'B...BB..BB....BB',
    'BBBBBBBBBBBBBBB.',
]


def sparse(rows):
    return [rows.get(y, '.' * 16) for y in range(16)]


MOUSTACHE = sparse({5: 'WW............WW', 6: '.WWW........WWW.', 7: '..WWWWW..WWWWW..', 8: '....WWWWWWWW....',
                    9: '......W..W......'})
MOUSTACHE_FLAP = sparse({6: '......WWWW......', 7: '..WWWWWWWWWWWW..', 8: '.WWWW......WWWW.', 9: 'WW............WW'})


def people():
    c = base.people_frames()
    bare, shrug = c[0], c[3]
    for i in range(4):          # Don Mustachio: a boater and a moustache
        c[i] = edit(c[i], {0: '.....YYYYY......', 1: '.....kkkkk......', 2: '..YYYYYYYYYYY...',
                           5: '...YkkkkkY......'})
    c[4], c[5] = [edit(c[i], {0: '...YYYYYYYY.....', 1: '.YYYYYYYYYYYY...'}) for i in (4, 5)]    # sun hat
    c[6], c[7] = [over(c[i], ['.' * 16] * 9 + ['.....kkkkk......', '.....kWkWk......', '.....kkkkk......']
                       + ['.' * 16] * 4) for i in (6, 7)]                                         # camera
    c[8], c[9] = [over(c[i], ['.' * 16] * 11 + ['...RkRkRkRkR....', '...kRkRkRkRk....'] + ['.' * 16] * 3)
                  for i in (8, 9)]                                                                # rubber ring
    for i in (13, 14, 16):      # the fun team: green polo shirts, and beach balls to throw
        c[i] = recolour(c[i], {'R': 'G'})
    c[14] = edit(c[14], {0: 'RRR...YYYY......', 1: 'RkR..YYYYYY.....', 2: '.R..YYYYYYYY....'})
    c[15] = tourist(c[15])      # Thanos ducking
    assert len(c) == 17
    c += [TASHA_ANGRY, TASHA, TASHA_STEP, mirror(TASHA), mirror(TASHA_STEP)]     # 17-21
    c += [ETERNIA, mirror(ETERNIA)]                                                   # 22-23
    c += [bare, shrug]                                                                # 24-25
    c += [MOUSTACHE, mirror(MOUSTACHE_FLAP)]                                          # 26-27
    return c


# ------------------------------------------------------------------ hazard tells (8x8)
def hazards():
    h = base.hazard_frames()
    new = {
        4: ('C', 'WO', "..WWWW.. .WBBBBW. WBWBBBBW WBBBBOOW WBBBBOOW WBBBBBBW .WBBBBW. ..WWWW.."),   # porthole
        5: ('C', 'WO', "..WWWW.. .WBBBBW. WBOBBOBW WBBOOBBW WBBOOBBW WBOBBOBW .WBBBBW. ..WWWW.."),   # bolted
        6: ('y', 'OB', "B.BBB.BB .BBBBBB. BB.BB.BB .OOOOOO. OOKOKOOO OOOKOOOO OOOOOOOO .OOOOOO."),   # coconut
        7: ('G', 'OB', "B.BBB.BB .BBBBBB. BB.BB.BB ........ ........ ........ ........ ........"),
        8: ('Y', 'OW', "O....... WO....W. .WO..WO. ..WOWO.. ...WO... ..W.W... .W...W.. W.....W."),   # deckchair
        9: ('Y', 'OW', "........ ........ O....... WO...... .WOOOOO. ..WWWWWW ..W...W. ..W...W."),
        10: ('M', 'WB', "........ ........ ........ ........ W.W.W.W. W.W.W.W. BBBBBBBB BBBBBBBB"),  # mat
        11: ('M', 'WB', "........ ........ ........ ........ ........ ........ BBBBBBBB BBBBBBBB"),
        14: ('R', 'OWB', ".W...W.. ..W...W. .W...W.. OOOOOOOO O.O.O.O. ........ WWWWWWWW W......W"),  # sunbed
        15: ('R', 'WB', "........ ........ ........ BBBBBBBB B.B.B.B. ........ WWWWWWWW W......W"),
        16: ('C', 'WOB', "WWWWWWWW WBBBBBOW WBBBBBBW WWWWWWWW B.B.BB.B B.B..B.B ..B..B.. ........"),  # aircon
        17: ('C', 'W', "WWWWWWWW WKKKKKKW WKKKKKKW WWWWWWWW ........ ........ ........ ........"),
        18: ('G', 'BWO', "..B...B. ....B... WWWWWWW. .WOOOW.. ..WOW... ...W.... ...W.... .WWWWW.."),  # cocktail
        19: ('G', 'W', "........ ........ WWWWWWW. .W...W.. ..W.W... ...W.... ...W.... .WWWWW.."),
        20: ('W', 'WBO', "WWW..B.. WWW.B.B. WWW..B.. WWWWWWW. WWWBBBW. .WWWWW.. ..WWW... ..WWWW.."),  # toilet
        21: ('W', 'WO', "WWW..... WWW..... WWW..... WWWOOOO. WWWWWWW. .WWWWW.. ..WWW... ..WWWW.."),
        22: ('Y', 'BWO', "......BW .....BW. ....BW.. ..BBW... BBWWO... WW..O... ....O... ....O..."),  # slide
        23: ('Y', 'BWO', "........ ........ ........ BBBBBBBB WWWWWWWW ..O..O.. ..O..O.. ..O..O.."),
    }
    for i, (ink, inkset, text) in new.items():
        h[i] = cpc(text, ink, inkset)
    alibi = [cpc("..WWW... .WWWWW.. .WBWWW.. .OOOOO.. ..OOO... ..OOO... ...O.... ........", 'Y', 'WBO'),
             ['........'] * 8]
    thrown = [cpc("..WWOO.. .WWWOOO. WWWWOOBB WWWWOBBB BBBWWWWW BBOOWWWW .OOOWWW. ..OOWW..", 'R', 'OB'),
              cpc("..BBWW.. .BBBWWW. OOBBWWWW OOOBWWWW WWWWOOOO WWWWBOOO .WWWBBO. ..WWBB..", 'R', 'OB'),
              cpc("........ ........ ..OOOO.. OOWWWWOO OOOOOOOO ..OOOO.. ........ ........", 'Y', 'OW'),
              cpc("........ ........ ........ .OOOOOO. OWWWWWWO .OOOOOO. ........ ........", 'Y', 'OW'),
              cpc("........ ........ .WWWWWW. WWBWWWWW WBWBWWWW .WWWWWW. ........ ........", 'W', 'W'),
              cpc("...WW... ..WBWW.. ..WWBW.. ..WBWW.. ..WWWW.. ..WWWW.. ..WWWW.. ...WW...", 'W', 'W')]
    barrel = [cpc("..OOOO.. .OWOOWO. OOWOOWOO OOWOOWOO OOWOOWOO OOWOOWOO .OWOOWO. ..OOOO..", 'y', 'O'),
              cpc("..OOOO.. .OOOOOO. OWWWWWWO OOOOOOOO OOOOOOOO OWWWWWWO .OOOOOO. ..OOOO..", 'y', 'O')]
    gift = [cpc("..W..W.. ...WW... OOOWWOOO OOOWWOOO WWWWWWWW OOOWWOOO OOOWWOOO OOOWWOOO", 'M', 'OW'),
            cpc("........ O..WW..O .O.WW.O. ..OWWO.. WWWWWWWW OOOWWOOO OOOWWOOO OOOWWOOO", 'M', 'OW')]
    passed = cpc("OOOOOOOO OKKKKKKO OKWWWWKO OKKWWKKO OKKWWKKO OKKWWKKO OKKKKKKO OOOOOOOO", 'Y', 'OW')
    old = [cpc(SPIKES, 'W', 'W'), passed, cpc(BOULDER[0], 'y', 'O'), passed,
           cpc("...WW... ...WW... WO.WW.OW WOOWWOOW WWOOOOWW .WWOOWW. ..WWWW.. ........", 'W', 'WO'), passed]
    snowball = [cpc("..WWWW.. .WWWWBW. WWWWWWWW WBWWWWWW WWWWWWBW WWWWWBBW .WWBWWW. ..WWWW..", 'W', 'W'),
                cpc("..WWWW.. .WWBWWW. WWWWWWBW WWWWWWWW WBWWWWWW WBBWWWWW .WWWWBW. ..WWWW..", 'W', 'W')]
    wire = [cpc("...WW... ..WOOW.. .W.WW.W. W..WW..W W..WW..W .W.WW.W. .W.WW.W. ..WWWW..", 'W', 'WO'),
            ['........'] * 8]
    lava = [cpc("..OOOO.. .OOWOOO. OOWWOOOO OOOOOBBO OBOOOBBO OBBOOOOO .OOOOWO. ..OOOO..", 'R', 'OW'),
            cpc("..OOOO.. .OBBOOO. OOBBOOWO OOOOOWWO OOOOOOOO OWWOOBOO .OWOOBO. ..OOOO..", 'R', 'OW')]
    out = h[:26] + alibi + thrown + h[32:] + barrel + gift + old + snowball + wire + lava
    assert len(out) == 58
    return out


# ------------------------------------------------------------------ Lakis (32x32 portrait)
def lakis():
    """The trainee on the phone: a white hard hat two sizes too big, wide eyes, a hopeful
    smile, a cyan handset. Colour by 8x8 cell: hat white, face yellow, shirt white. The two
    frames differ only in the 16x8 patch at (8,22) (MOUTH_* in src/phone.asm)."""
    def frame(talking):
        rows = []
        for y in range(32):
            row = ''
            for x in range(32):
                def ell(cx, cy, rx, ry):
                    return ((x - cx) / rx) ** 2 + ((y - cy) / ry) ** 2
                ch = '.'
                if ell(16, 38, 14, 9) <= 1:                             # shirt and tie
                    ch = 'k' if x in (15, 16) else 'W'
                if ell(6.5, 18, 2.5, 3) <= 1 or ell(25.5, 18, 2.5, 3) <= 1:
                    ch = 'Y'                                            # ears
                face = ell(16, 19, 9.5, 11.5)
                if face <= 1:
                    ch = 'Y'
                    for ex in (11.5, 19.5):                             # eyes, wide open
                        e = ell(ex, 15.5, 2.6, 3)
                        if 0.6 < e <= 1:
                            ch = 'k'
                        if ell(ex, 16, 1.1, 1.2) <= 1:
                            ch = 'k'
                    if (x, y) in ((8, 20), (10, 21), (22, 21), (24, 20)):
                        ch = 'k'                                        # freckles
                    if y == 20 and 15 <= x <= 16:
                        ch = 'k'                                        # nose
                if talking:
                    m = ell(15.5, 25.5, 3.4, 3)
                    if m <= 1 and 22 <= y < 30 and 12 <= x < 20:
                        ch = 'k'
                elif (y == 25 and 13 <= x <= 18) or (y == 24 and x in (12, 19)):
                    ch = 'k'
                hat = ell(16, 11, 13.5, 10.5)                           # the hat
                if y <= 10 and hat <= 1:
                    ch = 'k' if 14 <= x <= 17 and y > 1 else 'W'
                if 10 <= y <= 12 and 1 <= x <= 30:
                    ch = 'k' if y == 12 else 'W'
                if 26 <= x <= 29 and 14 <= y <= 27:                     # handset
                    ch = 'C'
                row += ch
            rows.append(row)
        return rows
    return [frame(False), frame(True)]


def main(argv):
    os.makedirs(base.OUT, exist_ok=True)
    only = set(argv[1:])
    sheets = {
        'tiles': (tiles, 8, 8, False),
        'thanos': (thanos, 16, 16, True),
        'vignettes': (vignettes, 16, 16, True),
        'people': (people, 16, 16, True),
        'hazards': (hazards, 8, 8, True),
        'font': (base.font_frames, 6, 8, True),
        'lakis': (lakis, 32, 32, False),
    }
    for name, (fn, w, h, tr) in sheets.items():
        if only and name not in only:
            continue
        base.strip(name, fn(), w, h, tr)


if __name__ == '__main__':
    main(sys.argv)
