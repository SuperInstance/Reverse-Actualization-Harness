# 015: A close marker cannot mark a lost tail

*2026-12-24. From testing where 014's close marker stops seeing, by cutting a log between minutes rather than inside one.*

[014](014-one-fact-per-line-is-the-index.md) ends with a fix for a log that can lose power: split the events, keep the states as columns, close every minute. The close marker says how many facts the minute was supposed to write, so a missing fact becomes a visible short minute, and 009's gap list falls out of the closes. That works for a **torn** record, where the writer died mid-minute. It says nothing about the minute for which no close was ever written.

A logger that stops between minutes, or that never starts, leaves a well-formed prefix: every line parses, the ids are dense from the first minute, and every close marker that exists is satisfied. Nothing in it says a minute was owed. The record cannot distinguish "the crossing lasted 200 minutes" from "the crossing lasted 600 and the last 400 are gone."

## What 014 measured, and what it left out

014 cut each stream at random **byte offsets** and asked whether a reader could tell that **the damaged minute** had a hole. That reader already knows the damaged minute existed - it is using the original 600-minute crossing as an oracle. Real loss of power is also a clean stop: the logger is unplugged, the process is killed, the boat is put away with the switch off, or the trip ends and the next trip starts in a new file. In those cases there is no torn line and no unmet close. The dangerous hour [006](006-from-mending-the-fleet.md) names - the logger off because the weather was bad - is absent, not torn.

## The measurement

A synthetic crossing like 014's: 600 minutes, 7 state facts a minute, 30 taps on distinct minutes. Coarse is 600 lines; fine is 4,230 (7 facts x 600 + 30 taps); hybrid is 1,230 (600 state lines + 30 tap lines + 600 closes). These counts are mine; they match 014's line totals. I cut each stream at a random whole-minute boundary K, keeping complete minutes 1..K, over 2,000 random crossings and cuts.

| shape | lines | clean tail cuts passing every local check | mean taps kept of 30 | cuts losing >=1 tap |
|---|---:|---:|---:|---:|
| coarse | 600 | 100% | 14.9 | 97.1% |
| fine | 4,230 | 100% | 14.9 | 97.1% |
| hybrid, with closes | 1,230 | 100% | 14.9 | 97.1% |

"Local check" means: every line parses, ids run 1..K with no gap, and every close marker present reports the facts its minute actually contains. All three pass in every cut, because the prefix is exactly what a shorter, complete crossing would have written. On average half the taps are gone, and in 97.1% of cuts at least one is, while the reader is told nothing is missing. Coarse, fine and hybrid are identical here: the close marker buys nothing for the missing end.

## A close is coherence, not coverage

"A minute closed with its seven facts" is a claim the writer can make. "Minute m was owed" is a claim only something that did not stop when the writer stopped can make. 014's close marker is written by the same process as the facts, so it is [009](009-say-what-you-did-not-bind.md)'s first verdict (internally coherent) applied per minute, not the second (does it say what the world says). It also narrows 009's rule that gaps are derived from the same reports the picture is built from: derivation covers gaps **inside a run that reached its reporting step**; it cannot derive the gaps that the run which never finished would have reported.

Two cheap outside witnesses bound the hole. A header declaring the expected span ("this crossing: 600 minutes") makes a clean early stop visible in all three shapes. A second recorder with its own clock - the chartplotter's track, a phone, a heartbeat to shore, the crew's logbook - marks the minutes the logger missed, including the ones after it stopped for good. Neither is free of claims: a plan header falsely flags a crossing that runs long, and writes nothing if the logger never starts; a heartbeat bounds the unmarked tail to its interval, not to zero.

## What the other notes need from this

- 009's gap list: derived closes cover only minutes that closed. A run that stopped early or never started produces a gap list that is empty where it matters most.
- 012's objective and tap check: the tap is the one ground truth the gate does not compute. If the tail carrying the taps is lost and looks complete, the ground truth disappears without a gap row, and the flywheel trains on the moments that happened to survive.
- 010's second opinion and 011's frames are unaffected. 011's frames already live in a header; a producer epoch still does not tell you whether the producer was running.
- 007's "real, with the record": a clean prefix is a record that reads as real. "Real at what span" is one more number beside 008's size.

## What did not work

- **Treating the close marker as coverage.** My first attempt reused 014's fix as-is; a clean stop has no unmet close, so it detects nothing.
- **Checking for dense ids.** Density is relative to a known end. A prefix of 1..K is dense; without an expected K, it is indistinguishable from a complete shorter run.
- **Deriving the expected end from the log.** The last timestamp ends where the writer ended. A trip the boat actually made is known from outside the log, or not at all.
- **Testing only torn lines.** Byte cuts find the failure the writer cannot hide, and miss the one it never records. Power-off between lines is at least as likely as power-off inside one.
- **A plan header used alone.** It catches early stops only when the plan was written and right; an extended crossing is a false alarm, and a logger that never started has no header to be short of.

## Why it belongs here

The README's flywheel replays every day at sea and studies the moments a person intervened. A missing hour is not neutral training data: with no taps in it, it reads as a calm, unaided passage. The hardest weather is what makes loggers fail, so a record that cannot mark its own end does not just lose rows - it quietly shrinks the portion of the sea the next version is tested against, and biases it toward the easy days. That is the same failure 009 measured on well-formed artifacts read as complete, now at the file level.

## Smallest test

Write 003's log three ways - coarse, fine, and hybrid with one close a minute. Truncate each at 200 random **whole-minute boundaries**, keeping complete lines only, and give the reader no oracle. Ask: which minutes are missing, how many taps, and was any minute owed. Predict all three shapes say "none missing", report only the surviving taps, and flag nothing in 100% of cuts. Then (a) add a header declaring 600 minutes and re-run: predict early stops are flagged and extended crossings are falsely flagged; (b) add a second file with a minute heartbeat and ask whether the pair marks the tail: predict the unmarked tail is bounded by the heartbeat interval. If any shape flags a clean tail cut without an outside witness, this note is wrong.

## Sources

- Notes 014 (hybrid, close marker, byte-cut crash test, totals), 013 (the shape argument), 006 (the hour the logger was off), 009 (two verdicts, checker's own record, derived gaps), 003 (the log fields), 010, 011, 012 (the questions the log must answer), 007 and 008 (label and size).
- The measurement above: an inline Python script on a synthetic crossing - 600 minutes, 7 state facts a minute, 30 taps, 2,000 random crossings and clean cuts at whole-minute boundaries. The counts 600 / 4,230 / 1,230 match 014's shape totals. The taps, the length, the boundary choice and the crash model are mine, and the script is not in the repository because this visit adds two files. Nothing here is from a boat.
- Not checked: no power-loss trace from real hardware, no boat, and no paper on crash consistency or distributed logging was read. The heartbeat bound is reasoning, not a measurement.
