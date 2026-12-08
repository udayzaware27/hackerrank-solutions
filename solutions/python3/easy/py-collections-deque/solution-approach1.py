# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/py-collections-deque/problem?isFullScreen=true
# Problem     Collections.deque()
# Difficulty  Easy
# Subdomain   Collections
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-08, 09:35 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT

from collections import deque

d = deque()

n = int(input())

for _ in range(n):
    operation = input().split()

    if operation[0] == "append":
        d.append(operation[1])
    elif operation[0] == "appendleft":
        d.appendleft(operation[1])
    elif operation[0] == "pop":
        d.pop()
    elif operation[0] == "popleft":
        d.popleft()

print(*d)
