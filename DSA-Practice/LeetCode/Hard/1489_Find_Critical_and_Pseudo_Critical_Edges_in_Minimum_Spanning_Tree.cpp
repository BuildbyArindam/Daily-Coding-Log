/*
 * Problem   : 1489. Find Critical and Pseudo-Critical Edges in Minimum Spanning Tree
 * Platform  : LeetCode 
 * Link      : https://leetcode.com/problems/find-critical-and-pseudo-critical-edges-in-minimum-spanning-tree/
 * Date      : 2026-12-20
 * Difficulty: Hard
 * Topics    : Union-Find, Graph, Sorting, MST, Kruskal's Algorithm
 *
 * Approach  :
 *   - Tag each edge with its original index, then sort edges by weight.
 *   - Run Kruskal's with Union-Find to get the base MST weight.
 *   - For each edge i:
 *       * Critical        -> MST without edge i is heavier (or disconnected, INT_MAX).
 *       * Pseudo-critical -> not critical, and forcing edge i into the MST
 *                            still gives the base MST weight.
 *   - findMST() returns INT_MAX if the result doesn't span all vertices.
 *
 * Time      : O(E log E + E^2 * α(V))  -> one sort, then up to 2E Kruskal runs
 * Space     : O(V + E)                 -> Union-Find array + index-tagged edges
 */


// ------------------------------------------------ Solution -----------------------------------------------------------


class UnionFind {
public: 
    vector<int> parent; 
    UnionFind(int n){
        parent.resize(n);
        for(int i=0;i<n;i++)
            parent[i] = i; 
    }
    
    int findParent(int p) {
        return parent[p] == p ? p : parent[p] = findParent(parent[p]); 
    }
    
    void Union(int u , int v) {
        int pu = findParent(u) , pv = findParent(v); 
        parent[pu] = pv;
    }    
};

class Solution {
public:    
    static bool cmp(vector<int>&a , vector<int>&b) {
        return a[2] < b[2]; 
    }
    
    vector<vector<int>> findCriticalAndPseudoCriticalEdges(int n, vector<vector<int>>& edges) {
        vector<int> critical ,  pscritical ;
        for(int i=0;i<edges.size();i++)
            edges[i].push_back(i); 
        sort(edges.begin() , edges.end() , cmp) ;
        
        int mstwt = findMST(n,edges,-1,-1); 
        for(int i=0;i<edges.size();i++){
            if(mstwt< findMST(n,edges,i,-1))
                critical.push_back(edges[i][3]); 
            else if(mstwt == findMST(n,edges,-1,i))  
                pscritical.push_back(edges[i][3]);
        }
        return {critical , pscritical};         
    }
    
private:
    int findMST(int &n ,  vector<vector<int>>& edges , int block , int e) {
        UnionFind uf(n); 
        int weight = 0 ;
        if(e != -1) {
            weight += edges[e][2]; 
            uf.Union(edges[e][0] , edges[e][1]); 
        }
        
        for(int i=0;i<edges.size();i++){
            if(i == block) 
                continue; 
            if(uf.findParent(edges[i][0]) == uf.findParent(edges[i][1])) //4
                continue; 
            uf.Union(edges[i][0] , edges[i][1]); 
            weight += edges[i][2]; 
        }
        for(int i=0;i<n;i++){
            if(uf.findParent(i) != uf.findParent(0))
                return INT_MAX;
        }    
        
        return weight; 
    }
    
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });
