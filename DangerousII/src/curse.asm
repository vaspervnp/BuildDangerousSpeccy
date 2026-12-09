; ---------------------------------------------------------------- the Pharaoh's curse
; In a tomb (building file: curse), every 25-45 s, for 6 s, left is right and right is left;
; the walls turn magenta meanwhile. Reading what it says on one of the Pharaoh's old traps
; (HZ_OLD) brings it on at once, for 10 s: the traps are safe, the small print isn't.

CURSE_GAP       equ 1250            ; frames between curses, plus up to 1023
CURSE_LEN       equ 300
CURSE_OLD       equ 500
INK_CURSE       equ #43            ; bright magenta walls

; The test harness pokes this to 0 for scripts written without it.
curse_enabled:  db BF_CURSE

; Every play frame, before the player. Waits, like everyone, for traps and calls.
curse_update:
        ld a,(curse_enabled)
        ld hl,bld_flags
        and (hl)
        ret z
        ld a,(pl_state)
        or a
        ret nz
        ld hl,(curse_timer)
        ld a,h
        or l
        jr z,curse_schedule     ; just arrived
        dec hl
        ld (curse_timer),hl
        ld a,(curse_on)
        or a
        jr nz,curse_cursed
        ld a,h
        or l
        ret nz
        ld hl,CURSE_LEN
        ; fall through

; In: HL = for how many frames. Trashes AF,BC,DE,HL.
curse_start:
        ld (curse_timer),hl
        ld a,(curse_on)
        or a
        jr nz,.say              ; already: but longer now
        inc a
        ld (curse_on),a
        ld hl,bld_attr
        ld a,(hl)
        ld (curse_ink),a
        ld (hl),INK_CURSE
        call palette_normal
.say:   ld hl,sfx_curse
        call sfx_play
        ld a,STR_CURSE
        jp caption_show

curse_cursed:
        ld a,h
        or l
        jr z,.over
        ld hl,keys              ; (both at once are the same either way)
        ld a,(hl)
        and KEY_LEFT+KEY_RIGHT
        ret z
        cp KEY_LEFT+KEY_RIGHT
        ret z
        ld a,(hl)
        xor KEY_LEFT+KEY_RIGHT
        ld (hl),a
        ret
.over:  call curse_lift
        ld a,STR_CURSE_OVER
        call caption_show
        ; fall through

curse_schedule:
        call rand
        and 3
        ld h,a
        call rand_low
        ld de,CURSE_GAP
        add hl,de
        ld (curse_timer),hl
        ret

; A building starts or ends: not cursed, nothing scheduled.
curse_reset:
        ld hl,0
        ld (curse_timer),hl
        ld hl,curse_on
        ld a,(hl)
        or a
        ret z
        ; fall through

curse_lift:
        xor a
        ld (curse_on),a
        ld a,(curse_ink)
        ld (bld_attr),a
        jp palette_normal
