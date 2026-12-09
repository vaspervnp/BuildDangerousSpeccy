; ---------------------------------------------------------------- the conga line
; Where there's a conga (building file: conga), every 12-17 s drums start up, and a second
; and a half later three dancers come along Thanos's floor, from the side he's furthest
; from, and out at the other. If they catch him he goes where they go: to the end of the
; floor, and into the next room if there is one (PS_CONGA). A jump takes him over them, and
; on the stairs he's out of their way. They only dance where the floor goes all the way.
;
; At the ski resort (building file: skis) it's Mrs Eternia instead, on her own and a good deal
; faster. She trips him up with her stick as she goes by: half a hat. She doesn't stop.

CONGA_GAP       equ 600             ; frames between congas, plus up to 255
CONGA_WARN      equ 75              ; drums before they appear
CONGA_DRUM      equ 8               ; frames between drumbeats then
CONGA_PACE      equ 6               ; frames per step
SKIS_PACE       equ 2               ; Mrs Eternia's
CONGA_LEN       equ 3

CG_COMING       equ 1               ; cg_on
CG_DANCING      equ 2

; The test harness pokes this to 0 for scripts written without it.
conga_enabled:  db BF_CONGA+BF_SKIS

; The last dancer first: pairs of frames
conga_frames:
        db AF_GRANDMA, AF_MAN, AF_WORKER

; A building starts: none scheduled.
conga_reset:
        ld hl,0
        ld (cg_timer),hl
        xor a
        ld (cg_on),a
        ret

; After a room is drawn: whatever was dancing in the last one isn't here.
conga_init:
        ld hl,cg_on
        ld a,(hl)
        ld (hl),0
        or a
        ret z
        ; fall through

conga_schedule:
        call rand
        ld l,a
        ld h,0
        ld a,h
        ld (cg_on),a
        ld de,CONGA_GAP
        add hl,de
        ld (cg_timer),hl
        ret

; Every play frame. Waits for traps and calls; in the siesta they doze off mid-step.
conga_update:
        ld a,(conga_enabled)
        ld hl,bld_flags
        and (hl)
        ret z
        ld a,(pl_state)
        ld hl,siesta
        or (hl)
        ret nz
        ld a,(cg_on)
        cp CG_DANCING
        jr z,conga_dance
        or a
        jr nz,.coming
        ld hl,(cg_timer)
        ld a,h
        or l
        jr z,conga_schedule     ; just arrived
        dec hl
        ld (cg_timer),hl
        ld a,h
        or l
        ret nz
        call conga_floor
        jr nc,conga_schedule
        ld a,CG_COMING
        ld (cg_on),a
        ld a,CONGA_WARN
        ld (cg_step),a
        call skis_here
        ld a,STR_CONGA
        jr z,.who
        ld a,STR_SKIS
.who:   jp caption_show
.coming:
        ld hl,cg_step
        dec (hl)
        jr z,.start
        ld a,(hl)
        and CONGA_DRUM-1
        ret nz
        jp conga_beat
.start: inc (hl)                ; the first step next frame
        ld a,CG_DANCING
        ld (cg_on),a
        xor a
        ld (cg_tripped),a
        ld hl,(cg_min)          ; L = min, H = max
        ld a,(pl_x)
        cp MAP_W/2
        ld b,1
        dec l
        ld a,l
        jr nc,.from             ; he's on the right: from the left
        ld b,-1
        inc h
        ld a,h
.from:  ld (cg_x),a
        ld a,b
        ld (cg_dx),a
        ret

conga_dance:
        xor a                   ; got him?
        ld (cg_hit),a
        ld a,(pl_y)
        ld hl,cg_y
        sub (hl)
        ld hl,pl_jump
        or (hl)
        jr nz,.missed
        ld hl,conga_touch
        call conga_each
        ld a,(cg_hit)
        or a
        jr z,.missed
        call skis_here
        jr z,conga_caught
        ld hl,cg_tripped        ; once a run
        ld a,(hl)
        ld (hl),1
        or a
        call z,skis_trip
.missed:
        ld hl,cg_step
        dec (hl)
        ret nz
        call skis_here
        ld (hl),CONGA_PACE
        jr z,.pace
        ld (hl),SKIS_PACE
.pace:  call conga_move
        jp z,conga_schedule     ; off they've gone
        jp player_draw

; Out: NZ if it's Mrs Eternia. Preserves HL.
skis_here:
        ld a,(bld_flags)
        and BF_SKIS
        ret

skis_trip:
        call pl_hurt
        ld a,STR_SKIS_HIT
        jp caption_show

