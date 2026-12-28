
class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)

        for i, v in enumerate(lights):
            if v > 0:
                left = max(0, i - v)
                right = min(n - 1, i + v)

                diff[left] += 1
                diff[right + 1] -= 1

        ans = 0
        coverage = 0
        i = 0
        extra_right = -1

        while i < n:
            coverage += diff[i]

            if coverage > 0 or i <= extra_right:
                i += 1
            else:
                ans += 1
                extra_right = min(n - 1, i + 2)
                i += 1

        return ans