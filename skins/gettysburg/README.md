# Skin: Gettysburg, 1863

The first skin, and a production rather than a physics simulation (note 035).
Lee, Longstreet and the couriers are seats; the Narrator and the cold visitors
are seats; the clocks are the cadence; a courier's late, partial report is a
whisper scoped to one seat; the typed script is the director's beat script; the
override log is a scar; the ground and the vantages are rooms. Every seat is
scripted or a model and every room is `Sim`. Other skins keep the laws and change
who sits in the seats and what feeds the rooms.

`same_loop.py` plays Scene I.1 (Lee at Cashtown, July 1, 10:00 to 14:30) on the
stage 5 reference world at 30 and 144 frames a second, with and without the
script's OUTCOME lines, and writes the 271 checkpoint hashes of each run.

    python3 same_loop.py run <stage5-packet-dir> mine.json
    python3 same_loop.py check expected-cloud-2026-12-29.json mine.json

`check` passes only if every hash matches the cloud's log, and if, on the
machine that ran, neither the frame cap nor the stripped OUTCOMEs changed the
world: the fiction plays itself. The stage 5 packet lives with the Gettysburg
project, not here.
