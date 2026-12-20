
class Solution(object):
    def subArrayRanges(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        n = len(nums)
        ans = 0

        for i in range(n):
            mini = nums[i]
            maxi = nums[i]

            for j in range(i, n):
                mini = min(mini, nums[j])
                maxi = max(maxi, nums[j])

                ans += maxi - mini

        return ans
