; ---------------------------------------------------------------- the ship rolls
; Afloat (building file: rolls), every 14-24 s the whole ship leans to one side for 4 s. All
; its floors run downhill, like a baggage belt (player.asm pl_belt): standing still he slides,
; uphill is slow, downhill quick - ducking, he holds on, and stairs and ladders have rails.
; And something that wasn't screwed down comes sliding along his floor from the high side:
; jump it, like anything the fun team throws at the feet (workers.asm pj_*).
; The volcano (building file: volcano) does the same, with earthquakes, and lumps of lava.
; The border goes the colour of the sea while she leans (the CPC moved the whole picture).

ROLL_GAP        equ 700             ; frames between rolls, plus up to 511
ROLL_LEN        equ 200
ROLL_AT         equ 170             ; with this many frames to go, here it comes
LOOSE_GFX       equ 42              ; hazard sheet: a barrel, two spin frames
SNOW_GFX        equ 52              ; or a snowball
ROCK_GFX        equ 56              ; or a lump of lava
LOOSE_SPEED     equ 3

; The test harness pokes this to 0 for scripts written without it.
rolls_enabled:  db BF_ROLLS+BF_CORK

; Every play frame. Waits, like everyone, for traps and calls.
roll_update:
        ld a,(rolls_enabled)
        ld hl,bld_flags
        and (hl)
        ret z
        ld a,(pl_state)
        or a
        ret nz
        ld hl,(roll_timer)
        ld a,h
        or l
        jr z,roll_schedule      ; just come aboard
        dec hl
        ld (roll_timer),hl
        ld a,(roll_dir)
        or a
        jr nz,.leaning
        ld a,(siesta)           ; (none begins in quiet hours: if it comes to 0, another is
        or h                    ; scheduled instead)
        or l
        ret nz
        call rand               ; over we go
        rlca
        ld a,TILEF_BELT_R
        ld b,1                  ; blue: to starboard
        ld c,STR_ROLL_R
        jr c,.lean
        ld a,TILEF_BELT_L
        ld b,5                  ; cyan: to port
        ld c,STR_ROLL_L
.lean:  ld (roll_dir),a
        push bc
        ld a,b
        call roll_picture
        ld hl,sfx_roll
        call sfx_play
        pop bc
        ld hl,roll_seen         ; the first one: what to do about it
        ld a,(hl)
        ld (hl),1
        or a
        ld a,STR_ROLL_HINT
        jr z,.say
        ld a,c
.say:   ld b,a
        call quaking
        ld a,b
        jr z,.said
        cp STR_ROLL_HINT
        ld a,STR_QUAKE_HINT
        jr z,.said
        ld a,STR_QUAKE
.said:  call caption_show
        ld hl,ROLL_LEN
        ld (roll_timer),hl
        ret
.leaning:
        ld a,h
        or l
        jr z,.level
        ld a,l                  ; (ROLL_LEN fits in a byte)
        cp ROLL_AT
        ret nz
        jr roll_loose
.level: call roll_level
        ; fall through

roll_schedule:
        call rand
        and 1
        ld h,a
        call rand_low
        ld de,ROLL_GAP
        add hl,de
        ld (roll_timer),hl
        ret

; A building starts or ends: nothing scheduled, and on an even keel.
roll_reset:
        ld hl,0
        ld (roll_timer),hl
        ld a,l
        ld (roll_seen),a
roll_level:
        xor a
        ld (roll_dir),a
        xor a
        ; fall through

; In: A = border colour. Trashes BC.
roll_picture:
        jp set_border

; Out: NZ if it isn't a ship.
quaking:
        ld a,(bld_flags)
        and BF_CORK
        ret

; At the ski resort, a trap going off is noise enough to start an avalanche: a snowball along
; his floor. In: IX = the trap that just went off.
avalanche_enabled: db BF_SKIS           ; (the test harness pokes 0)

avalanche:
        ld a,(avalanche_enabled)
        ld hl,bld_flags
        and (hl)
        ret z
        ld a,(ix+HZ_TYPE)
        cp HZ_EVIDENCE          ; picking things up is quiet
        ret nc
        call rand               ; from either side
        ld b,a
        ld a,SNOW_GFX
        call loose_start
        ld a,(pj_on)
        or a
        ret z
        ld hl,sfx_roll
        call sfx_play
        ld a,STR_AVALANCHE
        jp caption_show

; Something comes loose at the high side, on his floor, if nothing is flying already.
roll_loose:
        ld a,(roll_dir)
        ld b,a
        call quaking
        ld a,LOOSE_GFX
        jr z,loose_start
        ld a,ROCK_GFX
loose_start:                    ; A = what: its sprite; B bit 7: from the right
        ld (loose_what),a
        call on_floor           ; he's on the stairs, a ladder, or in the air: missed him
        ld hl,pl_jump
        or (hl)
        ld hl,pj_on
        or (hl)
        ret nz
        ld a,(pl_y)             ; at the feet
        inc a
        ld (pj_row),a
        ld d,a
        ld e,0
        ld c,1
        bit 7,b                 ; (TILEF_BELT_L is)
        jr z,.find
        ld e,MAP_W-1
        ld c,-1
.find:  call flags_at           ; in from the wall, if there is one
        and TILEF_SOLID
        jr z,.start
        ld a,e
        add a,c
        ld e,a
        cp MAP_W
        jr c,.find
        ret
.start: ld a,e                  ; (not out of thin air under his nose)
        ld hl,pl_x
        sub (hl)
        add a,4
        cp 9
        ret c
        ld a,e
        ld (pj_x),a
        ld a,c
        ld (pj_dx),a
        ld a,(loose_what)
        ld (pj_gfx),a
        ld a,LOOSE_SPEED
        ld (pj_speed),a
        ld (pj_wait),a
        ld a,1
        ld (pj_on),a
        jp pj_enter
