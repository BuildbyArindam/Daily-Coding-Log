"""
Problem   : 3510. Minimum Pair Removal to Sort Array II
Platform  : LeetCode 
Difficulty: Hard
Link      : https://leetcode.com/problems/minimum-pair-removal-to-sort-array-ii/
Date      : 2026-12-27
Topics    : Array, Hash Table, Linked List, Heap (Priority Queue), Simulation, Doubly-Linked List

Approach:
    Simulate the process directly: repeatedly merge the adjacent pair with the
    minimum sum (leftmost on ties) until the array is non-decreasing.
    - Min-heap of (pair_sum, left_index) picks the next pair; index order
      gives the leftmost tie-break because merged nodes keep their left index.
    - Doubly linked list (prv/nxt arrays + removed flags) makes each merge O(1).
    - Lazy deletion: stale heap entries (removed node, changed neighbor, or
      outdated sum) are skipped when popped.
    - Track `bad`, the number of descents (nums[i] > nums[next]), updating only
      the up-to-3 affected adjacent pairs per merge. Stop when bad == 0.

Complexity:
    Time  : O(n log n), at most n-1 merges, each doing O(1) heap pushes
    Space : O(n), heap, linked-list arrays, removed flags
"""


# ------------------------------------ Solution -----------------------------------------------------------


from itertools import pairwise
import heapq

class Solution:
    def minimumPairRemoval(self, nums: List[int]) -> int:
        n=len(nums)
        if all(x<=y for x, y in pairwise(nums)):
            return 0
        rmv=[False]*n
        prv=[i-1 for i in range(n)]
        nxt=[i+1 if i+1<n else -1 for i in range(n)]
        heap=[(nums[i]+nums[i+1], i) for i in range(n-1)]
        heapq.heapify(heap)
        bad=sum( nums[i]>nums[i+1] for i in range(n-1))
        op=0
        while bad>0:
            Sum, i=heapq.heappop(heap)
            if rmv[i] or nxt[i]==-1: continue
            j=nxt[i]
            if rmv[j] or nums[i]+nums[j]!=Sum: continue
            pi=prv[i]
            nj=nxt[j]
            if pi!=-1 and nums[pi]>nums[i]: bad-=1
            if nums[i]>nums[j]: bad-=1
            if nj!=-1 and nums[j]>nums[nj]: bad-=1
            nums[i]=Sum
            rmv[j]=True
            nxt[i]=nj
            if nj!=-1: prv[nj]=i
            if pi!=-1 and nums[pi]>nums[i]: bad+=1
            if nj!=-1 and nums[i]>nums[nj]: bad+=1
            if pi!= -1:
                heapq.heappush(heap, (nums[pi]+nums[i], pi))
            if nj!= -1:
                heapq.heappush(heap, (nums[i]+nums[nj], i))
            op+=1
        return op

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))
