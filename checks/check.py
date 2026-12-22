"""Finite numerical checks for Theorem 1 and Lemma 2. Python standard library only."""

from itertools import pairwise, product
from math import exp, lgamma, log
from random import Random


def penalty(x, T, h, width, theta):
    return ((1 + theta) * x + theta + log(theta) + width * h) / T + (
        width**2 * h / (8 * theta)
    )


def check_refit():
    # Condition a rate-one chain on its entire state word, not the jump times.
    # The ordered times are uniform on the simplex, with density n! / T**n.
    T = 4.0
    tested = 0
    for size in (2, 3):
        states = range(size)
        edges = [(i, j) for i in states for j in states if i != j]
        q = {(i, j): 1.0 if size == 2 else (0.9 if (j - i) % 3 == 1 else 0.1)
             for i, j in edges}
        for n in range(7):
            for word in product(states, repeat=n + 1):
                jumps = list(pairwise(word))
                if any(i == j for i, j in jumps):
                    continue
                dwell = [T * word.count(i) / (n + 1) for i in states]
                log_density = lgamma(n + 1) - n * log(T)
                forward = log_density + T - sum(log(q[i, j]) for i, j in jumps)
                reverse = log_density + T - sum(log(q[j, i]) for i, j in jumps)
                if word[0] != word[-1]:
                    closing = [(word[-1], word[0])]
                else:
                    closing = []
                z = {e: (jumps + closing).count(e) for e in edges}
                for theta in (1, 2, 13):
                    w = {(i, j): (theta * z[i, j] + z[j, i]) / (1 + theta)
                         for i, j in edges}
                    for i in states:
                        assert abs(sum(w[i, j] - w[j, i] for j in states if j != i)) < 1e-12
                    G = {e: w[e] / dwell[e[0]] for e in edges if w[e]}
                    # Compute the fitted divergence directly from its path density.
                    fit = log_density - sum(log(G[e]) for e in jumps)
                    fit += sum(dwell[i] * rate for (i, j), rate in G.items())
                    entropy = sum(w[i, j] * log(w[i, j] / w[j, i]) for i, j in G)
                    assert fit >= -1e-12
                    assert entropy + theta * fit <= reverse + theta * forward + theta + log(theta) + 1e-11
                    tested += 1
    print(f"Refit inequality: {tested} word/parameter cases passed")


def cycle_run(rng, clockwise, T, h, scores):
    # Rate-one three-cycle, stationary start. Index jumps by their order in time.
    times, states = [0.0], [rng.randrange(3)]
    net = 0
    while (time := times[-1] + rng.expovariate(1)) < T:
        step = 1 if rng.random() < clockwise else -1
        times.append(time)
        states.append((states[-1] + step) % 3)
        net += step
    times.append(T)
    # Integrate the endpoint score exactly between successive changes of either
    # Y(u) or Y(u+h). The two cursors index the states at those times.
    left = right = 0
    area = start = 0.0
    while start < T - h:
        while times[right + 1] - h <= start:
            right += 1
        stop = min(times[left + 1], times[right + 1] - h)
        area += (stop - start) * scores[(states[right] - states[left]) % 3]
        if stop == times[left + 1]:
            left += 1
        start = stop
    return max(0.0, area / (T - h)), net * log(clockwise / (1 - clockwise)) / T


def check_endpoints():
    rng = Random(1729)
    T, h, theta, alpha, runs = 2000, 0.25, 35, 0.25, 300
    # Equation (3), with g depending on the label difference modulo three.
    g = [0.0, 0.5, -0.5]
    scores = [(g[i] + 1 - exp(g[-i])) / h for i in range(3)]
    width = max(scores) - min(scores)
    b_run = penalty(log(2 / alpha), T, h, width, theta)
    b_mean = penalty(log(2), T, h, width, theta)
    for p in (0.5, 0.92):
        sigma = (2 * p - 1) * log(p / (1 - p))
        sample = [cycle_run(rng, p, T, h, scores) for _ in range(runs)]
        run_errors = sum(v - b_run > s for v, s in sample)
        mean_errors = sum(max(0, alpha * v - b_mean) > sigma for v, s in sample)
        average = sum(v for v, s in sample) / runs
        print(f"Cycle p={p}: average V={average:.5f}; run/mean errors "
              f"{run_errors}/{mean_errors} in {runs} trials")
        # Seeded smoke tests, not statistical proofs of the probability bounds.
        assert max(run_errors, mean_errors) <= alpha * runs
        assert average <= sigma + b_mean
        if p > 0.5:
            assert average > max(b_run, b_mean / alpha)  # both bounds informative


def check_missing_term():
    # Strongly driven cycle with a wide score. Reverse jumps are rare, and runs
    # without them look too good. The R^2 h / (8 theta) term must cover this.
    rng = Random(271828)
    T, h, theta, alpha, runs = 2000, 0.0004, 1, 0.05, 400
    p = 20 / 20.03
    g = [0.0, log(p / (1 - p)), -log(p / (1 - p))]
    scores = [(g[i] + 1 - exp(g[-i])) / h for i in range(3)]
    width = max(scores) - min(scores)
    full = penalty(log(2 / alpha), T, h, width, theta)
    broken = full - width**2 * h / (8 * theta)  # Incorrect: drops the last term.
    sample = [cycle_run(rng, p, T, h, scores) for _ in range(runs)]
    good, bad = (sum(v - b > s for v, s in sample) / runs for b in (full, broken))
    assert good <= alpha
    assert bad > 2 * alpha
    print(f"Missing term rejected: error {bad:.3f} > {alpha}; correct error {good:.3f}")


def check_broken_endpoint():
    # Two states with rate 1 in each direction, nonstationary start, zero score.
    # Sum the endpoint law exactly up to floating-point error; jump logs vanish.
    T, alpha = 5.0, 0.05
    initial = (0.75, 0.25)
    stay = (1 + exp(-2 * T)) / 2
    K = ((stay, 1 - stay), (1 - stay, stay))
    terminal = [sum(initial[i] * K[i][j] for i in range(2)) for j in range(2)]
    lower = -penalty(log(1 / alpha), T, 1, 0, 1)

    def error(bound):
        return sum(initial[i] * K[i][j] for i, j in product(range(2), repeat=2)
                   if log(initial[i] / terminal[j]) / T < bound)

    broken = max(0, lower)  # Incorrect: path entropy can be negative.
    assert error(lower) <= alpha < error(broken)
    print(f"Clipping rejected: error {error(broken):.2f} > {alpha}; correct error {error(lower):.2f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O: these checks use assertions.")
    check_refit()
    check_endpoints()
    check_missing_term()
    check_broken_endpoint()
