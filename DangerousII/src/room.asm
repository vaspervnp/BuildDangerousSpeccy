; ---------------------------------------------------------------- room
; The room map mirrors the screen: 32x24 cells. Row 0 is the HUD band, rows 1-23 the
; room. Its data (zxgfx.py load_room): a length, that many bytes - its hazard list
; (hazards.asm), then who walks about in it - and its tiles, packed (ZX0). Cells holding a
; hazard have bit 7 set. Hazard states are written back into the data, so a room remembers
; what was disarmed when it is loaded again.

MAP_W           equ 32
MAP_H           equ 24
HUD_ROWS        equ 1

; In: HL = room data. The HUD rows of the map are left alone (the HUD owns them).
room_load:
        ld c,(hl)
        ld b,0
        inc hl
        ld (room_hazards),hl
        add hl,bc
        ld de,room_map+MAP_W*HUD_ROWS
        call unpack
        ld hl,(room_hazards)
        ld b,(hl)
        inc hl
        ld a,b
        or a
        ret z
.mark:  ld e,(hl)               ; x
        inc hl
        ld d,(hl)               ; row
        inc hl
        inc hl
        inc hl
        push hl
        call map_addr
        set 7,(hl)
        pop hl
        djnz .mark
        ret

room_draw:
        ld d,0
        ld b,MAP_H
        jp rows_restore

; In: D=row, E=col. Out: HL = &room_map[row][col]. Preserves DE; trashes A.
map_addr:
        push de
        ld l,d
        ld h,0
        add hl,hl
        ld de,row_map
        add hl,de
        ld a,(hl)
        inc hl
        ld h,(hl)
        ld l,a
        pop de
        ld a,e
        add a,l
        ld l,a
        ret nc
        inc h
        ret

; In: D=row, E=col. Out: A = tile flags. Anything outside the play area (HUD rows, past
; the bottom, left of column 0, right of column 31) is solid. Preserves BC,DE; trashes HL.
flags_at:
        ld a,d
        cp MAP_H
        jr nc,.solid
        cp HUD_ROWS
        jr c,.solid
        ld a,e
        cp MAP_W
        jr nc,.solid
        call map_addr
        ld a,(hl)
        and #7f
        ld hl,tile_flags
        add a,l
        ld l,a
        adc a,h
        sub l
        ld h,a
        ld a,(hl)
        ret
.solid: ld a,TILEF_SOLID
        ret

; Two cells side by side. In: D=row, E=col. Out: B = flags(col), A = flags(col+1).
; Preserves C,DE.
flags_pair:
        call flags_at
        ld b,a
        inc e
        call flags_at
        dec e
        ret

; Two cells stacked. In: D=row, E=col. Out: A = flags(row,col) | flags(row+1,col).
; Preserves C,DE; trashes B.
flags_col:
        call flags_at
        ld b,a
        inc d
        call flags_at
        dec d
        or b
        ret

row_map:
rowi = 0
        repeat MAP_H
        dw room_map + rowi*MAP_W
rowi = rowi + 1
        rend

; Einar Saukas's ZX0 "standard" unpacker (v2). HL = packed, DE = where to. Trashes all but IX.
unpack:
        ld bc,#ffff                 ; the first "last offset": 1
        push bc
        inc bc
        ld a,#80
.literals:
        call .elias
        ldir
        add a,a
        jr c,.new_offset
        call .elias
.copy:  ex (sp),hl
        push hl
        add hl,de
        ldir
        pop hl
        ex (sp),hl
        add a,a
        jr nc,.literals
.new_offset:
        pop bc
        ld c,#fe
        call .elias_loop
        inc c
        ret z                       ; the end
        ld b,c
        ld c,(hl)
        inc hl
        rr b
        rr c
        push bc
        ld bc,1
        call nc,.elias_backtrack
        inc bc
        jr .copy
.elias: inc c
.elias_loop:
        add a,a
        jr nz,.elias_skip
        ld a,(hl)
        inc hl
        rla
.elias_skip:
        ret c
.elias_backtrack:
        add a,a
        rl c
        rl b
        jr .elias_loop
