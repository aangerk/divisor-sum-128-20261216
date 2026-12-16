"""Sum of divisors sigma(X) for up to 128 integers below 2^62.

Factorisation: a primorial-gcd screen for the primes below 1000, a deterministic
Miller-Rabin test proven for every n < 2^64, an exact integer-square-root
shortcut (so squares of large primes/composites never reach Pollard), and
Pollard's rho in Brent's form with batched gcds and fresh constants on
restart. Sigma is built from prime exponents in exact integers, so sums
past 2^64 stay exact. Deterministic: no randomness, no clock.
"""
import os
import sys
from math import gcd, isqrt

# Primes below 1000 by a tiny sieve.
_sieve = bytearray(b"\x01") * 1000
_sieve[0:2] = b"\x00\x00"
for _i in range(2, 32):
    if _sieve[_i]:
        _sieve[_i * _i :: _i] = b"\x00" * len(_sieve[_i * _i :: _i])
SMALL = [i for i in range(1000) if _sieve[i]]
PRIMORIAL = 1
for _p in SMALL:
    PRIMORIAL *= _p

# Bases proven to decide primality for all n < 2^64 (Sinclair's set).
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if n % p == 0:
            return n == p
    d, s = n - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def pollard(n):
    """One nontrivial factor of composite n; Brent cycles, batched gcd."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:  # restart with a fresh constant if a cycle closes empty
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(32, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 32
            r <<= 1
        if g == n:  # batch overshot: replay it one step at a time
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(abs(x - ys), n)
        if g != n:
            return g
        c += 1


def sigma(x):
    """Sum of all positive divisors of x, from its prime exponents."""
    factors = {}
    n = x
    # One gcd against the primorial screens out every prime below 1000;
    # only when it hits do we walk the small primes to extract exponents.
    screen = gcd(n, PRIMORIAL)
    if screen > 1:
        for p in SMALL:
            if p * p > n:
                break
            if screen % p == 0:
                e = 0
                while n % p == 0:
                    n //= p
                    e += 1
                factors[p] = e
                if n == 1:
                    break

    def collect(m, mult):
        if m == 1:
            return
        if is_prime(m):
            factors[m] = factors.get(m, 0) + mult
            return
        r = isqrt(m)
        if r * r == m:  # exact square: factor the root once, double counts
            collect(r, mult * 2)
            return
        d = pollard(m)
        collect(d, mult)
        collect(m // d, mult)

    collect(n, 1)
    total = 1
    for p, e in factors.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    inputs = []
    if os.path.isdir("/input"):
        inputs = sorted(f for f in os.listdir("/input") if f.endswith(".in"))
    if inputs:
        with open(os.path.join("/input", inputs[0]), "rb") as fh:
            data = fh.read().split()
    else:  # local testing only; the grader always provides /input
        data = sys.stdin.buffer.read().split()
    if not data:
        return
    count = int(data[0])
    cache = {}
    lines = []
    for token in data[1 : 1 + count]:
        x = int(token)
        if x not in cache:
            cache[x] = sigma(x)
        lines.append(str(cache[x]))
    out = "\n".join(lines) + "\n"
    if inputs:
        os.makedirs("/output", exist_ok=True)
        name = inputs[0][:-3] + ".out"
        with open(os.path.join("/output", name), "w") as fh:
            fh.write(out)
    else:
        sys.stdout.write(out)


if __name__ == "__main__":
    main()
