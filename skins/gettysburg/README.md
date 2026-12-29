# Skin: Gettysburg, 1863

The first skin. Every input is simulated: the ground, the armies, the couriers,
the people. The engine underneath it (fixed-step clock, army clocks with skew,
late and partial reports, the typed script and its strip test, the override
log) is what other skins will reuse with recorded and live inputs.

`same_loop.py` runs Scene I.1 (Lee at Cashtown, July 1, 10:00 to 14:30) on the
stage 5 reference world at 30 and 144 frames a second, with and without the
script's OUTCOME lines, and writes the 271 checkpoint hashes of each run.

    python3 same_loop.py run <stage5-packet-dir> mine.json
    python3 same_loop.py check expected-cloud-2026-12-29.json mine.json

`check` passes only if every hash matches the cloud's log, and if, on the
machine that ran, neither the frame cap nor the stripped OUTCOMEs changed the
world. The stage 5 packet itself lives with the Gettysburg project, not here.
