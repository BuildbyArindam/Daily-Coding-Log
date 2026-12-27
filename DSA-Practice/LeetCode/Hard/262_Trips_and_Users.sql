/*
 * Problem   : 262. Trips and Users
 * Platform  : LeetCode 
 * Difficulty: Hard
 * Topic     : Database
 * Link      : https://leetcode.com/problems/trips-and-users/
 * Date      : 2026-12-27
 *
 * Approach  :
 *   - Join Trips with Users twice (as client and as driver) so both
 *     parties can be checked against the banned flag.
 *   - Keep only trips where client AND driver are unbanned and the
 *     request_at date is within 2013-10-01 to 2013-10-03.
 *   - Group by day; cancellation rate = cancelled trips / total trips.
 *     In MySQL, a boolean expression evaluates to 1 or 0, so
 *     SUM(status IN (...)) counts cancellations directly.
 *   - ROUND the rate to 2 decimal places.
 *
 * Time      : O(T + U) for the joins (hash/index lookups on users_id),
 *             plus O(T) for filtering and grouping.
 * Space     : O(D) for the group-by aggregation (D = distinct days, max 3 here),
 *             excluding join buffers.
 */


------------------------------------------- Solution ------------------------------------------------------


SELECT
    t.request_at AS Day,
    ROUND(
        SUM(t.status IN ('cancelled_by_client', 'cancelled_by_driver')) 
        / COUNT(*),
        2
    ) AS `Cancellation Rate`
FROM Trips t
JOIN Users c
    ON t.client_id = c.users_id
JOIN Users d
    ON t.driver_id = d.users_id
WHERE
    c.banned = 'No'
    AND d.banned = 'No'
    AND t.request_at BETWEEN '2013-10-01' AND '2013-10-03'
GROUP BY t.request_at;
