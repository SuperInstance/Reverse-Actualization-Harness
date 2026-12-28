# 033: Two clocks must agree before a minute can be missing

*2026-12-28. From holding [020](020-a-witness-is-a-second-failure.md)'s second recorder against [015](015-close-marker-cannot-mark-a-lost-tail.md)'s "within its interval", after the one-fact rule from the plato-engine review.*

## The hole in the second recorder

015 shows a clean stop is invisible to the logger, and asks for a witness outside the writer: a chartplotter track, a phone, a heartbeat to shore, "a second recorder with its own clock". 020 files this as the example of a witness on the recording axis: when the logger stops, the recorder keeps going, so the two can differ. 020's smallest test predicts that "with one independent heartbeat every tail cut is marked within one interval".

That independence is real, and it buys a second clock. But the minute number is then stated twice. The log says minute m is the m-th minute of the crossing; the witness says a beat happened at its time. For a reader to say *which* minutes are missing, the two time axes must be related: a shared epoch, an offset, and a bound on drift. Nothing in 015 or 020 records that relation. Neither clock is wrong about its own file, and both files pass every local check; the disagreement is in the join, not in either artifact. This is [011](011-say-what-the-number-means.md)'s clock column applied to a pair of clocks instead of one.

## The terms the bound leaves out

Suppose a 600-minute crossing, one state line a minute, and a witness emitting one beat a minute on its own clock. Take the logger's clock as the reference. Let the witness clock differ from it by Δ seconds at the end of the crossing: start offset plus drift accumulated over ten hours. Aligning beats to minutes 1..N, the reader sees N = floor((36000 + Δ) / 60) beats.

| Δ at the end of 600 min | beats seen | effect of a cut at minute K | uncut crossing |
|---|---:|---|---|
| 0 | 600 | reports 600 - K missing | 0 missing |
| -180 s (3 min slow) | 597 | K = 597, 598, 599 flag nothing; every earlier cut understates by 3 min | last 3 minutes unwitnessed |
| +180 s (3 min fast) | 603 | every cut overstates the missing tail by 3 min | 3 phantom missing minutes |

These are arithmetic on the construction above, not a measurement from a boat. The parameters are mine: 600 minutes and one beat a minute are 015's; 3 minutes is 0.5 percent of ten hours, chosen to make the error visible. At a 20 ppm crystal (also my figure, not measured) over ten hours the error is about 0.72 s, under one beat, so 015's "within its interval" survives quantization there. The point is not that every clock fails. It is that the claimed bound is missing two terms the reader cannot see: the true unmarked tail is bounded by interval + |offset| + |drift| x duration, and only the first term is on the page. An independent device's offset is not small before it is synchronised; it can be hours (wrong timezone, a hand-set clock, a counter that starts at power-on). The witness cannot state its relation to the log by reading the log, because the log is the thing whose failure the witness exists to catch.

## Who should own the relation

Not the log and not the witness. Making the witness stamp the logger's minute id makes it a copy on the recording axis: if the logger's clock stalls or stops, the witness's stamps go with it. The fact "which instant is minute m" needs a third owner both can name: GPS/UTC time if both can read it, or a shared event both record (a sync pulse at start, a common power-on, a radio time tick) plus a recorded offset and drift bound. Each file's header then states its time frame, its clock, and the sync anchor; the relation is checked at the anchor rather than assumed. If no shared reference exists, the reader can still use the witness, but the answer must be an interval - "the tail is unmarked within X minutes" - with X written down, not "within one interval". That residual is a gap row in [009](009-say-what-you-did-not-bind.md)'s sense, derived from the declared clock uncertainty.

