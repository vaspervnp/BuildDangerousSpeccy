# Dangerous II: Relax Dangerous - ZX Spectrum 48K/128K. Run from this directory; the tape,
# snapshot and test tools are the first game's (../tools). Build with rasm and Python 3
# (+ Pillow; the `z80` module for the tests).
#
#   make            the tape (.tap, .tzx) and snapshots (.z80, 48K and 128K)
#   make art        assets/gfx/*.png again from tools/zxart.py (overwrites edits to them)
#   make run        the tape in FBZX
#   make test       every tests/*.txt script on the headless Spectrum, 48K and 128K
#   make check      the tape loaded through the real 48K and 128K ROMs
#   make shots      the manuals' screenshots again (docs/shots.txt -> docs/img/)
#   make manual     the manuals, English and Greek, as PDFs
#   make video      build/video/airport.mp4: two minutes of play, with the 128K's sound
#   make clean

RASM ?= rasm
PY   ?= python3
FBZX ?= fbzx
B    := build
T    := ../tools

BUILDINGS := airport ship hotel tomb ski volcano gallery
CAMPAIGN  := airport ship hotel tomb ski volcano
OUTDOORS  := outdoor outdoor_ship outdoor_tomb outdoor_ski outdoor_volcano
ROUTES    := $(CAMPAIGN:%=tests/route_%.txt)
GFX       := tools/zxgfx.py
ASSETS := $(B)/tiles.bin $(B)/tile_attr.asm $(B)/font.bin $(B)/thanos.bin $(B)/vignettes.bin \
          $(B)/hazards.bin $(B)/people.bin $(B)/lakis.bin $(B)/strings.asm $(B)/title.asm \
          $(B)/music.asm $(OUTDOORS:%=$(B)/room_%.asm) $(BUILDINGS:%=$(B)/bld_%.asm)
