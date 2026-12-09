; ---------------------------------------------------------------- siesta
; From the second destination on: every 40-60 s it is quiet hours, for 8 s. The light goes
; low and everyone falls asleep where they stand - entertainers, Don Mustachio, Bambis,
; Tasha - so Thanos can walk straight past them. But set off a trap and he wakes the whole
; place up: that's the end of the siesta, and a hat (tasha.asm work_noticed).
; palette_normal (video.asm) uses the low light while it lasts, so a room change or a phone
; call doesn't end it early.

SIESTA_GAP      equ 2000            ; frames between siestas, plus up to 1023
SIESTA_LEN      equ 400             ; 8 s

; The test harness pokes this: 0 never, 1 from the second destination, 2 everywhere.
siestas_enabled: db 1

; Every play frame, whatever Thanos is doing.
siesta_update:
        ld a,(siestas_enabled)
        or a
        ret z
        dec a
        ld hl,camp_index        ; not at the airport
        or (hl)
        ret z
        ld hl,(siesta_timer)
        ld a,h
        or l
        jr z,siesta_schedule    ; a new building: the first one is still to come
        dec hl
        ld (siesta_timer),hl
        ld a,h
        or l
        ret nz
        ld a,(siesta)           ; time: off to sleep, or up again
        or a
        jr nz,siesta_over
        ld a,(pl_state)         ; not in the middle of a trap or a call: next frame
        or a
        ld hl,1
        jr nz,.set
        ld a,1
        ld (siesta),a
        call palette_normal
        ld hl,sfx_powerdown
        call sfx_play
        ld a,STR_SIESTA
        call caption_show
        ld hl,SIESTA_LEN
.set:   ld (siesta_timer),hl
        ret

; Everybody up.
siesta_over:
        xor a
        ld (siesta),a
        call palette_normal
        ; fall through

siesta_schedule:
        call rand
        and 3
        ld h,a
        call rand_low
        ld de,SIESTA_GAP
        add hl,de
        ld (siesta_timer),hl
        ret

; L = a random byte; keeps H.
rand_low:
        push hl
        call rand
        pop hl
        ld l,a
        ret

; A building starts or ends: everybody awake, nothing scheduled.
siesta_reset:
        xor a
        ld (siesta),a
        ld h,a
        ld l,a
        ld (siesta_timer),hl
        ret
