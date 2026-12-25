# 030: The guard who cannot see

*2026-12-25. From reading some of our own published crates as a stranger would.*

## The story to remember

A guard stands at a gate. Ask him whether anyone came through and he says "no". You ask how he knows. "I did not see anyone." It is dark, and he is looking the other way.

We found him many times in our own code. A checker handed a file it could not read said "safe". One given nothing to check said "safe". One whose sensor sent not-a-number compared it with the limit, found that it was not above the limit, and said "normal". One looked for loops, missed some, and called the network "consistent".

None of these was a wrong sum. Each was a missing word. The code knew two answers, and needed three: **yes, no, and I could not look.**

**So:** ask of every check *what does it say when it cannot look?* If the answer is "fine", it is not a check.

## How to find him

- Give it nothing. Give it rubbish. Give it NaN. Any "pass" is a fault.
- Write the condition the other way round. `if x > limit { alarm }` lets NaN through; `if !(x <= limit) { alarm }` does not.
- Beside every clever check, put a slow and stupid one that tries everything on small cases. That is how the missing loops were found.

## Two rocks of our own

- **Our newest crate counted an answer twice** if the same voice spoke twice. Its tests all passed, because we never thought of asking twice. A newcomer told only "build something with this" did it within the hour. *The writer tests what he meant. The newcomer tests what he wrote.*
- **One absurd number made our fast search 20 times slower.** The answers stayed right, so no test noticed. The middle of the data was an average, and one huge value had dragged it away. A median does not move. *Being right is not the only promise. Test the speed you promised, too.*

## And a page that had to shrink

One of our pages promised a tenth of the delay of the best known methods and safety from any number of liars. Nothing behind it supported that. What the code really does is modest and useful: it finds one part that is off. The page says so now, and says what it cannot see. It is shorter, and it is the first version you can build on.
