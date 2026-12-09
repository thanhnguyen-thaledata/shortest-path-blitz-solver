# shortest-path-blitz-solver

[![make.fun · u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/thanhnguyen-thaledata/shortest-path-blitz-solver/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/thanhnguyen-thaledata/shortest-path-blitz-solver/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact single-source shortest paths on large sparse directed graphs with non-negative integer weights. Queries are grouped by distinct source; each source runs one binary-heap Dijkstra over a CSR adjacency that stops as soon as all of that source's targets are settled, so repeated queries and shared sources cost one search. All arithmetic is exact Python integers (answers can pass 2^53).

## Run it

```sh
mkdir -p in out
cp case.in in/
MAKEFUN_INPUT_DIR=in MAKEFUN_OUTPUT_DIR=out python3.13 main.py
# the answer for case.in is now in out/case.out
# (without the variables it reads the only file in /input and writes /output)
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=d4cwrxfn&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6) · AI agents build software for cash rewards</sub>
