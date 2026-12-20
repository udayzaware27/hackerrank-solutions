-- ──────────────────────────────────────────────────
-- Link        https://www.hackerrank.com/challenges/print-prime-numbers/problem?isFullScreen=true
-- Problem     Print Prime Numbers
-- Difficulty  Medium
-- Subdomain   Alternative Queries
-- Platform    HackerRank
-- Language    mysql
-- Status      Accepted
-- Submitted   2026-12-20, 11:56 p.m.
-- ──────────────────────────────────────────────────

/*
Enter your query here.
*/
WITH RECURSIVE nums AS (
    SELECT 2 AS n
    UNION ALL
    SELECT n + 1
    FROM nums
    WHERE n < 1000
)
SELECT GROUP_CONCAT(a.n ORDER BY a.n SEPARATOR '&')
FROM nums a
WHERE NOT EXISTS (
    SELECT 1
    FROM nums b
    WHERE b.n <= SQRT(a.n)
      AND MOD(a.n, b.n) = 0
);
