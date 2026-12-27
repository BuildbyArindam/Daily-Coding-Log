/*
 * Problem:    601. Human Traffic of Stadium
 * Platform:   LeetCode
 * Link:       https://leetcode.com/problems/human-traffic-of-stadium/
 * Difficulty: Hard
 * Topics:     Database, Window Functions, Gaps and Islands
 * Solved on:  2026-12-27
 *
 * Approach:
 *   Gaps-and-islands technique.
 *   1. Keep only rows with people >= 100.
 *   2. Compute id - ROW_NUMBER() OVER (ORDER BY id). Consecutive ids in the
 *      filtered set share the same value, which identifies each "island".
 *   3. Keep islands with at least 3 rows (HAVING COUNT(*) >= 3).
 *   4. Join back to the filtered rows and sort by visit_date.
 *
 * Time Complexity:  O(N log N), dominated by the window function sort.
 * Space Complexity: O(N) for the intermediate CTE results.
 */


----------------------------------------- Solution ---------------------------------------------------------


WITH filtered AS (
    SELECT
        id,
        visit_date,
        people,
        id - ROW_NUMBER() OVER (ORDER BY id) AS grp
    FROM Stadium
    WHERE people >= 100
),
valid_groups AS (
    SELECT grp
    FROM filtered
    GROUP BY grp
    HAVING COUNT(*) >= 3
)
SELECT
    f.id,
    f.visit_date,
    f.people
FROM filtered f
JOIN valid_groups v
    ON f.grp = v.grp
ORDER BY f.visit_date;
