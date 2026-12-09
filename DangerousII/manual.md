# Relax Dangerous — Manual

*Dangerous II. ZX Spectrum 48K / 128K / +2. REVIVE8BIT – 2026 – VASPER.*

![Title screen](docs/img/en/title.png)

## The story

Inspector Thanos is immortal, and has 4,116 days of holiday he never took. The Council insists.

The same day, his wife Tasha wins a raffle: six destinations, everything paid for, courtesy of **Eternal Rest Tours**. There was one ticket in the draw. She has a single condition: no inspections, no reports, not one signature. Thanos swears to it with his hand on the toaster. The toaster has a fault. He says nothing.

He keeps his word for eleven minutes, as far as the departure lounge. There's a bare wire in the socket, and forty tourists are about to look for somewhere to charge their phones.

The tour belongs to one Don Mustachio, a man who holds on to his moustache when it's windy. At every stop his guests get a welcome drink, and sign for it. By the time the glass is empty they'll be let in, and everything in there is deadly. So Thanos has to find every trap first, set it off, survive it as usual, and make it look like **relaxation**.

He can't sign anything. But nobody said he couldn't send **postcards**.

Immortal. Unimpressed. On holiday.

## Loading

![The loading screen](docs/img/loading.png)

**Spectrum 48K**: rewind the tape and type

    LOAD ""

(**J**, then **SYMBOL SHIFT** + **P** twice), press **ENTER** and then **PLAY**.

**Spectrum 128K / +2**: choose **Tape Loader** from the menu and press **PLAY**.

The loading picture comes in first, then the game, which starts on its own. Loading takes about four and a half minutes. The game is the same on every model. A 128K plays the sound and the music on its sound chip; a 48K plays them on the beeper.

**Emulators**: load `rd.tap` or `rd.tzx` the same way, or open the snapshot `rd48.z80` or `rd128.z80` to start at once.

## Controls

| Action | Keyboard | Kempston joystick |
|---|---|---|
| Start, continue, skip a scene | SPACE | Fire |
| Walk left / right | O / P or the cursor keys ← → | Left / Right |
| Climb stairs and ladders | Q / A or ↑ / ↓ | Up / Down |
| Jump (on a floor) | Q or ↑, with left / right to steer | Up |
| Duck, or hang on (on a floor, hold) | A or ↓ | Down |
| Set off a trap, or pick something up | SPACE (or ENTER, or 0) | Fire |
| Send a postcard from the room | M | Fire 2 |
| Leave (at the exit door) | Q or ↑ | Up |
| Answer the phone | Up / down to choose, SPACE to say it | Up / Down, Fire |
| Pause | H | Fire 1 + Fire 2 together |
| Music off / on | S | |
| English / Greek (on the title screen) | L | |

The cursor keys are CAPS SHIFT + 5, 6, 7, 8; the keys 5 to 8 alone work too, so a cursor (Protek) joystick works with 0 as fire. Most Kempston joysticks have one button: use **M** for the postcards.

On a flight of stairs, left and right follow it up or down. Baggage belts carry you along. Water slides only go one way, and at the hotel one of them goes up.

## How to play

![Tasha has a condition](docs/img/en/intro.png)

Each stop begins outside. Don Mustachio pours the drinks, Tasha has a word, and Thanos goes in for a look around. From then on the glass is emptying.

In every room:

1. **Find the traps.** A **?** blinks over Thanos's head when something is within reach.
2. **Set them off** with SPACE. It's the only way to make them safe. Mind that Tasha isn't watching.
3. **Send a postcard** with M, to tell the office the room is safe.

When a postcard has gone from every room, go to the exit door and press **Q** (or **↑**).

![A postcard from check-in](docs/img/en/postcard.png)

### The screen

Along the top, from left to right:

- **Straw hats**: Tasha's patience. Eight hats; a hat can be half gone. When they're all gone, so is she.
- **A card, and rooms**: the card is written on once you've sent one from this room. Next to it, postcards sent and the number of rooms.
- **× and a number**: Misses so far at this stop.
- **A glass**: the welcome drink, and the seconds left until it's empty.
- **Ice creams**, if you have any: see *Alibis*.
- **Score**.

