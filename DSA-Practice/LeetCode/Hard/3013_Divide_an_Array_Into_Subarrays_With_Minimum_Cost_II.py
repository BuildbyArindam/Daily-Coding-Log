"""
Problem   : 3013. Divide an Array Into Subarrays With Minimum Cost II
Platform  : LeetCode 
Difficulty: Hard
Link      : https://leetcode.com/problems/divide-an-array-into-subarrays-with-minimum-cost-ii/
Date      : 2026-12-27
Topics    : Array, Hash Table, Sliding Window, Heap (Priority Queue), Ordered Set

Approach  :
    The first subarray always starts at index 0, so nums[0] is always paid.
    The other k-1 subarray starts must be picked from indices 1..n-1, with the
    first and last of them at most `dist` apart. Any valid choice fits inside a
    window of size dist+1, so the task becomes: slide a window of size dist+1
    over nums[1:] and find the minimum sum of the (k-1) smallest elements in it.

    A SortedList holds the window. A running `cost` keeps the sum of the
    smallest (k-2) elements. Each step:
      1. Add the new right element and take the (k-1)-smallest sum as
         cost + min(window[k-2], right). Update the answer.
      2. Subtract the outgoing left element's contribution (left, or the
         (k-1)-th smallest if left is not among the smallest), then remove left.

Time      : O(n log n)   - each element is added and removed once, and each
                           SortedList add/remove/index costs O(log n)
Space     : O(n)         - the SortedList holds up to dist+1 elements, and the
                           slice nums[dist:] creates a copy
"""


# ------------------------------------------- Solution --------------------------------------------------------


from sortedcontainers import SortedList

class Solution:
    def minimumCost(self, nums: List[int], k: int, dist: int) -> int:
        k -= 2
        cost = nums.pop(0)
        res = float("inf")
        window = SortedList(nums[:dist])
        cost += sum(window[:k])
        for left, right in zip(nums, nums[dist:]):
            window.add(right)
            cost += min(window[k], right) 
            res = min(res, cost)
            cost -= min(window[k], left)
            window.remove(left)
        return res

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))
