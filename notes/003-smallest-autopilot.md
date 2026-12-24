# 003 The autopilot, smallest honest version

*24 December 2026*

The smallest thing that would show whether the idea holds, without the harness ever moving the rudder. The autopilot aboard keeps steering.

1. **Write it down.** One clock. Heading, rate of turn, rudder angle, speed, position, autopilot mode. When somebody takes the wheel: one tap for why
   (*traffic*, *it wasn't holding*, *I wanted to go elsewhere*).
2. **Teach the game two numbers.** In calm water with room, a few zig-zags by hand. Fit the simplest steering model there is (Nomoto, first order): how strongly
   she answers the wheel, and how long she takes to.
3. **Make it guess.** On days it never saw, give it the real rudder and ask for the heading 10, 30 and 60 seconds on. It must beat *"she keeps turning as she is
   turning now"*. If it can't, stop and say so. That is a result.
4. **Shadow.** One control function, the same file in the game and aboard. Aboard it says what it *would* do. Its words go to a screen and a log, and are wired
   to nothing.
5. **Read the disagreements.** Where did it and the skipper part ways? Which of those days would the game have predicted?

**What this can show:** that the log is good, how wrong the model is and in what weather, and that one piece of code lives in both worlds.

**What it cannot show:** a straighter course, less wear on the hydraulics, or anything about safety. A shadow never has to live with its own decisions. That takes
a supervised trial with a disconnect that a hand can reach, and that is another note.

## What each stage would mean here

| Stage | For this autopilot | Gate to the next |
|---|---|---|
| Picture | the wake you want to leave | the skipper says "that" |
| Movie | how she should come back after a sea knocks her off | he can say what is wrong with it |
| Bound game | the fitted model, with recorded wind, noise and delay | it beats "keeps turning as she is" on unseen days, and ranks two known settings the way the sea did |
| Edge interface | shadow aboard, same file | no missed deadlines for a trip; every disagreement explained |
| Last mile | wiring, parts, install steps for *this* hull | somebody else can build it from the page |
