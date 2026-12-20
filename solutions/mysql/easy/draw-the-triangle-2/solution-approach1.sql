-- ──────────────────────────────────────────────────
-- Link        https://www.hackerrank.com/challenges/draw-the-triangle-2/problem?isFullScreen=true
-- Problem     Draw The Triangle 2
-- Difficulty  Easy
-- Subdomain   Alternative Queries
-- Platform    HackerRank
-- Language    mysql
-- Status      Accepted
-- Submitted   2026-12-20, 11:55 p.m.
-- ──────────────────────────────────────────────────

/*
Enter your query here.
*/
SET @i = 0;
SELECT REPEAT('* ', @i := @i + 1)
FROM information_schema.tables
LIMIT 20;
