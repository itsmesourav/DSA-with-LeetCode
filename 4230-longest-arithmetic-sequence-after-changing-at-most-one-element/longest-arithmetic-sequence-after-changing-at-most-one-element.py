from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        
        # left[i]: length of longest arithmetic subarray ending at i
        left = [1] * n
        left[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
                left[i] = left[i - 1] + 1
            else:
                left[i] = 2
                
        # right[i]: length of longest arithmetic subarray starting at i
        right = [1] * n
        right[n - 2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
                right[i] = right[i + 1] + 1
            else:
                right[i] = 2
                
        # Maximum without any changes (or just extending by 1 from either side)
        ans = max(left)
        
        for i in range(n):
            # Case 1: Replace nums[i] to extend the left subarray
            if i > 0:
                ans = max(ans, left[i - 1] + 1)
            # Case 2: Replace nums[i] to extend the right subarray
            if i < n - 1:
                ans = max(ans, right[i + 1] + 1)
            # Case 3: Replace nums[i] to bridge nums[i - 1] and nums[i + 1]
            if 0 < i < n - 1:
                diff = nums[i + 1] - nums[i - 1]
                if diff % 2 == 0:
                    d = diff // 2
                    left_len = left[i - 1] if (i >= 2 and nums[i - 1] - nums[i - 2] == d) else 1
                    right_len = right[i + 1] if (i + 2 < n and nums[i + 2] - nums[i + 1] == d) else 1
                    ans = max(ans, left_len + 1 + right_len)
                    
        return ans