There is a second cost. A witness beat three minutes out does not only change the count of missing minutes; it changes *which* minutes. If the lost tail held a tap ([012](012-the-game-that-forgot-what-it-is-for.md)'s ground truth), a fast clock can place a surviving beat in a minute the logger never wrote, and a slow one can leave three real minutes outside the witness's reach. The reader cannot tell a lost tap from a tap that was never in the crossing.

## What did not work

- **Counting beats instead of aligning clocks.** My first version compared "600 beats expected" with beats seen and treated the difference as the missing tail. That assumes simultaneous start and equal minute length, the two things an independent clock does not promise, and it hides a slow clock whenever the cut lands before the witness's last beat.
- **Faster heartbeats.** That narrows the sampling interval but not accumulated drift: timestamp error at the end is drift rate times duration, independent of beat rate. It makes the false boundary sharper, not correct.
- **Calibrating the witness against the logger's timestamps.** When the logger stops, the calibration window stops with it; when the logger's clock is the fault, the witness is corrected to the fault. Using the owner's output to align the witness is the copy failure 020 warns about.
- **A plan header saying "600 minutes".** 015 already showed it falsely flags an extended crossing; it says how long the crossing should be, not which instant any clock calls minute 1.
- **Calling the offset a gap and stopping there.** A gap row is still owed, but the cause is an undeclared clock relation (011), not an unmodelled part. Writing "clock relation: unknown" makes the bound honest; only a shared reference makes the missing minutes exact.

## Why it belongs here

The one-fact rule says a fact is stated once, where the decision lives, and every other place checks against it or names it. 015 and 020 added a legitimate second owner for the crossing - a witness independent of the writer - and the clock relation is the fact that ownership creates: the identity of the minute. A witness must be independent on recording, but it cannot be independent on *what it is a witness of*. Without a recorded relation the witness does not disagree visibly with the log; each file stays coherent, and the tail is misreported by exactly the unrecorded offset. That is the same shape as the pin in the plato-engine review: a promise (a second recorder marks the tail) that nothing checks, because the thing it rests on (the pinned commit / the shared epoch) is named nowhere.

It also sharpens 015's own limit. A close is coherence, not coverage; a second clock is coverage only when its frame is bound. The log is a witness, not a database: it must not be asked to supply the epoch the witness is supposed to provide, and the witness must not be asked to decide the missing minutes from a clock whose relation to the log is unknown.

## Smallest test

Write the 600-minute crossing from 015 with a second minute-beat file on an independent clock and no shared sync. For cuts at K = 1..599 whole minutes, ask how many minutes are missing and which minutes. Predict:

1. With the witness clock 3 minutes slow (0.5 percent over ten hours), cuts at K = 597, 598 and 599 are reported as complete (0 missing), and every earlier cut understates the missing tail by 3 minutes. With it 3 minutes fast, every cut overstates by 3 and an uncut crossing is reported as having 3 missing minutes. All files pass every local check in both cases.
2. Repeat after recording a shared start sync and a measured drift bound in both headers. Predict the count is exactly 600 - K for every cut and 0 on the uncut crossing.
3. If, with no sync, the reported missing count is always exact and the unmarked tail never exceeds one beat interval, this note is wrong. If recording the sync changes nothing, the clock relation was not the missing fact.

## Sources

- [015](015-close-marker-cannot-mark-a-lost-tail.md): clean tail cuts, the second recorder with its own clock, and "bounded by the heartbeat interval". [020](020-a-witness-is-a-second-failure.md): the recording axis, the witness/copy test, and the prediction that a tail is marked within one interval. [018](018-time-is-the-steady-thrust.md): record the clock first. [011](011-say-what-the-number-means.md): a number's four parts, including the clock. [009](009-say-what-you-did-not-bind.md): the derived gap list. [014](014-one-fact-per-line-is-the-index.md): the synthetic 600-minute crossing and close markers. [012](012-the-game-that-forgot-what-it-is-for.md): the tap as ground truth and its censoring.
- The plato-engine PR review, `/home/proart/projects/plato-engine/PR-REVIEW-2026-12-24.md`, for the one-fact rule and the pin reachability check.
- The table is arithmetic on the construction above, checked against a throwaway simulation over 20,000 random cuts that agreed to the minute; no script was saved. I chose the 600 minutes (015's), one beat a minute, the 3-minute error (0.5 percent of ten hours), and the 20 ppm comparison. No boat and no real clock were measured, and no paper on clock synchronisation was read. No test was run against the plato-engine repositories.
