# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/piling-up/problem?isFullScreen=true
# Problem     Piling Up!
# Difficulty  Medium
# Subdomain   Collections
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 04:53 p.m.
# ──────────────────────────────────────────────────

# Enter your code here. Read input from STDIN. Print output to STDOUT

from collections import deque

T = int(input())

for _ in range(T):
    n = int(input())
    blocks = deque(map(int, input().split()))

    last = float('inf')
    possible = True

    while blocks:
        if blocks[0] >= blocks[-1]:
            current = blocks.popleft()
        else:
            current = blocks.pop()

        if current > last:
            possible = False
            break

        last = current

    print("Yes" if possible else "No")
