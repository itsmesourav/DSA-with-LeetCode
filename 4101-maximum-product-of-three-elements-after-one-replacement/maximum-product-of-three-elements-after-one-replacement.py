
from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()

        k = 100000

        # Two smallest and two largest
        candidates = [
            nums[0] * nums[1],
            nums[0] * nums[-1],
            nums[-2] * nums[-1]
        ]

        best = max(abs(x) for x in candidates)

        return k * best
