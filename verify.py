"""Exact finite checks for orbit-linking.tex. Requires only Python >= 3.9."""
from argparse import ArgumentParser
from fractions import Fraction
from functools import lru_cache
from itertools import permutations
from math import isqrt


def require(ok, msg):
    if not ok:
        raise AssertionError(msg)


def prime(n):
    return n >= 2 and all(n % i for i in range(2, isqrt(n) + 1))


@lru_cache(maxsize=None)
def half_set(p):
    return tuple(Fraction(i, p) for i in range(1, (p + 1) // 2))


def cycle_bit(p, multiplier):
    """The sign bit of multiplication on all p labels, including zero."""
    seen = set()
    cycles = 0
    for start in range(p):
        if start in seen:
            continue
        cycles += 1
        j = start
        while j not in seen:
            seen.add(j)
            j = j * multiplier % p
        require(j == start, ("not a permutation", p, multiplier))
    return (p - cycles) % 2


@lru_cache(maxsize=None)
def half_diff(p, i):
    """b_p(i/p) from a comparison of two lifts, reduced modulo one."""
    require(0 < i < p, ("cut point", p, i))
    h = Fraction(pow(2, -1, p) * i % p, p)
    s = Fraction(i, 2 * p)
    d = (h - s) % 1
    require(d in (0, Fraction(1, 2)), ("bad lift", p, i))
    return int(2 * d)


def check_pair(p, q):
    """Compare independent parity readings. Never invoke reciprocity as a subroutine."""
    require(p != q and prime(p) and prime(q) and min(p, q) > 2, (p, q))
    P, Q = half_set(p), half_set(q)
    crossings = flips = 0
    for x in P:
        i = x.numerator
        image = q * i % p
        n = sum(y < x for y in Q)
        require(n == q * i // p, ("crossing count", p, q, i))
        b = half_diff(p, i)
        require(half_diff(p, p - i) == 1 - b, ("reflection", p, i))
        require((b ^ half_diff(p, image)) == n % 2, ("cut", p, q, i))
        crossings += n
        flips += 2 * image > p

    # The three ways to evaluate the local sign use cycles, order and squares.
    ell = cycle_bit(p, q)
    is_non_square = int(q % p not in {a * a % p for a in range(1, p)})
    require(ell == crossings % 2 == flips % 2 == is_non_square,
            ("orientation", p, q, ell, crossings, flips, is_non_square))

    # Walk from left to right through all jumps of the product u_p u_q.
    events = sorted([(x, 0) for x in P] + [(y, 1) for y in Q])
    u = [len(P) % 2, len(Q) % 2]
    jump = [0, 0]
    for _, k in events:
        before = u[0] * u[1]
        u[k] ^= 1
        jump[k] ^= before ^ (u[0] * u[1])
    require(u == [0, 0] and jump[1] == ell, ("boundary", p, q))
    require(jump[0] == cycle_bit(q, p), ("reverse", p, q))
    require((jump[0] ^ jump[1]) == cycle_bit(p, -1) * cycle_bit(q, -1),
            ("reflection product", p, q))
    return crossings, ell


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--limit", type=int, default=199)
    parser.add_argument("--pair", nargs=2, type=int, metavar=("P", "Q"))
    args = parser.parse_args()
    if args.pair:
        p, q = args.pair
        if not (p != q and min(p, q) > 2 and prime(p) and prime(q)):
            parser.error("P and Q must be distinct odd primes")
        for a, b in ((p, q), (q, p)):
            count, ell = check_pair(a, b)
            print(f"p={a} q={b} intersections={count} ell={ell} sign={(-1)**ell:+d}")
        return
    if args.limit < 5:
        parser.error("use a limit of at least 5")
    primes = [p for p in range(3, args.limit + 1, 2) if prime(p)]
    total = 0
    for p, q in permutations(primes, 2):
        check_pair(p, q)
        total += 1
    print(f"PASS: {len(primes)} odd primes, {total} ordered pairs, limit={args.limit}")
    print("Checks cover the finite formulas only, not the global ATC assumptions.")


if __name__ == "__main__":
    main()
