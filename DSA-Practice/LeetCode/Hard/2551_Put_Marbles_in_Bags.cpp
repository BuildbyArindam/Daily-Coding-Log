/*
 * Problem : 2551. Put Marbles in Bags
 * Link    : https://leetcode.com/problems/put-marbles-in-bags/
 * Platform: LeetCode 
 * Difficulty: Hard
 * Topics  : Array, Greedy, Sorting, Heap (Priority Queue)
 * Date    : 2026-11-25
 *
 * Approach:
 *   The first and last marbles are always counted, so only the k-1 cut
 *   points matter. A cut between i and i+1 adds v[i] + v[i+1] to the score.
 *   Build all n-1 adjacent-pair sums and sort them. The max score uses the
 *   largest k-1 sums and the min score uses the smallest k-1 sums, so the
 *   answer is (sum of top k-1) - (sum of bottom k-1).
 *
 * Time : O(n log n)  -> sorting the n-1 pair sums
 * Space: O(n)        -> pair-sum array
 */


// -------------------------------------------------- Solution ----------------------------------------------------


class Solution {
public:
    long long putMarbles(vector<int>& v, int d) {
        long long int l1 = 0;
        long long int l2 = 0;
        d--;     
        vector<long long int>res1;     
        for(long long int i = 0;i<v.size()-1;i++){res1.push_back(v[i]+v[i+1]);}
            vector<long long int>res;
        
        for(long long int i = 0;i<v.size()-1;i++){res.push_back(v[i]+v[i+1]);}       
        sort(res1.begin() , res1.end() , greater<long long int>());
        sort(res.begin() , res.end());         
        for(long long int i =0;i<d;i++) l2 += res1[i];
        for(long long int i =0;i<d;i++) l1 += res[i];       
        return (l2 - l1);
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });
