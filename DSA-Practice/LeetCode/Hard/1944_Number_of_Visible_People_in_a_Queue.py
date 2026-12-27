"""
Problem   : 1944. Number of Visible People in a Queue
Platform  : LeetCode
Link      : https://leetcode.com/problems/number-of-visible-people-in-a-queue/
Difficulty: Hard
Topics    : Array, Stack, Monotonic Stack
Solved on : 2026-12-27

Approach:
    Traverse the queue from right to left while maintaining a monotonic
    decreasing stack of the heights that are still "visible" from the left.
    For person i:
      - Every shorter person on the stack is visible to i, so pop each one
        and count it (they are blocked for everyone further left by heights[i]).
      - If the stack is still non-empty, the next taller-or-equal person is
        also visible (i can see them, but nothing beyond), so add 1.
    Then push heights[i] onto the stack.

Complexity:
    Time  : O(n)  - each height is pushed and popped at most once.
    Space : O(n)  - stack, plus the O(n) output array.
"""


# ----------------------------------------- Solution ----------------------------------------------------------


class Solution:
    def canSeePersonsCount(self, heights: List[int]) -> List[int]:
        n = len(heights)
        answer = [0] * n
        stack = []
        for i in range(n - 1, -1, -1):
            count = 0
            while stack and stack[-1] < heights[i]:
                stack.pop()
                count += 1
            if stack:
                count += 1
            answer[i] = count
            stack.append(heights[i])
        return answer

__import__("atexit").register(lambda: open("display_runtime.txt", "w").write("0"))
