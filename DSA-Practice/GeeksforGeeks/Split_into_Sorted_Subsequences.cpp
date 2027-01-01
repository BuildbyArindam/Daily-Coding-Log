/*
 * Problem   : Split into Sorted Subsequences
 * Platform  : GeeksforGeeks 
 * Link      : https://www.geeksforgeeks.org/problems/split-into-subsequences/1
 * Date      : 2027-01-01
 * Difficulty: Medium
 * Topics    : Greedy, Binary Search, Dynamic Programming, Set
 *
 * Approach:
 *   The minimum number of strictly decreasing subsequences needed to cover
 *   the array equals the length of the longest non-decreasing subsequence
 *   (Dilworth's theorem). So we maintain a "tails" array as in patience
 *   sorting. For each element, binary search for the first tail strictly
 *   greater than it (upper_bound) and replace it. If none exists, append.
 *   The final size of tails is the answer.
 *
 * Time Complexity  : O(N log N)
 * Space Complexity : O(N)
 */


// ------------------------------------------------ Solution ----------------------------------------------------------


class Solution {
  public:
    int minDecreasingSub(vector<int>& A) {
        // code here
        vector<int> tail;
        tail.reserve(A.size());
        for (int pos = 0; pos < (int)A.size(); ++pos) {
            int cur = A[pos];
            int l = 0, r = (int)tail.size();
            while (l < r) {
                int m = l + (r - l) / 2;
                if (tail[m] > cur) r = m;
                else l = m + 1;
            }
            if (l == (int)tail.size()) tail.push_back(cur);
            else tail[l] = cur;
        }
        return (int)tail.size();
    }
};
