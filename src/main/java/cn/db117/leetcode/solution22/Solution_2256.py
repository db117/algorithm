from math import inf
from typing import List


class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:
        n = len(nums)
        total = sum(nums)

        min_diff = inf
        s = 0
        ans = 0
        for i in range(n - 1):
            s += nums[i]
            diff = abs(s // (i + 1) - (total - s) // (n - i - 1))
            if diff < min_diff:
                ans = i
                min_diff = diff

        # i = n-1
        diff = total // n
        if diff < min_diff:
            ans = n - 1

        return ans
