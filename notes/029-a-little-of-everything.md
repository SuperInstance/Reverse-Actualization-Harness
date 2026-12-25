# 029: A little of everything, before all of a little

*2026-12-24. From asking how little a computer has to read before it is sure.*

## The story to remember

You look for a friend in a crowd. You do not study the first face from the hair to the chin, then the second. You glance at everyone. Nearly all of them are plainly someone else, and you look properly at three.

Computers that look for the nearest of a million vectors mostly study faces. The clever ones study only the forehead: they turn the space so that the first numbers carry the most, and read those in full.

We gave every number a glance instead: its first few bits. Half a million word vectors of 300 numbers, ten nearest wanted. **Two bits of each number settle it, on average, out of 32.** With four at a time, which suits the machine, it took a third of the time of a well-known library, with the same answer to the last bit. ([first-bits](https://github.com/SuperInstance/first-bits))

**So:** ask of every part *what does its first bit say?* before asking of any part *what does it say in full?*

## How much must you read?

You can work it out beforehand. Halve the gap between what you want and the rest, and it costs one bit more. That is all. The number of dimensions matters only because it closes the gap. The forecast was within one bit for 99 in 100 vectors, random ones and real ones.

The same holds away from computers. How carefully must you weigh it? As carefully as the two choices are close. When they are far apart, a glance is *exact*, not careless.

## Two rocks

- **We expected to have to turn the space first,** as the published methods do. It made things worse: 2.46 bits against 2.15. We nearly built it before trying without. *Leave the clever part out once, and measure.*
- **On small random data we did not win.** Everything there is about equally far away, and it all fits next to the processor. An advantage in reading is worth nothing where reading is free.

## And a test that had to be tested

All tests passed on the first run. We did not believe it, planted six mistakes, and two went unnoticed: both in small terms that large examples drown. The cure was to test the bound itself, with one to four dimensions, where the truth nearly touches it. Then eight of eight were caught.

**So:** a guarantee is best tested where it is tight.
