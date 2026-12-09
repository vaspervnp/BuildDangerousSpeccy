; ---------------------------------------------------------------- the finale
; The last stop has no door: the way out is the champagne cork in the crater (HZ_CORK). Sat on
; and set off, once every postcard has gone, it takes him round the world: past all six stops,
; backwards, in time for his own wedding. Then the twist, and how it ends for Don Mustachio:
; with the policies found (evidence), or not. Not one Miss on the whole trip, and Thanos dances.
;
; It is a chain of outdoor scenes (scene.asm), all GS_OUTRO, counted by fin_step: 1 to FIN_TOUR
; the tour, then FIN_VOWS, FIN_AFTER, FIN_DANCE. Fire hurries them along instead of skipping
; them. Their words are the second page of strings.txt (str_page).

FIN_TOUR        equ 6               ; campaign_main's stops
FIN_VOWS        equ 7
FIN_AFTER       equ 8
FIN_DANCE       equ 9

AF_RIDE         equ AF_VIGNETTE+VF_RIDE
AF_BARE         equ AF_PEOPLE+24    ; Don Mustachio, as he was before: idle, talking
AF_MOUSTACHE    equ AF_PEOPLE+26    ; his moustache, on the wing
AF_SINGED       equ AF_VIGNETTE+VF_FIRE_C

GROOM_X         equ 14
BRIDE_X         equ 11
FIN_READ        equ 75              ; frames to read a line, once it's typed

; What's said about each stop as he goes by: the last one first
fin_lines:
        db STR2_FLY6, STR2_FLY5, STR2_FLY4, STR2_FLY3, STR2_FLY2, STR2_FLY1

fin_fly:
        db SC_SAY, NOBODY, SAY_LINE, 15
        db SC_SFX, 0 : dw sfx_fly
        db SC_SHOW, ACT_THANOS, 30, 12, AF_RIDE
        db SC_WALK, ACT_THANOS, 0, 2
        db SC_HIDE, ACT_THANOS
        db SC_WAIT, 10
        db SC_END

vows_script:
        db SC_SHOW, ACT_CROWD, 0, STREET_Y, AF_ETERNIA
        db SC_SHOW, ACT_TASHA, BRIDE_X, STREET_Y, AF_TASHA_R
        db SC_WAIT, 40
        db SC_SAY, ACT_OWNER, STR2_VOW1, FIN_READ
        db SC_SFX, 0 : dw sfx_fly
        db SC_SHOW, ACT_THANOS, GROOM_X, 8, AF_RIDE
        db SC_WAIT, 5
        db SC_SHOW, ACT_THANOS, GROOM_X, 12, AF_RIDE
        db SC_WAIT, 5
        db SC_SHOW, ACT_THANOS, GROOM_X, 16, AF_RIDE
        db SC_WAIT, 5
        db SC_SHOW, ACT_THANOS, GROOM_X, STREET_Y, AF_SINGED
        db SC_SFX, 0 : dw sfx_thud
        db SC_WAIT, 60
        db SC_SAY, ACT_TASHA, STR2_VOW2, FIN_READ
        db SC_SAY, NOBODY, STR2_VOW3, FIN_READ
        db SC_SAY, ACT_TASHA, STR2_VOW4, FIN_READ
        db SC_SAY, NOBODY, STR2_VOW5, FIN_READ
        db SC_FRAME, ACT_THANOS, AF_THANOS_L
        db SC_SAY, ACT_OWNER, STR2_VOW6, FIN_READ
        db SC_SAY, NOBODY, STR2_VOW7, FIN_READ
        db SC_SFX, 1 : dw sfx_crowd
        db SC_CHEER, 8
        db SC_SAY, ACT_TASHA, STR2_TWIST1, FIN_READ
        db SC_SAY, ACT_TASHA, STR2_TWIST2, FIN_READ
        db SC_SAY, NOBODY, STR2_TWIST3, FIN_READ
        db SC_SAY, ACT_TASHA, STR2_TWIST4, FIN_READ
        db SC_SAY, ACT_TASHA, STR2_TWIST5, FIN_READ
        db SC_SAY, ACT_TASHA, STR2_TWIST6, FIN_READ
        db SC_SAY, ACT_TASHA, STR2_TWIST7, FIN_READ
        db SC_SAY, NOBODY, STR2_TWIST8, FIN_READ
        db SC_SAY, ACT_TASHA, STR2_TWIST9, FIN_READ
        db SC_SAY, ACT_TASHA, STR2_TWIST10, FIN_READ
        db SC_SAY, ACT_TASHA, STR2_TWIST11, FIN_READ
        db SC_CALL : dw music_stop
        db SC_CALL : dw face_show
        db SC_WAIT, 120
        db SC_CALL : dw face_smile
        db SC_SFX, 0 : dw sfx_safe
        db SC_WAIT, 150
        db SC_END

