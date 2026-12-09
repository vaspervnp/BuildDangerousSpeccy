; ---------------------------------------------------------------- Tasha
; She is on holiday too, and she wanders: every ten seconds or so she goes through to a
; neighbouring room, at random. A second and a half before she walks in on Thanos he hears
; her flip-flops. While she is there she paces one floor (room data: after the worker).
;
; She must not see him working. If she does as he sets a trap off - on his storey, and
; either facing his way or right next to him - then once he is back on his feet she says
; so, and it costs him a hat. Unless he has an alibi: an ice cream picked up somewhere
; (HZ_ALIBI). Then she thinks he's having fun, and the ice cream is spent. Behind her back,
; on another floor, or while she is elsewhere, he can work in peace.
;
; The same machinery (vig_after: what is said when the trap is over, and what it costs)
; serves the siesta: a trap then wakes the whole place up (siesta.asm).

TS_STAY         equ 400         ; frames in a room, plus up to 255
TS_WARN         equ 75          ; flip-flop frames before she appears
TS_FLIP         equ 15          ; frames per flip, or flop
TS_PACE         equ 10          ; frames per step
TS_ANGRY        equ 60          ; frames she stands and fumes
CAUGHT_COST     equ 2           ; energy units: a hat
CAUGHT_COUNT    equ 3
CAUGHT_BORDER   equ 10
AF_TASHA_ANGRY  equ AF_PEOPLE+17
AF_TASHA_R      equ AF_PEOPLE+18 ; walking right (a pair), then left
AF_TASHA_L      equ AF_PEOPLE+20
NO_AFTER        equ #ff         ; vig_after: nothing to say

; The test harness pokes this to 0 for scripts written without her.
tasha_enabled:  db 1

caught_lines:
        db STR_CAUGHT1, STR_CAUGHT2, STR_CAUGHT3

; The inspection starts: she's in the last room, for a while.
tasha_reset:
        xor a
        ld (ts_on),a
        ld (ts_arrive),a
        ld (ts_pose),a
        ld (ts_summoned),a
        ld (ts_seen),a
        ld (alibi),a
        ld a,NO_AFTER
        ld (vig_after),a
        ld a,(bld_rooms)
        dec a
        ld (ts_room),a
        ; fall through

; How long until she moves on.
tasha_stay:
        call rand
        ld l,a
        ld h,0
        ld de,TS_STAY
        add hl,de
        ld (ts_timer),hl
        ret

; After a room is drawn: is she in it?
tasha_init:
        xor a
        ld (ts_on),a
        ld (ts_arrive),a
        ld (ts_pose),a
        ld a,(tasha_enabled)
        or a
        ret z
        ld a,(ts_room)
        ld hl,cur_room
        cp (hl)
        ret nz
        ; fall through

; She's here: put her on her floor, at the end further from Thanos.
tasha_appear:
        ld hl,(room_hazards)    ; room data: past the hazards, the nephew, the worker
        ld a,(hl)
        add a,a
        add a,a
        inc a
        ld e,a
        ld d,0
        add hl,de
        ld b,2
.slot:  ld a,(hl)
        or a
        jr z,.own
        ld e,4
        add hl,de
.own:   inc hl
        djnz .slot
        ld a,(hl)
        or a
        ret z                   ; nowhere in this room for her to walk
        ld (ts_on),a
        inc hl
        ld de,ts_x              ; ts_x, ts_y, ts_min, ts_max
        ld bc,4
        ldir
        ld a,(pl_x)
        ld hl,(ts_min)          ; L = min, H = max
        cp MAP_W/2
        ld a,l                  ; he's on the right: her left end, facing right
        ld b,0
        jr nc,.end
        ld a,h
        inc b