What people say appears on the line below, typed over the top of the room.

### The twelve traps

![The traps](docs/img/traps.png)

1. **A socket with a bare wire.** Without the wire, it's only a socket.
2. **Eyes behind a grille.** Something lives there.
3. **A porthole with a handle.** Don't let the air in.
4. **A coconut with finger holes.** It isn't a coconut.
5. **A half-folded deckchair.** It means to finish.
6. **A massage mat with spines.**
7. **A sign: NOT A SUITCASE PRESS.**
8. **A smoking sunbed.**
9. **An air conditioner with icicles.**
10. **A boiling cocktail.**
11. **A whistling toilet.** It flushes back.
12. **A slide that goes up.**

Stand by one and press **SPACE**. Traps don't cost Thanos any hats. They cost time: a few seconds while he's being electrocuted, with the glass emptying. Then it's safe, and he has an excuse ready.

![One of twelve excuses](docs/img/en/gag.png)

### Misses

Send a postcard from a room with a trap still live, and that's a **Miss**: two hats and 200 points. There's one postcard per room, so there's no taking it back. The room does count as done, though, and you can leave without setting that trap off. The tourists will find it.

### How a stop ends

- **You leave in time.** Results, bonuses, and on to the next stop. Thanos gets three hats back on the way.
- **The glass is empty, with postcards from at least half the rooms.** Don Mustachio pours another round. No bonuses, but the trip goes on. Not from the last stop, though.
- **The glass is empty, with fewer than that.** The tourists go in. Sent home.
- **You run out of hats.** Tasha goes back to her mother, in room 12, across the hall. Sent home.

## Tasha

![Caught](docs/img/en/caught.png)

She's on holiday too, and wanders from room to room. You'll hear her flip-flops just before she walks in: *flip, flop*.

If she **sees** Thanos set off a trap, it costs him **a hat**. She sees him if he's on her floor and either in front of her, however far off, or right beside her. Behind her back, or on another floor, he can be electrocuted in peace.

### Alibis

An **ice cream** (SPACE to pick it up) is an alibi. The next time she sees a trap go off, she thinks he's enjoying himself, and it costs an ice cream rather than a hat. You can carry several. They melt between stops.

## Who else is here

### Lakis phones

![Lakis, three wrong answers later](docs/img/en/lakis.png)

Lakis is doing Thanos's job back home. He's keen, brave and entirely mortal, and he phones two or three times a stop for advice. Choose an answer with **Q / A** (or **↑ / ↓**) and say it with **SPACE**. Good advice is quick, and worth 50 points. With bad advice, or none, the call drags on, and Lakis wears one more bandage for the rest of the trip.

### Bambis takes a selfie

![Bambis and his followers](docs/img/en/selfie.png)

Don Mustachio's nephew is a travel influencer now, with 13 followers. If he catches Thanos he takes a selfie, which takes time. It's online at once, and his thirteenth follower is Tasha. Here she comes. **Jump over him.**

### The fun team

![Ducking a frisbee](docs/img/en/funteam.png)

They smile all the time. They aren't allowed to stop. When Thanos is on their floor they raise something, then throw it:

- **Beach balls**, and some **frisbees**, at head height: **duck** (hold A or ↓).
- **Flip-flops**, and other **frisbees**, at the feet: **jump** (Q or ↑).

A jump clears either kind. A hit costs **half a hat**.

### Don Mustachio

From the second stop on, he walks one room of each. If he passes a trap you've made safe, and no postcard has left that room yet, he sets it again: *"It's traditional!"* He won't do it with Thanos close by. Send each postcard as soon as its room is safe.

### Siesta

![Quiet hours](docs/img/en/siesta.png)