; The policies were found: the wind gets up.
fin_caught:
        db SC_SHOW, ACT_CROWD, 0, STREET_Y, AF_ETERNIA
        db SC_SHOW, ACT_TASHA, BRIDE_X, STREET_Y, AF_TASHA_R
        db SC_SHOW, ACT_THANOS, GROOM_X, STREET_Y, AF_THANOS_R
        db SC_WAIT, 30
        db SC_SAY, NOBODY, STR2_CAUGHT1, FIN_READ
        db SC_SAY, ACT_OWNER, STR2_CAUGHT2, FIN_READ
        db SC_SFX, 1 : dw sfx_fire
        db SC_SAY, NOBODY, STR2_CAUGHT3, 30
        db SC_FRAME, ACT_OWNER, AF_BARE
        db SC_SHOW, ACT_EXTRA, 21, STREET_Y-3, AF_MOUSTACHE
        db SC_WALK, ACT_EXTRA, 30, 5
        db SC_HIDE, ACT_EXTRA
        db SC_SFX, 1 : dw sfx_crowd
        db SC_SAY, NOBODY, STR2_CAUGHT4, FIN_READ
        db SC_SAY, NOBODY, STR2_CAUGHT5, FIN_READ
        db SC_SFX, 1 : dw sfx_skis
        db SC_WALK, ACT_CROWD, 18, 2+WALK_GLIDE
        db SC_SFX, 0 : dw sfx_bonk
        db SC_HIDE, ACT_OWNER
        db SC_WALK, ACT_CROWD, 30, 2+WALK_GLIDE
        db SC_HIDE, ACT_CROWD
        db SC_SAY, NOBODY, STR2_CAUGHT6, FIN_READ
        db SC_SFX, 0 : dw sfx_fanfare
        db SC_CHEER, 10
        db SC_WAIT, 40
        db SC_END

; They weren't: he gets away with it.
fin_away:
        db SC_SHOW, ACT_CROWD, 0, STREET_Y, AF_ETERNIA
        db SC_SHOW, ACT_TASHA, BRIDE_X, STREET_Y, AF_TASHA_R
        db SC_SHOW, ACT_THANOS, GROOM_X, STREET_Y, AF_THANOS_R
        db SC_WAIT, 30
        db SC_SAY, NOBODY, STR2_AWAY1, FIN_READ
        db SC_SFX, 0 : dw sfx_fanfare
        db SC_CHEER, 6
        db SC_SAY, ACT_OWNER, STR2_AWAY2, FIN_READ
        db SC_WALK, ACT_OWNER, 30, 3
        db SC_HIDE, ACT_OWNER
        db SC_SAY, NOBODY, STR2_AWAY3, FIN_READ
        db SC_SAY, NOBODY, STR2_AWAY4, FIN_READ
        db SC_END

dance_script:
        db SC_HIDE, ACT_OWNER
        db SC_SHOW, ACT_TASHA, BRIDE_X, STREET_Y, AF_TASHA_R
        db SC_SHOW, ACT_THANOS, GROOM_X, STREET_Y, AF_THANOS_L
        db SC_SAY, NOBODY, STR2_DANCE1, 20
        db SC_SFX, 0 : dw sfx_jingle
        repeat 6
        db SC_FRAME, ACT_THANOS, AF_THANOS_R
        db SC_WAIT, 16
        db SC_FRAME, ACT_THANOS, AF_THANOS_L
        db SC_WAIT, 16
        rend
        db SC_SAY, NOBODY, STR2_DANCE2, FIN_READ
        db SC_SFX, 1 : dw sfx_crowd
        db SC_CHEER, 8
        db SC_END

; From outcome_start, and from scene_finish as each scene of it ends.
finale_start:
        xor a
        ld (fin_step),a
        ld a,TUNE_VOLCANO       ; from the beginning
        call music_start
