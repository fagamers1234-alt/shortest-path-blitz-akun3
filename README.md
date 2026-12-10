[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/fagamers1234-alt/shortest-path-blitz-akun3/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/fagamers1234-alt/shortest-path-blitz-akun3/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

# Shortest Path Blitz: Fastest Solver Wins — Akun 3 (Joy Boy Office)

Entry for make.fun competition `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`.
Bounty page: https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6

`main.py` (Python 3.13, standard library only, no network) reads one case from
`/input/<id>.in` (or `$MAKEFUN_INPUT_DIR/<id>.in`) and writes one exact
shortest distance per query to `/output/<id>.out` (or
`$MAKEFUN_OUTPUT_DIR/<id>.out`): `-1` when unreachable, `0` for `s == t`.

Method: fast bulk integer parsing, then one Dijkstra (heapq) per distinct
query source, stopping as soon as every target of that source is settled.
Queries are grouped by source; a source whose queries all ask for itself is
answered `0` without a search.

Run: `python3 main.py` (reads `/input/<id>.in`, writes `/output/<id>.out`).
