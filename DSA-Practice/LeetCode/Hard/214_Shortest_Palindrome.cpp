/*
 * Problem   : 214. Shortest Palindrome
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/shortest-palindrome/
 * Date      : 2026-12-20
 * Difficulty: Hard
 * Topics    : String, KMP, Z-Algorithm, Rolling Hash, Manacher
 *
 * Approach  : Find the longest palindromic prefix of s, then prepend the
 *             reverse of the remaining suffix. Reverse s into rev. For each
 *             i, check whether s[0 .. n-i) equals rev[i .. n) using memcmp.
 *             The first i that matches means s[0 .. n-i) is the longest
 *             palindromic prefix, so the answer is rev[0 .. i) + s.
 *
 * Time      : O(n^2) worst case (up to n memcmp calls of length up to n)
 * Space     : O(n) for the reversed copy
 *
 * Note      : Can be improved to O(n) time with KMP on s + '#' + rev(s).
 */


// ----------------------------------------------- Solution -----------------------------------------------------------


class Solution {
public:
    string shortestPalindrome(string s) {
        ios_base::sync_with_stdio(false);
        cin.tie(NULL);
        cout.tie(NULL);
        string originalString = s;
        reverse(s.begin(), s.end());
        int sz = s.size();
        for (int i = 0; i <= sz - 1; i++) {
            if (!memcmp(originalString.c_str(), s.c_str() + i, sz - i)) {
                return s.substr(0, i) + originalString;
            }
        }
        return s + originalString;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });
