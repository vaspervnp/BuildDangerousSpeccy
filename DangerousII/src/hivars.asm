; ---------------------------------------------------------------- more variables
; Over the IM 2 table, in what is left of the top page (main.asm): zeroed at start too.

caption_buf:    defs TEXT_MAX+1 ; what the caption says (hud.asm)
ink_pad:        defs 36         ; a sprite's lines, a blank one above and below (video.asm)
frame_buf:      defs 64         ; ... with their mask
pairs_at:       defs 2          ; text_pairs_* of the language being unpacked (text.asm)
text_buf:       defs TEXT_MAX+1 ; any other string (text.asm get_string)
