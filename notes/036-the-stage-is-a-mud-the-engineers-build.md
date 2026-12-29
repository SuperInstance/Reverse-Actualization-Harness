# 036: The stage is a MUD the engineers build

*2026-12-29. Casey's picture of the stage, and what building Scene I.1 in it showed.*

## The picture

> Think of the stage like a team of engineers with a blank-slate MUD, building it out with rooms and addresses connecting them, and embedded tools with instructions on how to use them, and NPCs with varying degrees of autonomy and intelligence: from a simple shopkeeper who knows his clients, to a guard who gets a little bored and chats with people, to a tutor character for guiding a greenhorn agent or human through the system so they align themselves, and leave the conversations in the rooms where they were asked and next to the equipment they are attached to.

That is the operational fiction of [035](035-the-engine-is-an-operational-fiction.md), said as a place to work in. Five laws come out of it, and each already has a home in the fleet:

| Law | What it means | Where it already lives |
|---|---|---|
| **Rooms are addresses** | Every beat happens somewhere with a name; exits connect the names | holodeck-core room graph; bare-metal-plato, where a device is a room; git-native-mud, where a room is a file |
| **Equipment carries its manual** | A tool in a room says how to use it, where it is used | holodeck-core's living manual per room; bare-metal-plato's capability tiles |
| **NPCs stand on an autonomy ladder** | fixture, shopkeeper, guard, tutor, officer: each rung says what the NPC may start on its own | bare-metal-plato's turbo-shell levels; holodeck permissions from Greenhorn to Architect |
| **The tutor is how anyone joins** | A greenhorn, agent or person, is walked through the rooms and their manuals until they work alone | PLATO's TUTOR anchors (plato-os); plato-agent-academy |
| **Talk stays where it was asked** | A conversation is part of the room's state, kept beside the equipment it is about | holodeck-core wall notes and room messages; the stage's tape lines, now with a room |

## The ladder

| Rung | What it may do | Example |
|---|---|---|
| fixture | speaks only when its equipment is used; no memory | a courier who carries one message when handed it |
| shopkeeper | answers in its room and knows its regular clients; never leaves, never starts | the staff officer who holds the post and forwards messages |
| guard | keeps its room, notices who passes, may start small talk; acts only inside its room | a sentry who chats with whoever waits |
| tutor | walks a greenhorn through the rooms and manuals until they can work alone | the Narrator guiding a first-time visitor |
| officer | acts in the fiction on its own judgement, across rooms | no NPC holds it in 0.1 |

A rung is a promise about what the NPC will *start*, not how clever it is. A small model can be a good guard; a large one can be held to fixture.

## Scene I.1, built this way

`skins/gettysburg/scene_i1.py` writes the scene as a production: four rooms (`cs/hq/cashtown`, `cs/road/chambersburg-pike`, `cs/ridge/west-of-town`, `stage/director`), Lee's map and tray as equipment with manuals in the headquarters, four NPCs placed on the ladder (two couriers as fixtures, the staff officer as a shopkeeper, the Narrator as a tutor), and Lee's seat held by the replay lines. The tape has 49 lines, each said in a room, the reports said into the map beside the map, and each one chained to the one before.

What it showed:

- **Talk staying in its room is already the history.** Stage 4's line 13 says messages addressed to Cashtown after Lee leaves wait with staff. In the production that is not a rule anyone enforces: Lee's view on the ridge holds the ridge's lines, and the notes in the headquarters stay there, beside the map.
- **W1 becomes a room rule.** A seat's view is what was said in the room it is in, publicly or to it. `verify()` rebuilds every view and refuses one that shows more or less.
- **The NPCs are placed, not played.** None speaks in this run. That is the next thing to earn, and the ladder says how far each may go when it does.

## The fleet table, read the same way

The cloud and Thor quest loop is already a MUD built this way, without the names:

| MUD | Quest loop |
|---|---|
| Rooms | areas: gettysburg, specs, harness, quilt, paper12 |
| Equipment with manuals | the runner, the checks, the locked suites; `QUESTS.md` is the manual |
| NPCs on the ladder | `script` quests are fixtures; a local model on one area is a shopkeeper; a planner seat (minimax, claude) can be a tutor |
| The tutor | `LESSONS.md` and the cloud's judgements, read before every run |
| Talk stays in its room | `lessons/raw/<area>/` beside `results/<id>/`: what was learned in an area stays in that area |

## Rocks

- **A seat forgets the rooms it left.** On the ridge Lee sees nothing of his own map. That is a modelling gap, not history: what a seat carries between rooms needs its own law.
- **No NPC has spoken yet.** The ladder is a promise until one does and a tape shows it kept to its rung.

## Later the same night: places a seat carries

The web build of Scene I.1 gives Lee places with their own addresses, `cs/lee/map` and `cs/lee/tray`, where what is asked and said stays. They go where Lee goes. So a production now has rooms a seat carries (`carried_by`): what is said into Lee's map goes with him to the ridge, while what was said in the headquarters stays there, beside the staff officer, and Lee keeps only his memory of it. Both of Casey's rules hold at once: talk stays where it was asked, and the equipment it is attached to may travel.
