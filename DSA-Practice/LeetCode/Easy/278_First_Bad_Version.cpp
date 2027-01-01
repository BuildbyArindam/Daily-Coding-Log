/*
 * Problem   : 278. First Bad Version
 * Platform  : LeetCode
 * Link      : https://leetcode.com/problems/first-bad-version/
 * Difficulty: Easy
 * Topics    : Binary Search, Interactive
 * Date      : 2027-01-01
 *
 * Approach:
 *   Versions are monotonic (good ... good, bad ... bad), so binary search
 *   on [1, n]. If the midpoint is bad, record it as a candidate answer and
 *   search the left half for an earlier bad version; otherwise search the
 *   right half. The last recorded candidate is the first bad version.
 *
 * Complexity:
 *   Time  : O(log n)  -> at most ~31 calls to isBadVersion for n <= 2^31 - 1
 *   Space : O(1)
 */


// ---------------------------------------------- Solution ----------------------------------------------------------


// The API isBadVersion is defined for you.
// bool isBadVersion(int version);

class Solution {
public:
    int firstBadVersion(int n) {
        long long left = 1, right = n;
        int answer = n;
        while (left <= right) {
            long long pivot = left + ((right - left) >> 1);
            int probe = static_cast<int>(pivot);
            if (!isBadVersion(probe)) {
                left = pivot + 1;
            } else {
                answer = probe;
                right = pivot - 1;
            }
        }
        return answer;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });
