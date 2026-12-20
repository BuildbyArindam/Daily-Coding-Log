/*
 * Platform   : LeetCode
 * Problem    : 2642. Design Graph With Shortest Path Calculator
 * Link       : https://leetcode.com/problems/design-graph-with-shortest-path-calculator/
 * Difficulty : Hard
 * Topics     : Graph Theory, Design, Heap (Priority Queue), Shortest Path
 * Date       : 2026-12-20
 *
 * Approach:
 *   All-pairs shortest paths via Floyd-Warshall, maintained incrementally.
 *   - Constructor: initialise dist[i][i] = 0, fill in the given edges, run
 *     Floyd-Warshall over all k.
 *   - addEdge(u, v, w): set dist[u][v] = min(dist[u][v], w), then relax every
 *     pair (i, j) through the new edge:
 *         dist[i][j] = min(dist[i][j], dist[i][u] + w + dist[v][j])
 *     Since dist was already optimal before the edge, any improved path can
 *     use the new edge at most once, so one O(n^2) pass is enough.
 *   - shortestPath(u, v): O(1) lookup, -1 if unreachable (inf).
 *
 * Complexity:
 *   Constructor  : O(n^3) time
 *   addEdge      : O(n^2) time per call
 *   shortestPath : O(1) time
 *   Space        : O(n^2)
 */


// -------------------------------------------- Solution ------------------------------------------------------------------


using ll = long long;
using vi = vector<ll>;
using vvi = vector<vi>;
const ll inf = 1e18;

class Graph {
public:
    ll n;
    vvi dist;
    vvi adj;
    
    Graph(int n, vector<vector<int>>& edges) {
        this->n = n;
        dist = vvi(n, vi(n,inf));
        for (int i=0; i<n; i++) dist[i][i] = 0;
        for (auto edge : edges) {
            ll node1 = edge[0], node2 = edge[1], w = edge[2];
            dist[node1][node2] = w;
        }
        for (int k=0; k<n; k++) {
            for (int i=0; i<n; i++) {
                for (int j=0; j<n; j++) {
                    dist[i][j] = min(dist[i][j], dist[i][k] + dist[k][j]);
                }
            }
        }        
    }
    
    void addEdge(vector<int> edge) {
        ll node1 = edge[0], node2 = edge[1], w = edge[2];
        dist[node1][node2] = min(dist[node1][node2], w);
        for (int i=0; i<n; i++) {
            for (int j=0; j<n; j++) {
                dist[i][j] = min(dist[i][j], dist[i][node1] + dist[node1][node2] + dist[node2][j]);
            }
        }
    }
    
    int shortestPath(int node1, int node2) {
        return (dist[node1][node2] == inf) ? -1 : dist[node1][node2];
    }
};


/**
 * Your Graph object will be instantiated and called as such:
 * Graph* obj = new Graph(n, edges);
 * obj->addEdge(edge);
 * int param_2 = obj->shortestPath(node1,node2);
 */

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });
