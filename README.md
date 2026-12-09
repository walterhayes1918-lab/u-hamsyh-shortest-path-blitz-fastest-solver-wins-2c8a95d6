# Shortest Path Blitz: Fastest Solver Wins

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/walterhayes1918-lab/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/walterhayes1918-lab/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Exact shortest paths for large sparse directed graphs with non-negative integer weights. Queries sharing a source share one Dijkstra run that stops when its targets settle; a lone query runs bidirectional Dijkstra over forward and reverse adjacency; 0/1 weights switch to a deque-based 0-1 BFS. Node ids may be 0-based or 1-based.

```bash
python3 main.py < case.txt
```

Unreachable targets print -1; a query from a node to itself prints 0.
