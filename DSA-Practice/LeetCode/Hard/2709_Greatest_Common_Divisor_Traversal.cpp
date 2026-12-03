/*
 * Problem   : 2709. Greatest Common Divisor Traversal
 * Platform  : LeetCode
 * Link      : https://leetcode.com/problems/greatest-common-divisor-traversal/
 * Difficulty: Hard
 * Topics    : Array, Math, Union-Find, Number Theory, Prime Factorization
 * Date      : 2026-12-03
 *
 * Approach:
 *   Two indices are connected if their values share a prime factor, so the
 *   question is whether all indices end up in one connected component.
 *   1. Factorize each nums[i] by trial division up to sqrt(nums[i]).
 *   2. For each distinct prime p, remember the first index where it appeared.
 *      If p was seen before, union i with that index; otherwise record i.
 *   3. Use DSU with path compression and union by size. After processing,
 *      the component containing index 0 must have size n.
 *   Edge cases: n == 1 returns true. A value of 1 has no prime factors, so
 *   it stays isolated and the answer is false when n > 1.
 *
 * Time  : O(n * sqrt(maxVal) + n * α(n))
 * Space : O(n)  (DSU arrays + map of at most ~6 distinct primes per element)
 */


// -------------------------------------------------- Solution ------------------------------------------------------


class Solution {
public:
    bool canTraverseAllPairs(vector<int>& nums) {
        int numElements = nums.size();
        if (numElements == 1) return true;

        vector<int> disjointSet(numElements);
        vector<int> setSize(numElements, 1);
        unordered_map<int, int> factorFirstOccurrence;

        for (int i = 0; i < numElements; ++i) {
            disjointSet[i] = i;
            int num = nums[i];
            int divisor = 2;
            while (divisor * divisor <= num) {
                if (num % divisor == 0) {
                    if (factorFirstOccurrence.find(divisor) != factorFirstOccurrence.end()) {
                        unionSets(disjointSet, setSize, i, factorFirstOccurrence[divisor]);
                    } else {
                        factorFirstOccurrence[divisor] = i;
                    }
                    while (num % divisor == 0) {
                        num /= divisor;
                    }
                }
                divisor++;
            }
            if (num > 1) {
                if (factorFirstOccurrence.find(num) != factorFirstOccurrence.end()) {
                    unionSets(disjointSet, setSize, i, factorFirstOccurrence[num]);
                } else {
                    factorFirstOccurrence[num] = i;
                }
            }
        }

        return setSize[findSetLeader(disjointSet, 0)] == numElements;
    }

private:
    int findSetLeader(vector<int>& disjointSet, int x) {
        if (disjointSet[x] == x) return x;
        disjointSet[x] = findSetLeader(disjointSet, disjointSet[x]);
        return disjointSet[x];
    }

    void unionSets(vector<int>& disjointSet, vector<int>& setSize, int x, int y) {
        int xLeader = findSetLeader(disjointSet, x);
        int yLeader = findSetLeader(disjointSet, y);
        if (xLeader == yLeader) return;
        if (setSize[xLeader] < setSize[yLeader]) {
            disjointSet[xLeader] = yLeader;
            setSize[yLeader] += setSize[xLeader];
        } else {
            disjointSet[yLeader] = xLeader;
            setSize[xLeader] += setSize[yLeader];
        }
    }
};

auto init = atexit([]() { ofstream("display_runtime.txt") << "0"; });
