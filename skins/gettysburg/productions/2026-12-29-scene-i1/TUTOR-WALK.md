# A walk through 2026-12-29-gettysburg-scene-i1

You are in the seat `lee`, held by script. You may see what is said in the room you are in and in the places you carry, openly or to you.

## 1. Army of Northern Virginia headquarters, Cashtown

Address `cs/hq/cashtown`. Fed by: Sim. Exits: east to `cs/road/chambersburg-pike`.

- **courier_1**, a fixture (speaks only when someone uses it or speaks to it; no memory): Carries one message when handed it, along the pike, at the courier system's pace.
- **courier_2**, a fixture (speaks only when someone uses it or speaks to it; no memory): Carries one message when handed it.
- **narrator**, a tutor (walks a greenhorn, agent or person, through the rooms and their manuals until they can work alone): Guides a visitor new to the game through the headquarters: what the map and the tray are for and how to read them. Answers with a source or says unknown (D4).
- **staff_officer**, a shopkeeper (answers in its room and knows its regular clients; never leaves, never starts): Holds the post when Lee rides out. Knows the couriers who come and go; forwards messages east along the pike and never acts (Stage 3 default [A]). A fiction device, no historical person.

Said in this room, that you may see:

- Jul1 10:00:00, lee: Lee, 3 aides, 2 couriers, mounted, at the Cashtown post
- Jul1 12:30:00, lee: (Replay) Lee and 2 aides east on the Chambersburg Pike; staff and 1 courier hold the post
- Jul1 12:30:00, lee: (Replay) Lee to staff: forward messages east along the pike
- Jul1 12:30:00, staff_officer: Understood, sir. Anything addressed to Cashtown goes east along the pike after you; the post holds.

## 2. Lee's paper map

Address `cs/lee/map`. Fed by: Sim. Exits: none. You carry it with you.

Holds only what was reported to you, each mark with who sent it and when it was observed. It goes where you go, and so does what was said into it.

Said in this room, that you may see:

- Jul1 10:00:00, narrator: This is Lee's paper map. Holds only what was reported to you, each mark with who sent it and when it was observed. It goes where you go, and so does what was said into it.
- Jul1 10:00:00, report: Lee's map holds a scout's report: "Union army north of the Potomac", observed Jun 28
- Jul1 10:00:00, report: Lee's map holds Hill's report: "Union horsemen at Gettysburg", observed Jun 30, with the judgement "militia or cavalry at most"

## 3. Lee's tray

Address `cs/lee/tray`. Fed by: Sim. Exits: none. You carry it with you.

Standing orders and the choices waiting on the commander, newest on top. An order with a condition expires when the condition is met.

Said in this room, that you may see:

- Jul1 10:00:00, narrator: This is Lee's tray. Standing orders and the choices waiting on the commander, newest on top. An order with a condition expires when the condition is met.
- Jul1 10:00:00, lee: Lee to his corps commanders, standing: no general engagement. Condition: until the army is concentrated
- Jul1 12:30:00, lee: Slot. Lee's choice: stay, ride east, or send an aide forward. Free play: the visitor fills it. Historical replay: "Lee rides east" at the sourced departure time

## 4. The Chambersburg Pike, Cashtown to Gettysburg

Address `cs/road/chambersburg-pike`. Fed by: Sim. Exits: east to `cs/ridge/west-of-town`, west to `cs/hq/cashtown`.

Said in this room, that you may see:

- Jul1 12:30:00, lee: Lee and two aides ride out onto the pike

## 5. The ridge west of the town

Address `cs/ridge/west-of-town`. Fed by: Sim. Exits: west to `cs/road/chambersburg-pike`.

Said in this room, that you may see:

- Jul1 13:51:53, lee: lee_party arrives at 7000 yd
- Jul1 14:00:00, lee: (Replay) Lee at his sourced position on the ridge west of the town