SRC    := $(wildcard src/*.asm)

all: $(B)/rd.tap $(B)/rd48.z80 $(B)/rd128.z80

$(B):
	mkdir -p $@

art:
	$(PY) tools/zxart.py

$(B)/tiles.bin $(B)/tile_attr.asm &: assets/gfx/tiles.png $(GFX) | $(B)
	$(PY) $(GFX) tiles $< $(B)/tiles.bin $(B)/tile_attr.asm

$(B)/font.bin: assets/gfx/font.png $(GFX) | $(B)
	$(PY) $(GFX) font $< $@

$(B)/thanos.bin: assets/gfx/thanos.png $(GFX) | $(B)
	$(PY) $(GFX) sprites $< $@ --mirror

$(B)/vignettes.bin $(B)/people.bin: $(B)/%.bin: assets/gfx/%.png $(GFX) | $(B)
	$(PY) $(GFX) sprites $< $@

$(B)/hazards.bin: assets/gfx/hazards.png $(GFX) | $(B)
	$(PY) $(GFX) sprites8 $< $@

$(B)/lakis.bin: assets/gfx/lakis.png $(GFX) | $(B)
	$(PY) $(GFX) portrait $< $@ 8 22 16 8    # the mouth: MOUTH_* in src/phone.asm

$(B)/title.asm: assets/title.txt $(GFX) | $(B)
	$(PY) $(GFX) tilemap $< $@ title_logo

$(B)/room_%.asm: assets/rooms/%.txt $(GFX) | $(B)
	$(PY) $(GFX) room $< $@ room_$*

$(B)/strings.asm: assets/text/strings.txt assets/gfx/font.png $(GFX) | $(B)
	$(PY) $(GFX) text $< $@ assets/gfx/font.png

$(B)/music.asm: assets/music.txt tools/music.py | $(B)
	$(PY) tools/music.py $< $@

$(B)/bld_%.asm: assets/buildings/%.txt $(wildcard assets/rooms/*.txt) $(GFX) | $(B)
	$(PY) $(GFX) building $< $@ bld_$*

$(B)/rd.bin $(B)/rd.sym &: $(SRC) $(ASSETS)
	$(RASM) src/main.asm -os $(B)/rd.sym -s -sa 2>&1 | sed 's/\x1b\[[0-9;]*m//g' \
		| grep -Ei "error|warning|code\+data|free" ; test -s $(B)/rd.sym

# The loading screen: the CPC's picture, in Spectrum colours (the first game's tool): 4:3 out of
# its middle, two colours a cell dithered in halves (the sunset sky needs the in-betweens).
$(B)/loading.scr: assets/gfx/loadscreen.jpg $(T)/loadscreen.py | $(B)
	$(PY) $(T)/loadscreen.py $< $@ --crop 40,0,1128,816 --levels 2 --preview $(B)/loading.png

# The tape: a BASIC loader, the loading screen, the code.
$(B)/rd.tap: $(B)/rd.bin $(B)/rd.sym $(B)/loading.scr src/loader.bas $(T)/mktap.py
	$(PY) $(T)/mktap.py $@ --sym $(B)/rd.sym --tzx $(B)/rd.tzx \
		--basic src/loader.bas RELAXDANGR --screen $(B)/loading.scr RD_SCREEN \
		--code $(B)/rd.bin RD_CODE BIN_START

$(B)/rd48.z80: $(B)/rd.bin $(B)/rd.sym $(B)/loading.scr $(T)/mkz80.py
	$(PY) $(T)/mkz80.py $(B)/rd.bin $(B)/rd.sym $(B)/loading.scr $@ --model 48

$(B)/rd128.z80: $(B)/rd.bin $(B)/rd.sym $(B)/loading.scr $(T)/mkz80.py
	$(PY) $(T)/mkz80.py $(B)/rd.bin $(B)/rd.sym $(B)/loading.scr $@ --model 128

run: $(B)/rd.tap
	$(FBZX) $<

# A planned clean run through each stop (tools/route.py), run by `make test`.
tests/route_%.txt: assets/buildings/%.txt $(wildcard assets/rooms/*.txt) tools/route.py $(GFX)
	$(PY) tools/route.py $< $@

# Headless runs of every tests/*.txt script, on a 48K and a 128K; screenshots go to
# build/shots/.
test: $(B)/rd.bin $(ROUTES)
	@set -e; for m in 48 128; do for t in tests/*.txt; do \
	  echo "== $$t ($$m K)"; \
	  $(PY) $(T)/zxrun.py $(B)/rd.bin --sym $(B)/rd.sym --model $$m --script $$t \
	    --out $(B)/shots/$$m; \
	done; done

check: $(B)/rd.tap
	@for m in 48 128; do \
		echo "=== the tape through the real ROM, $$m K ==="; \
		$(PY) $(T)/zxcheck.py $(B)/rd.tap --sym $(B)/rd.sym --bin $(B)/rd.bin \
			--blocks 6 --model $$m --loading $(B)/loading.scr --png $(B)/check$$m.png; r=$$?; \
		if [ $$r = 2 ]; then echo "    skipped (no emulator or ROM)"; \
		elif [ $$r != 0 ]; then exit 1; fi; done

# The manuals' screenshots, in English and Greek (tools/shots.py, from docs/shots.txt).
shots: $(B)/rd.bin
	$(PY) tools/shots.py

# The manuals, English and Greek, as PDFs (the first game's ../tools/mkmanual.py; needs: pip
# install markdown fpdf2).
manual: manual.pdf manual_gr.pdf

manual.pdf manual_gr.pdf: %.pdf: %.md $(T)/mkmanual.py $(wildcard docs/img/*.png docs/img/*/*.png)
	$(PY) $(T)/mkmanual.py $< $@

# Two minutes of play (videos/airport.txt): the airport with everyone about, then the ship. On a
# 128K, with the AY's sound; Lakis answered and things jumped like a player would.
video: $(B)/video/airport.mp4

$(B)/video/%.mp4: videos/%.txt $(B)/rd.bin $(T)/zxrun.py
	mkdir -p $(B)/video
	$(PY) $(T)/zxrun.py $(B)/rd.bin --sym $(B)/rd.sym --model 128 --script $< \
	    --out $(B)/shots/video --autophone --autododge --seconds 120 \
	    --wav $(B)/video/$*.wav --video $@

clean:
	rm -rf $(B)

.PHONY: all art run test check shots manual video clean