From the second stop on, every minute or so it's quiet hours, for eight seconds. The lights go low, the music stops and **everyone falls asleep** where they stand. Walk straight past them. But if a trap goes off, the whole place wakes up, and that's **a hat**. Ice cream doesn't help.

## The six stops

### 1. Lower Nowhere Airport

*One flight a year. Delayed.* Four rooms, to learn on. The ferret from Sunny Vale Apartments works in Customs now.

### 2. The *Unsinkable II*

![Something that wasn't screwed down](docs/img/en/barrel.png)

*— What happened to the Unsinkable I? — Bon voyage!* Six rooms. The captain steers from the bar, so every now and then the whole ship **leans**, and Thanos slides with it. The border shows which way: **blue** to starboard (right), **cyan** to port (left). Hold **A** (or **↓**) to hang on. Here comes a barrel: **jump**.

### 3. The All In Hotel

![Caught by the conga](docs/img/en/conga.png)

*Everything is included. Consequences too.* Six rooms. When you hear drums, here comes the **conga line**. Jump it, or get on the stairs: if it catches Thanos, he goes where it goes.

The **free gift** in the parcel isn't a trap, though it feels like one. It's a timeshare presentation: thirteen seconds of it. The gift is an ice cream.

### 4. The Pharaoh's Tomb

![Cursed](docs/img/en/cursed.png)

*Open daily. Curse: except Mondays.* Six rooms. Spikes, boulders and blades set off the **?** but are perfectly safe. Thanos inspected them himself, in 1374 BC, and left a round **T** on the wall. It's the gift shop that's deadly, and the way out is through it.

Now and then the **curse** strikes, and left is right. It lasts six seconds. It's ten if you read the inscription on one of the Pharaoh's traps, so don't.

### 5. The Avalanche

![Mrs Eternia doesn't stop](docs/img/en/skis.png)

*The name is also the timetable.* Six rooms. Tasha's mother, **Mrs Eternia**, skis through, and nobody has ever seen her stop. Jump her, or lose half a hat.

On **ice**, Thanos slides on after he stops walking; **A** (or **↓**) stops him. And every trap is noisy enough to start an **avalanche**: be ready to jump a snowball.

### 6. The Grand Volcano

![The cork](docs/img/en/cork.png)

*Views of the crater. From inside.* Eight rooms, and the vows are at sunset. Earthquakes are like the ship's leaning, with lava for barrels. **Lava** in the floor costs half a hat a hop, so jump over it. The conga is here too.

There's no exit door. Something enormous has been corked, and once every postcard has gone, Thanos knows what to do about it.

Somewhere here Don Mustachio has hidden some papers. Lakis may be able to help, if he's asked nicely.

How it ends depends on the papers. If there wasn't one Miss on the whole trip, there's a little something extra.

## Scoring

| | Points |
|---|---|
| Trap set off and made safe | 50 |
| Ice cream, free gift, old trap read | 50 |
| Postcard from a safe room | 100 |
| Good advice for Lakis | 50 |
| Don Mustachio's papers | 500 |
| Miss | −200 |
| **When you leave a stop in time:** | |
| Drink bonus | 10 per second left |
| Hat bonus | 25 per half hat left |
| Clean sweep (no Misses) | 500 |

The best score of the session is shown on the title screen.

## Tips

- Before you press SPACE, find Tasha. If she's walking away from you, that's your moment.
- Save the ice cream for a trap on her floor.
- If the glass is nearly empty, send what postcards you can: half the rooms will do. Even a Miss counts as a postcard.
- The siesta is for getting about. Let the trap wait eight seconds.
- Stairs are a good place to let things go by: the conga, Mrs Eternia, Bambis.

## Credits

**Relax Dangerous** (Dangerous II) — REVIVE8BIT – 2026 – VASPER. ZX Spectrum version of the Amstrad CPC game.

Music: *Drunken Sailor* and *La Cucaracha*, traditional; *The Blue Danube*, Johann Strauss II; *In the Hall of the Mountain King*, Edvard Grieg; *Bridal Chorus*, Richard Wagner. The rest is our own.
