# 027: A test that asks the wrong question

*2026-12-24. From checking 26 repositories against a roadmap.*

## The story to remember

A library had a function for the inverse of a matrix, and a test for it. The test asked whether the result was *a matrix of the right kind*. It was. It was also minus the inverse. Nobody had multiplied the two and looked for the identity.

In the same hour: a file that a program wrote, with a test and a cheerful message, and that no reader of that format would open. And five versions of one instruction set, each with passing tests, that disagree about the number for *stop*. In one of them, another's *stop* means *do nothing*.

**So:** a test should ask what the user will ask. For an inverse, multiply. For a file, open it with somebody else's reader. For a shared format, let one version write and another read.

## The larger rock

The roadmap was built on a sentence: rounding drift is what breaks control loops. Nobody had measured it. We ran an oscillator for 100 million steps. With 64-bit floats the error was that of the step size, and nothing more could be seen. Fixed point with 16 fraction bits was a hundred times worse. (*Later: about 25 times, with better rounding. See [028](028-i-do-not-know-is-not-a-zero.md).*) Snapping a direction at every step added error too.

The work is still worth doing, for another reason: whole numbers give the same bits everywhere, and can be run backwards to the exact start.

**So:** test the sentence that the plan stands on, before the plan. It takes an afternoon, and it may leave you with a better sentence.
