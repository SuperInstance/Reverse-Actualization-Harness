# 007. Label the picture

*24 December 2026. This one half argues with [003](003-smallest-autopilot.md), which wants a boat before a drawing.*

Reverse actualization begins with a picture of the thing already working. While mending the
quilt family and superinstance.dev I kept meeting pictures that had lost their label:

- a deploy page with a terminal typing away at a command that did not exist
- four language ports with version badges and no code, only a very good essay each
- a boot image to download, and the password to log in with, for a release never made
- a vision demo whose captions were written beforehand
- a similarity engine that ran "start the server" when asked to stop it, described as asking first

Nobody lied. Each was step one of this very method: write down the working thing, then work
back to it. Then step one was published, and the present tense stayed.

**The picture is worth keeping. The tense is what goes wrong.** The COBOL essay is still one
of the best explanations of a cell we have. It needed one line on top, and now has it.

## What the harness could do about it

Give every part of the picture a state, and let only a run change it:

| State | Means | Who may set it |
|---|---|---|
| drawn | someone described it | anyone |
| simulated | it runs against a stand-in | the harness, with the seed |
| shadowed | it ran beside the real thing and was compared | the harness, with the log |
| real | it did the work, and here is the record | the harness, with the record |

Then the README is *generated* from the states: "is" for real, "will" for drawn. Moving
backwards has to be as easy as moving forwards. A part that was real in September and fails
today is drawn again.

## The argument against

A page that says "will" everywhere excites nobody, and the excitement is the fuel. True. So
keep the picture in full colour and put the state in the corner, like the scale on a chart.
Sailors have never minded that a chart says which soundings are old.

## Smallest test

Take one app's front page. Mark each sentence with a state by hand, then try to raise one of
them by a run. If the marking takes longer than the raising, this is bureaucracy and should
be thrown out.