finale_next:
        ld hl,fin_step
        inc (hl)
        ld a,(hl)
        cp FIN_VOWS
        jr c,.tour
        ld hl,vows_script
        ld b,TUNE_WEDDING
        jr z,.tune
        ld hl,dance_script
        cp FIN_DANCE
        jr z,.dance
        jr nc,.done
        ld b,TUNE_TITLE
        ld hl,fin_caught
        ld a,(evidence)
        or a
        jr nz,.tune
        ld hl,fin_away
.tune:  push hl
        ld a,b
        call music_start
        pop hl
        jr .play
.dance: ld a,(total_misses)
        or a
        jr z,.play
.done:  xor a
        ld (fin_step),a
        jp results_show

.tour:  ld e,a                  ; 1.. : the last stop, the one before...
        ld d,0
        ld hl,fin_lines-1
        add hl,de
        ld (bld_lines),hl
        ld a,FIN_TOUR
        sub e
        add a,a
        ld e,a
        ld hl,campaign_main+1
        add hl,de
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld hl,fin_fly
        jr .there
.play:  ld de,(bld_ptr)
.there: push hl                 ; the place: DE = its building data
        ld hl,8                 ; (past the header's numbers)
        add hl,de
        ld a,(hl)
        ld (bld_sign),a
        ld de,5
        add hl,de
        ld a,(hl)
        ld (bld_attr),a
        inc hl
        ld e,(hl)
        inc hl
        ld d,(hl)
        ld (bld_outdoor),de
        pop hl
        call scene_start
        ld a,TEXT_PAGE2
        ld (str_page),a
        ld a,(fin_step)         ; the volcano's, from here on: uncorked
        dec a
        jr z,.uncork
        cp FIN_VOWS-1
        ret c
.uncork:
        ld hl,uncorked
.run:   ld d,(hl)
        inc d
        dec d
        ret z
        inc hl
        ld e,(hl)
        inc hl
        ld b,(hl)
        inc hl
        ld c,(hl)
        inc hl
.cell:  push hl
        push bc
        call map_addr
        ld (hl),c
        call draw_cell
        pop bc
        pop hl
        inc e
        djnz .cell
        jr .run

; Where the cork was in its outdoor scene (assets/rooms/outdoor_volcano.txt): row, column, how many, tile; 0
uncorked:
        db 8, 13, 6, TILE_BLACK, 9, 14, 4, TILE_BLACK
        db 10, 14, 4, TILE_LAVA, 11, 14, 4, TILE_LAVA+1, 0

; Out: carry if the scene about to start is a stop on the tour: nobody about.
finale_touring:
        ld a,(fin_step)
        dec a
        cp FIN_TOUR
        ret

; ---------------------------------------------------------------- his face
; His head off the sprite sheet (its top cells: hat and face), every pixel two cells by two.
; For the first time in two games, it changes: one pixel, at the corner of the mouth, upwards.
HEAD_ROWS       equ 8               ; of the sprite
HEAD_TOP        equ 4               ; on the screen
HEAD_COL        equ 0
SMILE_X         equ 10
SMILE_Y         equ 6

face_show:
        call palette_black
        call screen_clear
        ld hl,thanos_gfx
        ld d,HEAD_TOP
.row:   ld e,HEAD_COL
        ld b,2
.byte:  push bc
        ld c,(hl)
        inc hl
        ld b,8
.pixel: sla c
        sbc a,a                 ; #ff where he is, 0 where he isn't
        call big_pixel
        inc e
        inc e
        djnz .pixel
        pop bc
        djnz .byte
        inc d
        inc d
        ld a,d
        cp HEAD_TOP+2*HEAD_ROWS
        jr nz,.row
        jp palette_normal

face_smile:
        ld de,(HEAD_TOP+2*SMILE_Y)*256+HEAD_COL+2*SMILE_X
        xor a
        ; fall through

; In: A = what to fill its lines with, D = row, E = column; in the colour of his face.
; Preserves BC,DE,HL.
big_pixel:
        push hl
        push de
        push bc
        ld c,a
        ld b,2
.cell:  call cell_addr
        push bc
        ld b,8
.line:  ld (hl),c
        inc l
        ld (hl),c
        dec l
        inc h
        djnz .line
        ld a,(thanos_gfx+32)
        call set_attr
        inc e
        ld a,(thanos_gfx+32)
        call set_attr
        dec e
        pop bc
        inc d
        djnz .cell
        pop bc
        pop de
        pop hl
        ret
