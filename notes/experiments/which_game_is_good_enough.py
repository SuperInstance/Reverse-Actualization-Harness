"""Which game ranks autopilots the way the sea does? Everything here is simulated, "the sea" included.

    python3 which_game_is_good_enough.py          # needs only Python; about a minute

One boat is "real": it answers the wheel nonlinearly, late, through a slow hydraulic ram, in a seaway. A helmsman takes it out once and that log
is all anybody gets. From the log we build games of growing honesty, let 40 autopilots play in each, and ask whether the order they finish in is the
order in which they finish at sea. 1 is the same order, 0 is no relation.
"""

import math
import random
import statistics as st

DT, STEPS = 0.2, 3000  # Ten minutes, five times a second.
RAM, HARD_OVER = 6.0, 35.0  # Degrees a second, degrees.


def sea(rng, size=1.0):
    """What waves do to the rate of turn, in degrees per second squared: three swells and some chop."""
    swells = [(rng.uniform(0.5, 1.1), rng.uniform(0.5, 1.5) * size, rng.uniform(0, 6.3)) for _ in range(3)]
    chop, out = 0.0, []
    for i in range(STEPS):
        chop = 0.9 * chop + rng.gauss(0, 0.25 * size)
        out.append(sum(a * math.sin(w * i * DT + p) for w, a, p in swells) + chop)
    return out


def sail(pilot, waves, K, T, bend=0.0, late=0.0, ram=RAM, start=8.0):
    """Closed loop: the pilot sees where its own steering has put the boat. Returns heading error, rate of turn, rudder and order."""
    heading, rate, rudder, past, log = start, 0.0, 0.0, [0.0] * (round(late / DT) + 1), []
    for wave in waves:
        order = max(-HARD_OVER, min(HARD_OVER, pilot(heading, rate)))
        step = ram * DT
        rudder += max(-step, min(step, order - rudder))
        past.append(rudder)
        log.append((heading, rate, rudder, order))
        rate += DT * ((K * past.pop(0) - rate - bend * rate**3) / T + wave)
        heading += DT * rate
    return log


def pilot(kp, kd, slack):
    return lambda heading, rate: 0.0 if abs(heading) < slack and abs(rate) < 1 else -(kp * heading + kd * rate)


def cost(log):
    """Off course, plus work for the ram. Lower is better."""
    off = st.fmean(min(h * h, 1e4) for h, *_ in log)
    work = st.fmean(abs(b[2] - a[2]) / DT for a, b in zip(log, log[1:]))
    return off + 1.0 * work


BOAT = dict(K=0.35, T=2.5, bend=0.004, late=0.6)


def fit(log, late=0.0):
    """K and T of the simplest steering model, by least squares on one log; and what it cannot explain, which is taken to be the waves."""
    n = round(late / DT)
    rows = [(log[i - n][2], -log[i][1], (log[i + 1][1] - log[i][1]) / DT) for i in range(n, len(log) - 1)]
    aa, ab, bb = (sum(r[i] * r[j] for r in rows) for i, j in ((0, 0), (0, 1), (1, 1)))
    ay, by = (sum(r[i] * r[2] for r in rows) for i in (0, 1))
    det = aa * bb - ab * ab
    k_t, one_t = (ay * bb - by * ab) / det, (by * aa - ay * ab) / det
    rest = [y - k_t * a - one_t * b for a, b, y in rows]
    return dict(K=k_t / one_t, T=1 / one_t), rest + [0.0] * (STEPS - len(rest))


def order(values):
    ranks = [0] * len(values)
    for place, i in enumerate(sorted(range(len(values)), key=values.__getitem__)):
        ranks[i] = place
    return ranks


def agreement(a, b):
    a, b = order(a), order(b)
    return 1 - 6 * sum((x - y) ** 2 for x, y in zip(a, b)) / (len(a) * (len(a) ** 2 - 1))


def zigzag(angle=20.0):
    """Hard over one way until the bow has come 20 degrees, then the other way, for ten minutes."""
    side = [1]

    def steer(heading, rate):
        if heading * side[0] > angle:
            side[0] = -side[0]
        return angle * side[0]

    return steer


def season(seed, helmsman):
    rng = random.Random(seed)
    gains = [(rng.uniform(0.3, 6), rng.uniform(0, 10), rng.uniform(0, 3)) for _ in range(40)]
    pilots = [pilot(*g) for g in gains]
    log = sail(helmsman, sea(rng), **BOAT)
    days = [sea(rng) for _ in range(3)]
    truth = [st.fmean(cost(sail(p, day, **BOAT)) for day in days) for p in pilots]

    simple, _ = fit(log)
    late, waves = fit(log, late=0.6)
    calm = [0.0] * STEPS
    games = {
        "replay: whose rudder is most like the helmsman's": [st.fmean((p(h, r) - o) ** 2 for h, r, _, o in log) for p in pilots],
        "game: the fitted boat, flat calm, a perfect ram": [cost(sail(p, calm, **simple, ram=1e9)) for p in pilots],
        "  + the slow ram and the delay": [cost(sail(p, calm, **late, late=0.6)) for p in pilots],
        "  + the waves left over in the log": [cost(sail(p, waves, **late, late=0.6)) for p in pilots],
        "  waves, but no ram limit and no delay": [cost(sail(p, waves, **simple, ram=1e9)) for p in pilots],
        "another day at sea (as good as it gets)": [cost(sail(p, sea(rng), **BOAT)) for p in pilots],
    }
    result = {"": (simple["K"], simple["T"], late["K"], late["T"])}
    for name, score in games.items():
        first = min(range(40), key=score.__getitem__)
        result[name] = agreement(score, truth), order(truth)[first] + 1, truth[first] / min(truth)
    return result


LOGS = {
    "a good helmsman": lambda: pilot(1.5, 3.0, 0.5),
    "a heavy-handed one, who chases the compass": lambda: pilot(5.0, 0.5, 0.0),
    "zig-zags, done on purpose": zigzag,
}

if __name__ == "__main__":
    for who, helmsman in LOGS.items():
        seasons = [season(s, helmsman()) for s in range(20)]
        fits = list(zip(*(s.pop("") for s in seasons)))
        print(f"\nThe log is from {who}.")
        print(f"The boat it describes, K and T: {st.median(fits[2]):.2f} and {st.median(fits[3]):.1f}, from {min(fits[2]):.2f} to {max(fits[2]):.2f} and from {min(fits[3]):.0f} to {max(fits[3]):.0f}. The real one: {BOAT['K']} and {BOAT['T']}.")
        print(f"{'':50}  agrees with the sea    its favourite finishes   and costs")
        print(f"{'':50}  median (worst..best)   median of 40             x the best")
        for name in seasons[0]:
            a, place, price = zip(*(s[name] for s in seasons))
            print(f"{name:50}  {st.median(a):5.2f} ({min(a):5.2f}..{max(a):.2f})   {st.median(place):5.0f}                   {st.median(price):5.2f}")
