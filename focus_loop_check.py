"""Checks for the focus loop.

1. Runs the loop at the manuscript's parameters and prints the census, to compare with
   the manuscript's table (83 runs on motif 1, 99 on motif 2, 18 spurious, out of 200).
2. Keeps the animation's 20-bit motifs, noise level and motif share, and grows only the
   pool, to show how the outcome depends on the number of voters.

Needs numpy.  Runs in about a minute.
"""
import collections
import numpy as np


def order(q):
    """1 - flips/(n-1): 1 for a constant string, about 0.5 for a random one."""
    return 1 - np.count_nonzero(q[1:] != q[:-1]) / (len(q) - 1)


def resonance_all(s, pool):
    """Resonance of every pool string with the self s: the order of s XOR p.
    (The manuscript writes ord(NOT(s XOR p)); negation does not change the flip count.)"""
    x = pool ^ s
    flips = np.count_nonzero(x[:, 1:] != x[:, :-1], axis=1)
    return 1 - flips / (pool.shape[1] - 1)


def step(s, pool, K):
    """One pass: score, keep the top K, majority vote, ties keep the old bit."""
    kept = np.argsort(-resonance_all(s, pool), kind="stable")[:K]
    ones = pool[kept].sum(axis=0)
    zeros = K - ones
    return np.where(ones > zeros, 1, np.where(zeros > ones, 0, s)).astype(np.uint8)


def make_pool(rng, n, N, motif_share, noise, motifs):
    per_motif = int(round(N * motif_share / len(motifs)))
    rows = []
    for m in motifs:
        copies = np.tile(m, (per_motif, 1))
        copies ^= (rng.random(copies.shape) < noise).astype(np.uint8)
        rows.append(copies)
    rows.append(rng.integers(0, 2, (N - per_motif * len(motifs), n), dtype=np.uint8))
    pool = np.vstack(rows)
    rng.shuffle(pool, axis=0)
    return pool


def census(n, N, motif_share, noise, kept_fraction, runs, seed, motifs, fresh_pool, cap=100):
    rng = np.random.default_rng(seed)
    K = max(1, int(round(kept_fraction * N)))
    pool = make_pool(rng, n, N, motif_share, noise, motifs)
    out = collections.Counter()
    for _ in range(runs):
        if fresh_pool:
            pool = make_pool(rng, n, N, motif_share, noise, motifs)
        s = rng.integers(0, 2, n, dtype=np.uint8)
        settled = False
        for _ in range(cap):
            t = step(s, pool, K)
            if np.array_equal(t, s):
                settled = True
                break
            s = t
        if not settled:
            out["no fixed point"] += 1
            continue
        # distance to each motif or its complement (resonance cannot tell a string from its complement)
        d = [min(np.count_nonzero(s != m), np.count_nonzero(s != 1 - m)) for m in motifs]
        if min(d) <= 1:
            out["motif %d" % (1 + int(np.argmin(d)))] += 1
        else:
            out["spurious"] += 1
    return out, K


if __name__ == "__main__":
    print("1. Manuscript parameters: 24 bits, pool 20,000, 15% motif copies with 20% noise, top 10%")
    m1 = np.array([0] * 12 + [1] * 12, dtype=np.uint8)
    m2 = np.array([0, 0, 1, 1] * 6, dtype=np.uint8)
    for seed in (0, 1, 2):
        out, K = census(24, 20000, 0.15, 0.20, 0.10, 200, seed, [m1, m2], fresh_pool=False)
        print("   seed %d, %d voters: motif 1 %3d   motif 2 %3d   spurious %2d   no fixed point %d"
              % (seed, K, out["motif 1"], out["motif 2"], out["spurious"], out["no fixed point"]))
    print("   manuscript:           motif 1  83   motif 2  99   spurious 18   no fixed point 0")

    print("\n2. Animation's motifs and noise (20 bits, 20% motif copies with 5% noise, top 10%), pool growing")
    m1 = np.array([0] * 10 + [1] * 10, dtype=np.uint8)
    m2 = np.array([0, 0, 1, 1] * 5, dtype=np.uint8)
    for N in (30, 100, 300, 1000, 3000):
        out, K = census(20, N, 0.20, 0.05, 0.10, 300, 7, [m1, m2], fresh_pool=True, cap=60)
        total = sum(out.values())
        print("   pool %4d, %3d voters: on a motif %3.0f%%   spurious %3.0f%%   no fixed point %2.0f%%"
              % (N, K, 100 * (out["motif 1"] + out["motif 2"]) / total,
                 100 * out["spurious"] / total, 100 * out["no fixed point"] / total))
