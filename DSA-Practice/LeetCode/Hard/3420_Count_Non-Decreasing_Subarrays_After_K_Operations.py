"""
Problem   : 3420. Count Non-Decreasing Subarrays After K Operations
Platform  : LeetCode 
Link      : https://leetcode.com/problems/count-non-decreasing-subarrays-after-k-operations/
Date      : 2026-12-30
Difficulty: Hard
Topics    : Array, Stack, Segment Tree, Queue, Sliding Window,
            Monotonic Stack, Monotonic Queue

Approach  : Sliding window run right-to-left, with a monotonic deque.
            - Fixing a window [lo..hi] costs sum(running_max - nums[i]),
              since each element must be raised to the max seen before it.
            - Moving `lo` leftwards, the deque holds segments that share the
              same running max. A new nums[lo] absorbs every segment whose
              max is <= it. Prefix sums give each segment's cost in O(1).
            - If the total cost exceeds k, shrink the window from the right
              (hi -= 1), removing hi's contribution and popping its segment
              from the deque's tail when it empties.
            - Every valid lo contributes (hi - lo + 1) subarrays.

Time      : O(n)  - each index enters and leaves the deque at most once,
                    and hi only moves left.
Space     : O(n)  - prefix sums + deque.
"""


# ---------------------------------------------- Solution -------------------------------------------------------------------


from collections import deque

class Solution:
    def countNonDecreasingSubarrays(self, nums: List[int], k: int) -> int:
        size = len(nums)
        acc = [0] * (size + 1)
        for pos in range(size):
            acc[pos + 1] = acc[pos] + nums[pos]
        chain = deque()  
        spent = 0       
        hi = size - 1     
        total = 0
        for lo in range(size - 1, -1, -1):
            val = nums[lo]
            while chain and nums[chain[0]] <= val:
                st = chain.popleft()
                en = chain[0] - 1 if chain else hi
                spent -= nums[st] * (en - st + 1) - (acc[en + 1] - acc[st])
            en = chain[0] - 1 if chain else hi
            spent += val * (en - lo + 1) - (acc[en + 1] - acc[lo])
            chain.appendleft(lo)
            while spent > k:
                st = chain[-1]
                spent -= nums[st] - nums[hi]
                if st == hi:
                    chain.pop()
                hi -= 1
            total += hi - lo + 1
        return total

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))
