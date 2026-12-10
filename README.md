# makefun-shortest-path-blitz

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/congcushop/makefun-shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/congcushop/makefun-shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Single-source shortest path solver in Python 3.13 (stdlib only): Dijkstra with a binary heap, queries grouped by source with early exit. Prints the minimum weight per query, or -1 when unreachable.

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>

## Bounty

- Bounty: Shortest Path Blitz: Fastest Solver Wins
- Prize: $2
- Deadline (Vietnam time): 06:00, 13 Dec 2026
- Source: `workspace/makefun/one-liners-2026-12-10-30.md`

## Solver

Dijkstra with a binary heap; queries grouped by source, one run per distinct source, early exit once every target of that source is settled. Node ids accepted 0-based or 1-based (adjacency sized N+1).

## Spec (I/O)

Dual I/O: one case from stdin (line 1 'N M Q', M lines 'u v w' directed non-negative, Q lines 's t') or one case per /input/<id>.in -> /output/<id>.out (grader mode). One line per query = min weight s->t, or -1 if unreachable.

## How to run

```bash
python3 main.py
```

## Sample

Input:

```
3 2 2
0 1 5
1 2 7
0 2
2 0
```

Output:

```
12
-1
```

## License

MIT — see `LICENSE`.