conga_caught:
        call sense_hide
        ld a,PS_CONGA
        ld (pl_state),a
        xor a
        ld (pl_duck),a
        ld (pl_climb),a
        ld hl,cg_line           ; two ways of putting it, in turn
        ld a,(hl)
        xor 1
        ld (hl),a
        ld a,STR_CONGA_IN1
        jr nz,.say
        ld a,STR_CONGA_IN2
.say:   jp caption_show

; PS_CONGA, from player_update: he goes where they go.
conga_ride:
        ld hl,cg_step
        dec (hl)
        ret nz
        ld (hl),CONGA_PACE
        ld de,(pl_x)
        call restore_2x2
        call conga_move
        ld a,(cg_dx)
        ld b,a
        rlca
        and 1
        ld (pl_dir),a
        ld a,(pl_anim)
        xor 1
        ld (pl_anim),a
        ld a,(pl_x)
        add a,b
        ld e,a
        call conga_inside
        jr c,.out
        ld a,e
        ld (pl_x),a
        jp player_draw
.out:   xor a                   ; the end of the floor: PS_WALK
        ld (pl_state),a
        ld hl,cur_exits+EXIT_LEFT
        ld c,MAP_W-2
        bit 7,b
        jr nz,.exit
        inc hl                  ; EXIT_RIGHT
        ld c,0
.exit:  ld b,(hl)
        inc b
        jr z,.wall
        dec b
        ld a,c
        ld (pl_x),a
        jp enter_neighbour
.wall:  ld hl,conga_erase       ; they let go of him, and that's that
        call conga_each
        call conga_schedule
        jp player_draw

; Everyone a step on. Out: Z if none of them is on the screen any more.
conga_move:
        ld hl,conga_erase
        call conga_each
        ld a,(cg_dx)
        ld hl,cg_x
        add a,(hl)
        ld (hl),a
        call conga_beat
        ld hl,conga_draw
        ; fall through

; In: HL = a routine, called for each dancer on the screen with D = row, E = column,
; A = which (1 the last .. CONGA_LEN the leader). It may trash anything. Out: Z if none was.
conga_each:
        ld (.call+1),hl
        ld a,(cg_x)
        ld e,a
        call skis_here
        ld bc,CONGA_LEN*256     ; C = how many
        jr z,.one
        ld b,1
.one:   call conga_inside
        jr c,.off
        inc c
        push bc
        push de
        ld a,(cg_y)
        ld d,a
        ld a,b
.call:  call 0
        pop de
        pop bc
.off:   ld a,(cg_dx)            ; the one behind
        add a,a
        ld d,a
        ld a,e
        sub d
        ld e,a
        djnz .one
        ld a,c
        or a
        ret

; In: E = column (it may be off either side). Out: carry if not within cg_min..cg_max.
; Trashes AF,D,HL.
conga_inside:
        ld hl,cg_min
        ld a,e
        sub (hl)
        ld d,a
        ld a,(cg_max)
        sub (hl)
        cp d
        ret

conga_erase     equ restore_2x2

conga_draw:
        push de
        ld b,a
        call skis_here
        ld a,b
        jr z,.dancer
        ld a,(cg_dx)            ; to the right, or the left
        rlca
        and 1
        add a,AF_ETERNIA
        jr .frame
.dancer:
        ld e,a
        ld d,0
        ld hl,conga_frames-1
        add hl,de
        ld a,(cg_beat)
        and 1
        add a,(hl)
.frame: call frame_addr
        pop de
        jp draw_sprite16

conga_touch:
        ld a,(pl_x)
        sub e
        inc a
        cp 3
        ret nc
        ld a,1
        ld (cg_hit),a
        ret

; One, two, three, hey! Or swish.
conga_beat:
        call skis_here
        ld hl,sfx_skis
        jr nz,.play
        ld hl,cg_beat
        inc (hl)
        ld a,(hl)
        and 3
        ld hl,sfx_hey
        jr z,.play
        ld hl,sfx_drum
.play:  jp sfx_play_b

; Out: carry if there can be a conga on the floor he's standing on: it must go all the way
; across. Sets cg_y, cg_min and cg_max for it.
conga_floor:
        call on_floor
        ld hl,pl_jump
        or (hl)
        ret nz                  ; (carry clear)
        ld hl,(cur_exits)       ; left and right: a room, or the wall
        ld de,(MAP_W-2)*256
        inc l
        jr nz,.left
        inc e
.left:  inc h
        jr nz,.right
        dec d
.right: ld (cg_min),de          ; and cg_max
        ld a,(pl_y)
        ld (cg_y),a
        ld d,a
.col:   call flags_col          ; room for them...
        and TILEF_SOLID
        ret nz
        inc d
        inc d
        call flags_at           ; ...and something under their feet
        dec d
        dec d
        or a
        ret z
        inc e
        ld a,(cg_max)
        inc a
        cp e
        jr nc,.col
        scf
        ret
