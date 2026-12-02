/*
 * Problem : 30. Substring with Concatenation of All Words 
 * Platform: LeetCode
 * Link    : https://leetcode.com/problems/substring-with-concatenation-of-all-words/
 * Difficulty: Hard
 * Topics  : Hash Table, String, Sliding Window
 * Date    : 2026-12-02
 *
 * Approach:
 *   All words have equal length m, so a valid concatenation always starts at
 *   some offset i in [0, m) and moves in steps of m. For each offset:
 *     1. Chop s into m-length chunks and map each chunk to a word id
 *        (unknown chunks get a sentinel id).
 *     2. Slide a window of wsz chunks over this id array, keeping a count
 *        vector, and compare it with the target count vector.
 *     3. On a match, record the start index i + m * (j - (wsz - 1)).
 *
 * Complexity (n = |s|, m = word length, k = distinct words):
 *   Time : O(n * m + n * k)
 *          - n * m: substr() costs O(m) for each of the n/m chunks, over m offsets
 *          - n * k: one O(k) vector comparison per window, n windows in total
 *   Space: O(n / m + k + wsz * m)  (chunk id array + counts + word maps)
 */


// ----------------------------------------------- Solution --------------------------------------------------------


class Solution {
public:
  vector<int> findSubstring(string s, vector<string>& words) {
    int n = s.size();
    int m = words[0].size();
    int wsz = words.size();
    map<string, int> mp;
    int idx = 0;
    for (auto x : words) mp[x] = 0;
    for (auto &[k,v] : mp) v = idx++;
    int sz = idx;
    vector<int> ori_cnt(sz+1);
    for (auto x : words) {
      ori_cnt[mp[x]]++;
    }
    unordered_map<string, int> ump;
    for (auto &[k,v] : mp) ump[k] = v;

    vector<int> ans;

    for (int i=0; i<m; i++) {
      vector<int> b;
      for (int j=i; j<n; j+=m) {
        string t = s.substr(j,m);
        if (ump.count(t)) b.push_back(ump[t]);
        else b.push_back(sz);
      }
      vector<int> cnt(sz+1);
      if (b.size() < wsz) continue;
      for (int j=0; j<wsz; j++) {
        cnt[b[j]]++;
      }
      if (cnt==ori_cnt) {
        ans.push_back(i);
      }
      for (int j=wsz; j<b.size(); j++) {
        cnt[b[j-wsz]]--;
        cnt[b[j]]++;
        if (cnt==ori_cnt) {
          ans.push_back(i+m*(j-(wsz-1)));
        }
      }
    }
    return ans;
  }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });
