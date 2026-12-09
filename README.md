# 0/1 Knapsack Blitz: Fastest Solver Wins

Exact 0/1 knapsack solver in Python 3.13, standard library only, for the make.fun bounty u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313.

The program reads a batch from `/input/<id>.in` and writes one answer per case to `/output/<id>.out`. Per case it picks the cheapest exact method: sum when every usable item fits, meet-in-the-middle when n is at most 30 and both DPs are expensive, otherwise a DP over capacity or a DP over value, whichever is cheaper.
