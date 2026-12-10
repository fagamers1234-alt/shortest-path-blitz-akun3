# Shortest Path Blitz: Fastest Solver Wins — Akun 3 (Joy Boy Office)

Entry for make.fun competition `u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6`.

`main.py` (Python 3.13, standard library only, no network) reads one case from
`/input/<id>.in` (or `$MAKEFUN_INPUT_DIR/<id>.in`) and writes one exact
shortest distance per query to `/output/<id>.out` (or
`$MAKEFUN_OUTPUT_DIR/<id>.out`): `-1` when unreachable, `0` for `s == t`.

Method: fast bulk integer parsing, then one Dijkstra (heapq) per distinct
query source, stopping as soon as every target of that source is settled.
Queries are grouped by source; a source whose queries all ask for itself is
answered `0` without a search.
