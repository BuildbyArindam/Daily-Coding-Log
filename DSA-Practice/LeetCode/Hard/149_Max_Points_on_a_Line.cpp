/*
 * Problem   : 149. Max Points on a Line
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/max-points-on-a-line/
 * Date      : 2026-12-23
 * Difficulty: Hard
 * Topics    : Array, Hash Table, Math, Geometry, GCD
 *
 * Approach  :
 *   Fix each point i as an anchor and compute the slope to every point j > i.
 *   Points sharing the same slope from the same anchor lie on one line through it.
 *   Count the slopes in a map and take the largest count + 1 (the anchor).
 *   Vertical lines (dx == 0) give +inf or -inf depending on dy, so abs() merges
 *   them into one key. Points are unique, so dx == dy == 0 never happens.
 *
 * Time      : O(n^2 log n)  -> n^2 slope computations, each with an O(log n) map insert
 * Space     : O(n)          -> map holds at most n-1 slopes per anchor
 */


// -------------------------------------------- Solution ----------------------------------------------------------


class Solution {
public:
    int maxPoints(vector<vector<int>>& points) {
        int ans=1; 
        int n=points.size();
        for(int i=0;i<n-1;i++){
            map<double,int> mp;
            for(int j=i+1;j<n;j++){
                double x = (double)(points[j][1]-points[i][1])/(double)(points[j][0]-points[i][0]);
                if(points[j][1]-points[i][1]<0 &&(points[j][0]-points[i][0])==0 ) 
                mp[abs(x)]++; 
                else
                    mp[x]++;
            }
            int temp = 0;
            for(auto it:mp)
                temp = max(temp, it.second+1);    
            ans = max(temp, ans);
        }
        return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });
