# 2026-12-29-gettysburg-scene-i1

Gettysburg Scene I.1, Lee at Cashtown, July 1 10:00 to 14:30, as a production.
Built by `skins/gettysburg/scene_i1.py` from the stage 5 reference world. Every room, piece of equipment
and NPC is Sim; Lee's seat is held by the historical replay lines.

Tape: 52 lines, tip `2e1dd88ee2ce2a84`.

| Line kind | Count |
|---|---:|
| close | 1 |
| enter | 2 |
| gloss | 3 |
| moment | 10 |
| note | 5 |
| npc | 3 |
| open | 1 |
| order | 3 |
| prediction | 7 |
| score | 7 |
| view | 10 |

| Room | Lines kept there |
|---|---:|
| `cs/hq/cashtown` | 9 |
| `cs/lee/map` | 3 |
| `cs/lee/tray` | 3 |
| `cs/ridge/west-of-town` | 4 |
| `cs/road/chambersburg-pike` | 4 |
| `stage/director` | 29 |

Lee's map and tray are places he carries (cs/lee/map, cs/lee/tray, the web UI's addresses): what is said
into them goes with him. He also remembers what he saw in a room after he leaves it; each view lists the
talk of the rooms he is in (shown) and the rest he remembers (carried). The Narrator (tutor) walks the seat through the map and tray at the
start; the staff officer (shopkeeper) answers Lee's order to the staff, and only that. The couriers
(fixtures) are not handed a message in this scene, so they stay silent.

Not modelled yet: the courier system, the sound log, dice, and any NPC voice beyond the placeholder words.
