# 023: A check value must be able to fail

*2026-12-24. From the [play tests](https://github.com/SuperInstance/plato-papers/blob/master/series/playtests/README.md) of our papers. Eleven agents on a small model played engineers with a job to do. They had the papers and not the code.*

## The story to remember

One of them built our cell address in Python and in JavaScript, from the paper alone. The two agreed with each other on 10,452 of 10,452 directions. Both reproduced the worked example in the paper. **97 percent of the keys were not ours.** The paper had left out two scale factors, and the example was four digits long. It would have come out right for almost any mistake.

Three greens, and all wrong:

- *It agrees with itself.* Two copies of one misreading always do. (Compare [020](020-a-witness-is-a-second-failure.md).)
- *It matches the example.* The example could not have failed.
- *The keys look right.* They did.

**So:** a check value is worth what it would catch. Give them at full length, more than one, and try them against the likeliest mistakes before trusting them.

## What the play tests taught about play tests

- **Cheap models are good testers.** They do not fill gaps from their own knowledge without noticing, so they report them. All eleven said "partly", and named the missing line.
- **Withhold the code.** With it they would have copied, and the scale factors would still be missing.
- **Tell them to use it wrong once.** That is how we learned that a tanh network and its false disguise share a fingerprint.
- **Ask what they had to guess.** The list of guesses was worth more than the results.
- **Test the correction with somebody new.** The first seven found the gaps, and the next four found four more in the corrected text.
- A stronger model as referee does another job. It found a claim that was false, and proved something that we had only guessed.

## For the harness

- **What to push, and when to reverse.** To learn a scale while the bearing moves, push and reverse half way. If top speed is the limit and not the engine, change direction at about 0.3 and 0.7 of the time. There is [a proof](https://github.com/SuperInstance/plato-papers/blob/master/series/8-the-best-push.md) for the first.
- **Record a quiet stretch.** Steady course, engine off, marked in the log. The accelerometer's offset is found there, afterwards. Without it a vessel's length came out 75 percent wrong, with it 7.
- **A distance from bearings must show in the bearings.** If a steady course fits what was seen, nothing was learned, however hard the engine worked.
