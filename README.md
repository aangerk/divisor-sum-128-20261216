# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun · u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/aangerk/divisor-sum-128-20261216/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
[![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/aangerk/divisor-sum-128-20261216/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

For up to 128 integers `2 <= X <= 2^62 - 1`, write `sigma(X)` — the sum
of all positive divisors of `X`, 1 and `X` included — one per line,
inside a 0.75 s wall cap per test. See the bounty:
https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063

## Approach (`main.py`)

Sigma needs the prime factorisation, so the program factors each `X`:

- **Primorial-GCD screen:** one `gcd` against the product of the
  primes below 1000 (tiny sieve at startup) decides whether any small
  factor exists; only then are exponents extracted prime by prime.
  Smooth numbers finish here, large primes skip 168 trial divisions.
- **Deterministic Miller–Rabin** with the seven bases proven to decide
  every `n < 2^64`, so strong pseudoprimes and Carmichael numbers in
  the tests are judged correctly.
- **Exact square shortcut:** `math.isqrt` recovers perfect squares
  (prime squares, `(pq)^2`, fourth powers) by factoring the root
  twice — no floating point, no Pollard slog on a squared prime.
- **Pollard's rho, Brent form,** gcd batched every 32 steps, for the
  remaining hard composites; if a cycle closes without a factor it
  restarts with the next constant, so the known `x^2 + 1` restart
  cases still split.
- Sigma is the product of `(p^(e+1) - 1) / (p - 1)` in exact Python
  integers, so sums past `2^64` stay exact. Repeated inputs are
  cached; the program is fully deterministic (no randomness, no clock).

## I/O

Reads the single `/input/<id>.in` (first line `N`, then `N` integers)
and writes `/output/<id>.out`, one answer per line. With no `/input`
file it falls back to stdin/stdout for local testing.

## Run

```sh
printf '3\n12\n999999937\n1000000016000000063\n' | python3 main.py
# 28
# 999999938
# 1000000018000000080
```

## Tests

- Brute-force divisor sums for every `X` in `2..5000`, plus the public
  edge numbers (2^62 − 1, 2^62 − 57, 2^61, 3^39, large prime squares,
  pseudoprimes 2047 / 3215031751, Carmichael 561, the `2789 × 1277`
  restart case) checked against factorisations known by construction.
- A hard 128-number mix (near-2^31 semiprimes, prime powers, primes
  near 2^62, smooth numbers) timed locally well under the 0.75 s cap;
  figures in `STATUS.md`.

## License

MIT — see LICENSE.
