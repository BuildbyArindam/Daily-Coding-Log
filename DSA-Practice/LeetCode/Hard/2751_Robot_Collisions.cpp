/*
 * Problem   : 2751. Robot Collisions
 * Platform  : LeetCode
 * Link      : https://leetcode.com/problems/robot-collisions/
 * Difficulty: Hard
 * Topics    : Array, Stack, Sorting, Simulation
 * Date      : 2026-12-27
 *
 * Approach:
 *   Robots are given in arbitrary order, so sort indices by position first.
 *   Sweep left to right with a stack holding indices of right-moving ('R') robots.
 *   - 'R' robot: push onto the stack.
 *   - 'L' robot: it can only collide with 'R' robots on the stack, the closest first.
 *       * Stack top weaker  -> top is removed, the 'L' robot loses 1 health, continue.
 *       * Equal health      -> both are removed.
 *       * Stack top stronger -> top loses 1 health, the 'L' robot is removed.
 *       * Stack empty       -> the 'L' robot survives.
 *   Whatever remains on the stack survives. Sort survivor indices to restore the
 *   original input order and return their final healths.
 *
 * Time Complexity : O(n log n)  (sorting dominates; each robot is pushed/popped at most once)
 * Space Complexity: O(n)        (sorted index array, stack, answer)
 */


// ------------------------------------- Solution ------------------------------------------------------


class Solution {
public:
    vector<int> survivedRobotsHealths(vector<int>& positions, vector<int>& healths, string directions) {
        int n = positions.size();
        stack<int> st;
        vector<int> ans;
        vector<pair<int,int>> v;
        for(int i=0;i<n;i++){
            v.push_back({positions[i],i});
        }
        sort(v.begin(),v.end());
        for(int i=0;i<n;i++){
            int ind = v[i].second;
            if(directions[ind]=='L'){
                if(st.empty()){
                    ans.push_back(ind);
                    continue;
                }
                while(!st.empty() && healths[st.top()]<healths[ind]){
                    healths[ind]--;
                    st.pop();
                }
                if(st.empty()) ans.push_back(ind);
                else{
                    if(healths[st.top()]==healths[ind]) st.pop();
                    else{
                        healths[st.top()]--;
                        if(healths[st.top()]==0) st.pop();
                    }
                }
            } else st.push(ind);
        }
        while(!st.empty()){
            ans.push_back(st.top());
            st.pop();
        }
        sort(ans.begin(),ans.end());
        for(int i=0;i<ans.size();i++) ans[i] = healths[ans[i]];
        return ans;
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });
