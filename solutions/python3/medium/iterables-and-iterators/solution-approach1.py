# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/iterables-and-iterators/problem?isFullScreen=true
# Problem     Iterables and Iterators
# Difficulty  Medium
# Subdomain   Itertools
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-02, 04:18 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT

from itertools import combinations

n = int(input())
letters = input().split()
k = int(input())

comb = list(combinations(range(n), k))

count = 0

for item in comb:
    for i in item:
        if letters[i] == 'a':
            count += 1
            break

probability = count / len(comb)

print(f"{probability:.3f}")
