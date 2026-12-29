# 037: The tape is written at the wire

*2026-12-29. Release 0.2 prepared: exact replay of a played session, and the gateway recorder the stage's referee asked for.*

## The story to remember

The referee's round 2 found the stage's tape was testimony: a caller handed the tool a prompt and a response, and every check compared the record with itself. Two things fix that, and both are now built and tested in the cloud.

**A played session replays from its record.** The web build of Scene I.1 records every command with its tick. `skins/gettysburg/session/` writes those commands onto a production tape, each in the place it was made (the seat's room, or the place it asked about), with the world's state hash after it, and `verify` replays the record and requires every hash to match. An agent's 16-command session, from the first report to Lee's eye classifying the Union lines at 12:48, replays state for state.

**A gateway writes the tape itself.** `harness/gateway.py` holds the key, assembles each seat's prompt from the cast sheet and the lines the seat may see, sends those exact bytes, and writes on the tape the view it used, the request body and the response body with their hashes. `check` requires each request to be built from exactly the view it names, and refuses any whisper whose words went over the wire to a seat that could not have heard them said. A whisper the other seat repeats aloud is not a leak; a request edited after the fact is caught twice, by its hash and by its view.

## Rocks

- **The record does not say when a wait began.** A `wait` is recorded with the tick it ended at. In a browser the clock also runs between commands, so a replay cannot know where a wait started. The world comes out the same, because waiting changes nothing in it, but the state after that wait cannot be checked; the tape says so on that line (`could_not_replay`) instead of writing a hash it did not see. The cure is one field in the web build's record: the tick each wait began.
- **An order runs one tick.** An order is written and handed over in the tick it is given, so its recorded tick is one past its start. The web build's own restore after a page update runs to the recorded tick first, which gives the order one tick late: a session in which the clock ran freely before an order restores to a different world. Replaying to the tick before the order restores it exactly.
- **On one machine, against a stub.** The gateway has run against a stub provider here. Whether a real model answers the same request the same way twice is quest 250's question on the Thor; the referee's prediction is that it will not, and that a branch is then a new sample, never a replay.
