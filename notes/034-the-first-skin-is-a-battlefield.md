# 034: The first skin is a battlefield

*2026-12-29. From mapping these notes onto the Gettysburg simulation, built over the last two days for a different reason.*

## The story to remember

The notes here were written while building other things, and they kept asking for a boat. The first thing to carry them turned out to be a battlefield in 1863, built as a game.

Nobody set out to use the harness. The game needed a clock that gives the same world at 30 and at 144 frames a second, so it got one (item 14). It needed two armies that disagree about what time it is, so it got two clocks and the windows between them (item 15, and [033](033-two-clocks-must-agree-before-a-minute-is-missing.md)). It needed a script that cannot puppet the world, so it got a test that strips every outcome from the script and asks whether the world still runs bit for bit (item 16, and [012](012-the-game-that-forgot-what-it-is-for.md)). Every packet kept a table of what it claimed, with a column for "not claimed yet" ([007](007-label-the-picture.md), [009](009-say-what-you-did-not-bind.md)). The renderer guard refuses a software renderer instead of reporting its frame rate, and a crashed persona is NOT MEASURED, not zero ([028](028-i-do-not-know-is-not-a-zero.md), [030](030-the-guard-who-cannot-see.md)). The override log records every time a person changed a unit by hand ([001](001-first-reading.md)).

**So:** the harness was already the backend. What it lacked was the one thing [016](016-leave-it-ashore.md) asked for: a hard line between the engine and the skin, so the same clock, reports and script can be fed by a sensor instead of a simulated army.

## What a battlefield is good for

- **Everything is a stand-in, honestly.** No input is real, so nothing can be mistaken for real. Each swap to a recording or a live feed later is one part at a time, and the harness can say which answers changed.
- **It has people in it.** Couriers arrive late, reports are partial, a general acts on what he was told and not on what happened. That is the same problem as a sensor that is late, partial or dead, with better stories attached.
- **It can be played.** A person sitting through one scene is a real use, cheap and repeatable. Release 0.1 asks for exactly that.

## Rocks

- **The claim tables were typed by hand.** The first generated ledger (`harness/ledger.py`) agreed with them on 26 of 32 rows and kept the other six drawn. Typed tables still go stale; the generated one cannot say more than its runs.
- **The same loop is the same only on one machine so far.** 271 checkpoint hashes in the cloud. Whether the Thor gets the same 271 is quest 200's question, not a fact yet.
- **One hand still holds every pen.** The same sessions wrote the game, its tests and this note. The stage's referee found that pattern at the root of three failures; a reader who built none of it should judge 0.1.
