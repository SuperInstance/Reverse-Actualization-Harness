# 028: I do not know is not a zero

*2026-12-24. From carrying out the first part of a roadmap in a dozen repositories, and from rebuilding qthe.*

## The story to remember

A guard asks: *is the value inside its limits?* The sensor is broken and sends "not a number". Compared with anything, that is neither larger nor smaller. In four programs that check limits, the guard let it through. In one of them the readings were erased before the check, so the guard always looked at 0, and any limit that allowed 0 passed everything.

Not one of them said *I could not look*. They had no word for it.

Another repo had the word. In qthe a weight can be for, against, nothing, or **abstain**. Seven hundred files grew around that word, about something else. Read plainly, it says: *this voice has not spoken, and it weighs so much.* Add up what has not spoken, and you know when it no longer matters. With 8 of 64 pixels missing, 63 in 100 handwritten digits could be read with certainty, none of them differently than with every pixel. Asking for one pixel at a time, half of them were enough.

**So:** give "not known" a place of its own, next to the value and not inside it. Then let it fail every check, and let it stop you from asking when the answer is settled.

## Try everything, when everything is small

- An angle has 4,294,967,296 values. Trying all of them took minutes, and showed that our own sentence about the largest error was wrong (0.81 of the last place, not 0.7).
- A solver for small puzzles was compared with trying every answer. It had missed between 13 and 47 in 100 of the solutions. Its tests passed.
- A table for an FPGA was right, and the circuit read the wrong line of it: 330 degrees came out as 131. Putting all 25,737 angles through a simulator takes seconds.

**So:** before you sample, count. If the whole of it fits in an afternoon, there is no reason to leave any out.

## What no set of exact directions can do

A list of 48 exact directions promised that turning by one and then by another always gives a third. It holds for 616 of 2,304 pairs, and no longer list would hold for all: turn by the triangle 3-4-5 as often as you like, you never return. Only the four quarter turns close.

But the turns can be *counted* instead of carried out. Sixty directions made from four primes need four counters, and a loop is closed when all of them are zero.

**So:** if a thing cannot stay on the list, keep the recipe and not the result.

## With what did you compare it?

An experiment in qthe switched its new part off, and nothing happened: 0 of 20. Switched on: 8 of 8. That is a true result, and it does not show that the part is good. It was the only way across, and an ordinary map would have done it better.

**So:** put the plainest thing that could do the job beside the idea, on the first day.

## A correction to 027

There we wrote that fixed point with 16 fraction bits was a hundred times worse than a 64-bit float over 100 million steps. That was with a rounding that always leaned the same way. Rounding halves to the even neighbour made it about 25 times (0.062% against 0.0025%). The lean was most of the harm.
