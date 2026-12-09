# Dangerous II: Relax Dangerous — ZX Spectrum

The sequel to [Build Dangerous](../README.md), for the **ZX Spectrum 48K and 128K**:
Inspector Thanos on holiday, sworn not to work. It is the Spectrum version of the
[Amstrad CPC game](../../BuildDangerousCPC/DangerousII). It keeps the same six stops and
finale, the same rules, people, texts (English and Greek), sounds and music. The graphics,
screen layout, keys, sound chip and tape follow the Spectrum version of the first game,
whose engine this is.

## Running

```bash
make
```

Run it from this directory. It needs rasm and Python 3 with Pillow (and the `z80` module
for the tests).

`make` builds `build/rd.tap` and `build/rd.tzx`, which hold a BASIC loader, the loading
screen and the code. It also builds the snapshots `build/rd48.z80` and `build/rd128.z80`. On
a 48K type `LOAD ""`; on a 128K or +2 use the Tape Loader. The game is the same on both; a
128K plays the sound and music on its AY, a 48K on the beeper.

Other targets:

| Command | What it does |
|---|---|
| `make test` | Runs every `tests/*.txt` script on the headless Spectrum (`../tools/zxrun.py`), 48K and 128K |
| `make check` | Loads the tape through the real ROMs |
| `make art` | Redraws `assets/gfx/*.png` from `tools/zxart.py` |
| `make run` | Plays the tape in FBZX |
| `make shots` | Takes the manuals' screenshots again, in English and Greek (`docs/shots.txt`) |
| `make manual` | Builds `manual.pdf` and `manual_gr.pdf` from the Markdown |
| `make video` | Records `build/video/airport.mp4`: two minutes of play, on a 128K with its sound |

The player's manuals are [manual.md](manual.md) (English) and [manual_gr.md](manual_gr.md)
(Greek), with PDFs.

## Controls

The first game's controls, plus:

- **Fire** picks up an ice cream (an alibi).
- **S** turns the music off and on.
- **H** is pause (the CPC used ESC).

## What changed from the CPC

The first game's port already covered most of the work: the 32-column rooms, the one-row
HUD, the 6×8 font, colour effects through an attribute table, and the AY or the beeper.
Its [README](../README.md) describes all of it. For the sequel:

- **Rooms.** `tools/narrow.py` is the first game's tool with the holiday's tiles added. It
  took 8 columns out of each of the 37 rooms, one storey at a time. It treats the new floors
  (belts, ice, lava, sea) as floors, and it ties ladders through ceilings as well as
  stairs. It keeps the lifeboats, the captain, the boulder and the cable car whole, and it
  drops half-sunbeds. A few rooms needed changes, which are listed in the script:
  - the hotel spa: a sunbed was moved;
  - the ski slope: the gap at the top was put back;
  - the theatre: the floor between its two stairs was put back.

  The five outdoor scenes and the title were redrawn at 32 columns. The ship's hull and the
  volcano are steeper.
- **Graphics** (`tools/zxart.py`). This builds on the first game's sheets. It takes the
  CPC's new pictures (the holiday tiles 70–123, the beach traps, Tasha, Mrs Eternia, Don
  Mustachio's boater and moustache, Lakis's portrait) and gives each one Spectrum colours,
  one per cell. Thanos wears a magenta Hawaiian shirt.
- **Memory.** The sequel is bigger than the first game, and 48K has no room to spare:
  - Sprites no longer store a mask. The black outline is worked out as they are drawn
    (`video.asm`), so a frame takes 36 bytes instead of 68.
  - Each language packs its strings with its own pair table.
  - The code starts at `#5F00`.
  - A few buffers sit above the IM 2 table.

  The binary is 38,879 bytes, with about 430 bytes left for the stack.
- **The CPC's hardware tricks:**
  - The ship's roll moved the whole picture on the CPC; here it turns the border blue or
    cyan.
  - The Pharaoh's curse and the wedding recolour every wall at once. FLASH, which the game
    never shows, marks cells in the building's colour, and the attribute table paints
    them.
  - His face at the end is drawn from his sprite, one pixel to 2×2 cells.

## Tests

The CPC's scripts were converted to the Spectrum's coordinates with the narrowing map.
Where the narrower rooms change what happens (a shorter baggage belt, the rink's start),
the expected values are the Spectrum's. `tests/route_*.txt` are clean runs through each
stop, planned again by `tools/route.py`. They all pass on the 48K and the 128K.
