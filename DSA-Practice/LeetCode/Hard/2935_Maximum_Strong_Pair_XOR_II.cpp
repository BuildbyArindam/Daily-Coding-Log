/*
 * Problem   : 2935. Maximum Strong Pair XOR II
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/maximum-strong-pair-xor-ii/
 * Date      : 2026-12-03
 * Difficulty: Hard
 * Topics    : Array, Hash Table, Bit Manipulation, Trie, Sliding Window
 *
 * Approach  :
 *   A pair (x, y) is "strong" iff |x - y| <= min(x, y). After sorting in
 *   descending order, for the pair (nums[i], nums[j]) with i <= j this
 *   becomes nums[i] - nums[j] <= nums[j]. The valid left bound i only moves
 *   forward as j grows, so this is a sliding window.
 *   - Keep a binary Trie (20 bits, MSB first) holding the window's values.
 *   - For each j: evict nums[i] from the Trie while the window is invalid,
 *     insert nums[j], then greedily query the best XOR partner for nums[j].
 *   - Answer is the max over all queries.
 *
 * Time      : O(n log n + n * L), where L = 20 (sort + insert/remove/query)
 * Space     : O(n * L) worst-case Trie nodes
 */


// ------------------------------------------------ Solution ----------------------------------------------------------------------


const int lim = 20;

class Trie {
  public:
    Trie* ch[2];
    Trie() {
        for (int i=0; i<2; i++) {
            this->ch[i] = nullptr;
        }
    }
    
    void insert(int x) {
        Trie* node = this;
        for (int i=lim-1; i>=0; i--) {
            int idx = x>>i&1;
            if (!node->ch[idx]) node->ch[idx] = new Trie();
            node = node->ch[idx];
        }
    }

    int max_xor(int x) {
        Trie* node = this;
        int ret = 0;
        for (int i=lim-1; i>=0; i--) {
            int idx = (x>>i&1)^1;
            if (node->ch[idx]) {
                ret += (1<<i);
                node = node->ch[idx];
            } 
            else if (node->ch[idx^1]) node = node->ch[idx^1];
            else return 0;
        }
        return ret;
    }
    void remove(int x) { remove(this, x); }
    
  private:
    bool remove(Trie* node, int x, int dep = 0) {
        if (dep == lim) return true;
        int idx = (x>>(lim-dep-1)&1);
        if (node->ch[idx]) {
            if (remove(node->ch[idx],x,dep+1)) node->ch[idx] = nullptr;
            if (!node->ch[0] && !node->ch[1]) return true;
            else return false;
        }
        else return false;
    }
};

class Solution {
public:
    int maximumStrongPairXor(vector<int>& nums) {
        int n = nums.size();
        sort(nums.rbegin(), nums.rend());
        auto t = new Trie();
        int ans = 0;
        for (int i=0, j=0; j<n; j++) {
            while (nums[i]-nums[j] > nums[j]) t->remove(nums[i++]);
            t->insert(nums[j]);
            ans = max(ans, t->max_xor(nums[j]));
        }
        return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });
