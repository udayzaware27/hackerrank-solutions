# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/maximize-it/problem?isFullScreen=true
# Problem     Maximize It!
# Difficulty  Hard
# Subdomain   Itertools
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-03, 09:49 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT

from itertools import product

K, M = map(int, input().split())

lists = []

for _ in range(K):
    values = list(map(int, input().split()))
    lists.append(values[1:])

result = 0

for combination in product(*lists):
    value = sum(x ** 2 for x in combination) % M
    result = max(result, value)

print(result)
