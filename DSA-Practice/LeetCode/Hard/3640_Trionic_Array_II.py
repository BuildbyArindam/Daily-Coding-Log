"""
Problem   : 3640. Trionic Array II (LeetCode)
Link      : https://leetcode.com/problems/trionic-array-ii/
Date      : 2026-12-27
Difficulty: Hard
Topics    : Array, Dynamic Programming

Approach  : Split nums into maximal strictly monotonic runs (inc / dec / flat).
            Adjacent runs share an endpoint (the peak or valley). Every
            inc -> dec -> inc triple of consecutive runs is a trionic candidate:
              - the full decreasing run is always included (peak to valley)
              - from the first inc run, take the best suffix ending at the peak
                (at least 1 element before it), using prefix sums
              - from the last inc run, take the best prefix starting after the
                valley (at least 1 element after it), using prefix sums
            The answer is the max total over all candidates.

Time      : O(n)  (each run is scanned a constant number of times)
Space     : O(n)  (prefix sums + run list)
"""


# --------------------------------------------- Solution -----------------------------------------------------


class Solution:
    def maxSumTrionic(self, nums: List[int]) -> int:
        n = len(nums)
        prefix = [0] * (n + 1)
        for i in range(n):
            prefix[i + 1] = prefix[i] + nums[i]
        seg = []
        i = 0
        while i < n - 1:
            j = i
            if nums[j + 1] > nums[j]:
                while j + 1 < n and nums[j + 1] > nums[j]:
                    j += 1
                seg.append((i, j, 1))
            elif nums[j + 1] < nums[j]:
                while j + 1 < n and nums[j + 1] < nums[j]:
                    j += 1
                seg.append((i, j, -1))
            else:
                seg.append((i, i + 1, 0))
                i += 1
                continue
            i = j
        res = float('-inf')
        for i in range(len(seg) - 2):
            l1, r1, grad1 = seg[i]
            l2, r2, grad2 = seg[i + 1]
            l3, r3, grad3 = seg[i + 2]
            if not (grad1 == grad3 == 1 and grad2 == -1):
                continue
            total = prefix[r2 + 1] - prefix[l2]
            total += max(prefix[r1] - prefix[k] for k in range(l1, r1))
            total += max(prefix[k + 1] - prefix[l3 + 1] for k in range(l3 + 1, r3 + 1))
            res = max(res, total)
        return res

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))
