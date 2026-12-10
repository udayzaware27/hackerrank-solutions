# ──────────────────────────────────────────────────
# Link        https://www.hackerrank.com/challenges/most-commons/problem?isFullScreen=true
# Problem     Company Logo
# Difficulty  Medium
# Subdomain   Collections
# Platform    HackerRank
# Language    python3
# Status      Accepted
# Submitted   2026-12-10, 05:02 p.m.
# ──────────────────────────────────────────────────


#!/bin/python3

from collections import Counter

if __name__ == '__main__':
    s = input()

    count = Counter(s)

    result = sorted(count.items(), key=lambda x: (-x[1], x[0]))

    for char, frequency in result[:3]:
        print(char, frequency)