.end:   ld (ts_x),a
        ld a,b
        ld (ts_dir),a
        xor a
        ld (ts_anim),a
        ld a,TS_PACE
        ld (ts_step),a
        ld hl,ts_summoned       ; she came because of a selfie?
        ld a,(hl)
        ld (hl),0
        or a
        ld a,STR_TASHA_SELFIE
        jr nz,.say
        ld hl,ts_seen           ; the first time in each building: who that is
        ld a,(hl)
        ld (hl),1
        or a
        jr nz,tasha_draw
        ld a,STR_TASHA_HERE
.say:   call caption_show
        ; fall through

tasha_draw:
        ld a,(ts_pose)
        or a
        ld a,AF_TASHA_ANGRY
        jr nz,.frame
        ld a,(ts_dir)
        add a,a
        ld hl,ts_anim
        add a,(hl)
        add a,AF_TASHA_R
.frame: call frame_addr
        ld de,(ts_x)
        jp draw_sprite16

; Draw her, and Thanos over her if he's that close.
tasha_overlap:
        call tasha_draw
        ld hl,ts_x
        call near_player
        ret nc
        jp player_draw

; Every play frame, after the player. Everyone waits for calls and vignettes, and she
; sleeps through the siesta.
tasha_update:
        ld a,(tasha_enabled)
        or a
        ret z
        ld a,(pl_state)
        or a
        ret nz
        ld a,(siesta)
        or a
        jr nz,tasha_asleep
        ld a,(ts_on)
        or a
        call nz,tasha_walk
        ld a,(ts_arrive)
        or a
        call nz,tasha_coming
        ld hl,(ts_timer)
        dec hl
        ld (ts_timer),hl
        ld a,h
        or l
        ret nz
        ; fall through

; Off to a neighbouring room, whichever comes up.
tasha_move:
        call tasha_stay
        call tasha_leave
        call rand
        and 3
        ld c,a                  ; C = exit to try first
        ld a,(ts_room)          ; HL = her room's record: dw data, db 4 exits
        ld l,a
        ld h,0
        add hl,hl
        ld e,l
        ld d,h
        add hl,hl
        add hl,de
        ld de,(bld_room_list)
        add hl,de
        inc hl
        inc hl
        ld b,4
.try:   push hl
        ld e,c
        ld d,0
        add hl,de
        ld a,(hl)
        pop hl
        cp NO_EXIT
        jr nz,.go
        ld a,c
        inc a
        and 3
        ld c,a
        djnz .try
        ret                     ; a building of one room: she stays
.go:    ld (ts_room),a
        ld hl,cur_room
        cp (hl)
        ret nz
tasha_warn:
        ld a,TS_WARN
        ld (ts_arrive),a
        ret

tasha_asleep:                    ; just don't let Thanos rub her out
        ld a,(ts_on)
        or a
        ret z
        ld hl,ts_x
        call near_player
        ret nc
        jp tasha_overlap

; If she's on the screen, take her off it.
tasha_leave:
        ld hl,ts_on
        ld a,(hl)
        or a
        ret z
        ld (hl),0
        ld de,(ts_x)
        call restore_2x2
        jp player_draw

; Bambis has put a selfie online (nephew.asm): she knows where he is.
tasha_summon:
        ld a,(ts_on)
        ld hl,ts_arrive
        or (hl)
        ret nz                  ; already here, or on her way
        ld a,(cur_room)
        ld (ts_room),a
        ld a,1
        ld (ts_summoned),a
        call tasha_stay
        jr tasha_warn

; Flip, flop...
tasha_coming:
        ld hl,ts_arrive
        dec (hl)
        ld a,(hl)
        jp z,tasha_appear
.mod:   sub TS_FLIP
        ret c
        jr nz,.mod
        ld hl,sfx_flip
        ld a,(ts_anim)
        xor 1
        ld (ts_anim),a
        jr z,.play
        ld hl,sfx_flop
.play:  jp sfx_play_b

; A step along her floor every TS_PACE frames, round again at either end.
tasha_walk:
        ld hl,ts_pose           ; fuming: not just now
        ld a,(hl)
        or a
        jr z,.step
        dec (hl)
        ret nz
        jr .moved
.step:  ld hl,ts_x              ; close to Thanos, redraws wipe each other: draw both
        call near_player
        call c,tasha_overlap
        ld hl,ts_step
        dec (hl)
        ret nz
        ld (hl),TS_PACE
        ld de,(ts_x)
        call restore_2x2
        ld a,(ts_dir)
        or a
        ld a,(ts_x)
        jr nz,.left
        ld hl,ts_max
        cp (hl)
        jr nc,.turn
        inc a
        jr .set
.left:  ld hl,ts_min
        cp (hl)
        jr z,.turn
        jr c,.turn
        dec a
.set:   ld (ts_x),a
        ld hl,ts_anim
        ld a,(hl)
        xor 1
        ld (hl),a
        jp tasha_overlap
.turn:  ld hl,ts_dir
        ld a,(hl)
        xor 1
        ld (hl),a
        jp tasha_overlap
.moved: ld de,(ts_x)
        call restore_2x2
        jp tasha_overlap

; Out: carry if she can see Thanos. Trashes AF,HL.
tasha_sees:
        ld a,(ts_on)
        or a
        ret z
        ld a,(ts_y)             ; on her storey, up to a few steps up its stairs
        ld hl,pl_y
        sub (hl)
        cp 5
        ret nc
        ld a,(pl_x)
        ld hl,ts_x
        sub (hl)                ; A = how far to her right he is, signed
        add a,2
        cp 5
        ret c                   ; right next to her
        ld hl,ts_dir
        rlca                    ; carry: he's to her left
        ld a,0
        rla                     ; 1 left, 0 right: her way of putting it
        cp (hl)
        scf
        ret z
        or a
        ret

; A trap is going off (vig_start). In: A = its type. Works out what will be said about it
; afterwards. Trashes AF,BC,DE,HL.
work_noticed:
        cp HZ_SHARE             ; a free gift: one ice cream
        jr z,.gift
        cp HZ_EVIDENCE          ; picking things up isn't work
        ret nc
        ld a,(siesta)
        or a
        jr nz,.woke
        call tasha_sees
        ret nc
        ld hl,alibi
        ld a,(hl)
        or a
        jr z,.caught
        dec (hl)
        call hud_draw_alibi
        xor a
        ld (vig_cost),a
        ld hl,alibi_line        ; two ways of putting it, in turn
        ld a,(hl)
        xor 1
        ld (hl),a
        ld a,STR_ALIBI1
        jr nz,.after
        ld a,STR_ALIBI2
        jr .after
.caught:
        ld a,(caught_line)
        ld c,a
        inc a
        cp CAUGHT_COUNT
        jr c,.line
        xor a
.line:  ld (caught_line),a
        ld b,0
        ld hl,caught_lines
        add hl,bc
        ld b,(hl)
        jr .cost
.gift:  xor a
        ld (vig_cost),a
        ld a,STR_SHARE_GIFT
        jr .after
.woke:  call siesta_over
        ld b,STR_SIESTA_WOKE
.cost:  ld a,CAUGHT_COST
        ld (vig_cost),a
        ld a,b
.after: ld (vig_after),a
        ret

; The trap is over (vig_update): whatever there is to say about it.
work_outcome:
        ld hl,vig_after
        ld a,(hl)
        cp NO_AFTER
        ret z
        ld (hl),NO_AFTER
        call caption_show
        ld a,(vig_cost)
        or a
        ret z
        ld b,a
        call energy_lose
        ld hl,sfx_scold
        call sfx_play
        ld a,BORDER_HIT
        call set_border
        ld a,CAUGHT_BORDER
        ld (border_timer),a
        ld a,(ts_on)
        or a
        ret z
        ld a,TS_ANGRY
        ld (ts_pose),a
        ld de,(ts_x)
        call restore_2x2
        jp tasha_overlap
